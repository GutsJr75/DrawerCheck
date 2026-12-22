"""Check weekday counts, exact money, and coverage against reconciled inputs."""

import json
from contextlib import closing
from dataclasses import replace
from pathlib import Path

import pytest

from drawercheck import db
from drawercheck.analytics import weekday_summary_rows
from drawercheck.cli import main
from drawercheck.config import Config
from drawercheck.demo import generate_weekday_experiment
from drawercheck.importer import import_directory
from drawercheck.models import PosTotals, Shift
from drawercheck.money import MAX_CENTS
from drawercheck.reconcile import calculate_shift, reconcile


def test_weekday_cli_recovers_the_paired_experiment(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Both variants have 14 groups with the planned shortages and coverage."""
    inputs = tmp_path / "weekday"
    generate_weekday_experiment(inputs)
    analyses = {}
    for variant in ("control", "comparison"):
        database = tmp_path / f"{variant}.db"
        import_directory(inputs / variant, database)
        reconcile(database, Config())
        before = database.read_bytes()

        assert main(["analyze-weekdays", "--db", str(database)]) == 0
        captured = capsys.readouterr()
        assert captured.err == ""
        rows = json.loads(captured.out)
        assert database.read_bytes() == before
        assert len(rows) == 14
        assert all(row["imported_shifts"] == 12 for row in rows)
        assert [r["weekday"] for r in rows[:7]] == [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday",
        ]
        analyses[variant] = {(r["register_id"], r["weekday"]): r for r in rows}

    first, second = analyses["control"], analyses["comparison"]
    assert {key for key in first if first[key] != second[key]} == {
        ("R1", "Tuesday"),
        ("R2", "Saturday"),
    }
    tuesday, saturday = ("R1", "Tuesday"), ("R2", "Saturday")
    assert first[tuesday]["short_closings"] == 0
    assert second[tuesday]["short_closings"] == 6
    assert second[tuesday]["shortage_rate_basis_points"] == 5000
    assert second[tuesday]["coverage_basis_points"] == 10000
    assert (
        first[tuesday]["eligible_cash_sales_cents"]
        == second[tuesday]["eligible_cash_sales_cents"]
    )
    assert first[saturday]["known_variance_closings"] == 12
    assert second[saturday]["known_variance_closings"] == 9
    assert second[saturday]["positive_sales_closings"] == 9
    assert second[saturday]["coverage_basis_points"] == 7500
    assert second[saturday]["shortage_rate_basis_points"] == 0


def test_weekday_cli_counts_both_imported_closings_on_one_date(
    demo_database: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """An extra closing without counts adds an imported shift to the denominator."""
    original_shift_code = "2026-09-07-R1"
    duplicate_shift_code = "2026-09-07-R1-extra"
    with closing(db.connect(demo_database)) as con, con:
        con.execute(
            """INSERT INTO shifts (
                shift_code, business_date, register_id, cashier_id,
                opened_at, closed_at, opening_float_cents
            )
            SELECT ?, business_date, register_id, cashier_id,
                opened_at, closed_at, opening_float_cents
            FROM shifts WHERE shift_code = ?""",
            (duplicate_shift_code, original_shift_code),
        )
    run = reconcile(demo_database, Config())
    assert {
        result.shift.shift_code
        for result in run.shifts
        if any(
            flag.rule_code == "R09_DATA_INTEGRITY"
            and flag.evidence.get("issue") == "multiple_closings"
            for flag in result.flags
        )
    } == {original_shift_code, duplicate_shift_code}

    assert main(["analyze-weekdays", "--db", str(demo_database)]) == 0
    rows = json.loads(capsys.readouterr().out)
    (monday,) = (
        row for row in rows if row["register_id"] == "R1" and row["weekday"] == "Monday"
    )
    assert monday["imported_shifts"] == 5
    assert monday["known_variance_closings"] == 4
    assert monday["coverage_basis_points"] == 8000


def _shift(
    base: Shift, day: str, sales: int, counted: int | None, opening_float: int = 1000
) -> Shift:
    return replace(
        base,
        shift_code=f"{day}-R1",
        business_date=day,
        opened_at=f"{day}T08:00:00",
        closed_at=f"{day}T20:00:00",
        opening_float_cents=opening_float,
        pos=PosTotals(sales, 0, 0, 0, 0, 0, 0),
        counts=() if counted is None else ((1, counted),),
        safe_drops_cents=0,
    )


def test_weekday_analysis_separates_rate_denominators(worked_shift: Shift) -> None:
    """Exclude unknowns and zero sales correctly, and use the business weekday."""
    config = Config(within_tolerance_cents=200)
    shifts = (
        replace(
            _shift(worked_shift, "2026-10-05", 99000, 99000),
            opened_at="2026-10-04T23:00:00",
        ),
        _shift(worked_shift, "2026-10-12", 200000, 204000),
        _shift(worked_shift, "2026-10-19", 0, 0),
        _shift(worked_shift, "2026-10-26", 50000, None),
        _shift(worked_shift, "2026-11-02", 50000, 50800),
        _shift(worked_shift, "2026-10-06", 50000, None),
        _shift(worked_shift, "2026-10-07", 0, 1000),
    )
    monday, tuesday, wednesday = weekday_summary_rows(
        tuple(calculate_shift(shift, config) for shift in shifts)
    )
    assert monday == {
        "register_id": "R1",
        "weekday": "Monday",
        "imported_shifts": 5,
        "known_variance_closings": 4,
        "short_closings": 2,
        "positive_sales_closings": 3,
        "eligible_cash_sales_cents": "349000",
        "eligible_shortage_cents": "1000",
        "coverage_basis_points": 8000,
        "shortage_rate_basis_points": 5000,
        "shortage_per_1000_cash_sales_cents": "287",
    }
    assert tuesday["coverage_basis_points"] == 0
    assert tuesday["shortage_rate_basis_points"] is None
    assert tuesday["eligible_cash_sales_cents"] is None
    assert tuesday["eligible_shortage_cents"] is None
    assert tuesday["shortage_per_1000_cash_sales_cents"] is None
    assert wednesday["coverage_basis_points"] == 10000
    assert wednesday["shortage_rate_basis_points"] == 0
    assert wednesday["shortage_per_1000_cash_sales_cents"] is None


def test_weekday_analysis_sums_money_beyond_sqlite_integer_limits(
    worked_shift: Shift,
) -> None:
    """Both the sales sum and derived shortage can exceed signed 64-bit cents."""
    results = tuple(
        calculate_shift(_shift(worked_shift, day, MAX_CENTS, 0, MAX_CENTS), Config())
        for day in ("2026-10-05", "2026-10-12")
    )
    (monday,) = weekday_summary_rows(results)
    assert monday["eligible_cash_sales_cents"] == str(2 * MAX_CENTS)
    assert monday["eligible_shortage_cents"] == str(4 * MAX_CENTS)
    assert monday["shortage_per_1000_cash_sales_cents"] == "200000"
