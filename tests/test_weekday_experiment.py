"""Verify the paired experiment through generation, import, and reconciliation."""

import csv
import json
from collections import Counter
from datetime import date
from pathlib import Path

import pytest

from drawercheck.cli import main
from drawercheck.config import Config
from drawercheck.csv_contract import CSV_HEADERS, DENOMINATIONS_CENTS
from drawercheck.demo import generate_weekday_experiment
from drawercheck.importer import import_directory
from drawercheck.reconcile import reconcile

_PAID_OUT_SHIFTS = {
    "2026-10-06-R1",
    "2026-10-20-R1",
    "2026-11-03-R1",
    "2026-11-17-R1",
    "2026-12-01-R1",
    "2026-12-15-R1",
}
_MISSING_COUNT_SHIFTS = {"2026-10-24-R2", "2026-11-21-R2", "2026-12-19-R2"}


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def test_weekday_cli_generates_repeatable_paired_inputs(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Each seed recreates both variants and the manifest, independent of prior runs."""
    first = tmp_path / "first"
    same = tmp_path / "same"
    other = tmp_path / "other"
    assert main(["weekday-data", "--out", str(first), "--seed", "17"]) == 0
    assert "Demo data only" in capsys.readouterr().out
    generate_weekday_experiment(same, seed=17)
    generate_weekday_experiment(other, seed=18)

    for name in ("control", "comparison"):
        assert {p.name for p in (first / name).iterdir()} == set(CSV_HEADERS)
        for filename in CSV_HEADERS:
            assert (first / name / filename).read_bytes() == (
                same / name / filename
            ).read_bytes()
        assert (first / name / "pos_totals.csv").read_bytes() != (
            other / name / "pos_totals.csv"
        ).read_bytes()
    manifest_path = first / "scenario_manifest.json"
    assert manifest_path.read_bytes() == (same / manifest_path.name).read_bytes()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["seed"] == 17
    assert manifest["weeks"] == 12
    assert manifest["first_business_date"] == "2026-10-05"
    changes = manifest["comparison_changes"]
    assert len(changes) == 9
    assert {
        (change["shift_code"], change.get("amount_cents"))
        for change in changes
        if change["kind"] == "omitted_paid_out"
    } == {(shift, 2500) for shift in _PAID_OUT_SHIFTS}
    assert {
        change["shift_code"]
        for change in changes
        if change["kind"] == "missing_cash_count"
    } == _MISSING_COUNT_SHIFTS


def test_weekday_variants_differ_only_as_planned(tmp_path: Path) -> None:
    """Keep cash movements and independent deposit records paired."""
    output = tmp_path / "weekday"
    generate_weekday_experiment(output)
    control, comparison = output / "control", output / "comparison"

    for filename in CSV_HEADERS.keys() - {"pos_totals.csv", "cash_counts.csv"}:
        assert (control / filename).read_bytes() == (comparison / filename).read_bytes()
    control_totals = _read_csv(control / "pos_totals.csv")
    assert {
        (row["shift_code"], row["paid_outs"])
        for row in control_totals
        if row["paid_outs"] != "0.00"
    } == {(shift, "25.00") for shift in _PAID_OUT_SHIFTS}
    assert _read_csv(comparison / "pos_totals.csv") == [
        {**row, "paid_outs": "0.00"} for row in control_totals
    ]
    control_counts = _read_csv(control / "cash_counts.csv")
    assert len(control_counts) == 168 * len(DENOMINATIONS_CENTS)
    assert _read_csv(comparison / "cash_counts.csv") == [
        row for row in control_counts if row["shift_code"] not in _MISSING_COUNT_SHIFTS
    ]


@pytest.mark.parametrize(
    ("variant", "expected_statuses"),
    [
        ("control", {"balanced": 168}),
        ("comparison", {"balanced": 159, "short": 6, "incomplete": 3}),
    ],
)
def test_weekday_variant_reconciles_with_expected_findings(
    tmp_path: Path, variant: str, expected_statuses: dict[str, int]
) -> None:
    """Verify coverage, shortages and deposits with the normal importer and policy."""
    output = tmp_path / "weekday"
    generate_weekday_experiment(output)
    database = tmp_path / f"{variant}.db"
    import_directory(output / variant, database)
    run = reconcile(database, Config())

    assert (run.from_date, run.to_date) == ("2026-10-05", "2026-12-27")
    assert Counter(result.status for result in run.shifts) == expected_statuses
    assert len(run.deposits) == 84
    assert (
        len({(r.shift.business_date, r.shift.register_id) for r in run.shifts}) == 168
    )
    assert Counter(
        (r.shift.register_id, date.fromisoformat(r.shift.business_date).weekday())
        for r in run.shifts
    ) == {(register, day): 12 for register in ("R1", "R2") for day in range(7)}
    short_shifts = {r.shift.shift_code: r for r in run.shifts if r.status == "short"}
    unknown_shifts = {
        r.shift.shift_code for r in run.shifts if r.variance_cents is None
    }
    unknown_deposits = {
        d.business_date for d in run.deposits if d.expected_cents is None
    }
    bank_leads = {
        (f.business_date, f.evidence["issue"])
        for f in run.flags
        if f.rule_code == "R08_DEPOSIT"
    }
    if variant == "control":
        assert not short_shifts and not unknown_shifts
        assert not unknown_deposits and not bank_leads
    else:
        assert short_shifts.keys() == _PAID_OUT_SHIFTS
        assert unknown_shifts == _MISSING_COUNT_SHIFTS
        assert unknown_deposits == {code.removesuffix("-R2") for code in unknown_shifts}
        assert bank_leads == {(day, "unexpected") for day in unknown_deposits}
        for result in short_shifts.values():
            assert -2575 <= result.variance_cents <= -2425
            assert any(
                f.rule_code == "R05_MISSING_VERIFIER_OR_NOTE" for f in result.flags
            )


def test_weekday_cli_preserves_an_existing_output(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """An existing experiment stays intact when a different seed is requested."""
    output = tmp_path / "weekday"
    generate_weekday_experiment(output, seed=42)
    manifest = (output / "scenario_manifest.json").read_bytes()
    totals = (output / "control" / "pos_totals.csv").read_bytes()

    assert main(["weekday-data", "--out", str(output), "--seed", "43"]) == 1
    assert "Choose a new --out directory" in capsys.readouterr().err
    assert (output / "scenario_manifest.json").read_bytes() == manifest
    assert (output / "control" / "pos_totals.csv").read_bytes() == totals


def test_weekday_cli_can_retry_after_an_incomplete_write(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """A failure after both variants are staged leaves no partial experiment."""
    output = tmp_path / "weekday"

    def fail_manifest(path: Path, *args: object, **kwargs: object) -> int:
        assert path.name == "scenario_manifest.json"
        assert (path.parent / "control" / "shifts.csv").is_file()
        assert (path.parent / "comparison" / "shifts.csv").is_file()
        raise OSError("simulated manifest write failure")

    with monkeypatch.context() as patch:
        patch.setattr(Path, "write_text", fail_manifest)
        assert main(["weekday-data", "--out", str(output)]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "simulated manifest write failure" in captured.err
    assert list(tmp_path.iterdir()) == []

    assert main(["weekday-data", "--out", str(output)]) == 0
    assert {path.name for path in output.iterdir()} == {
        "control",
        "comparison",
        "scenario_manifest.json",
    }
