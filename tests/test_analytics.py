"""Verify the shipped SQL through the CLI and exact reconciliation evidence."""

import json
from contextlib import closing
from dataclasses import replace
from pathlib import Path

import pytest

from drawercheck import db
from drawercheck.analytics import deposit_review_rows, shortage_review_rows
from drawercheck.cli import main
from drawercheck.config import Config
from drawercheck.models import Shift
from drawercheck.money import MAX_CENTS
from drawercheck.reconcile import calculate_shift, calculate_shifts, reconcile
from drawercheck.reports import load_report


def test_analyze_deposits_demo(
    demo_database: Path, capsys: pytest.CaptureFixture
) -> None:
    """The real query identifies both bank leads and the missing count day."""
    reconcile(demo_database, Config())
    before = demo_database.read_bytes()

    assert main(["analyze-deposits", "--db", str(demo_database)]) == 0
    rows = json.loads(capsys.readouterr().out)
    assert demo_database.read_bytes() == before
    missing, mismatch, unknown = rows
    assert (
        missing["business_date"],
        missing["finding"],
        missing["actual_deposit_cents"],
        missing["difference_cents"],
    ) == ("2026-09-16", "missing", None, None)
    assert mismatch == {
        "business_date": "2026-09-21",
        "drawer_count": 2,
        "balanced_drawer_count": 2,
        "finding": "mismatch",
        "expected_deposit_cents": "1010590",
        "deposit_date": "2026-09-21",
        "actual_deposit_cents": "1000590",
        "difference_cents": "-10000",
    }
    assert unknown == {
        "business_date": "2026-09-25",
        "drawer_count": 2,
        "balanced_drawer_count": 1,
        "finding": "expected_deposit_unknown",
        "expected_deposit_cents": None,
        "deposit_date": None,
        "actual_deposit_cents": None,
        "difference_cents": None,
    }


def test_deposit_analysis_uses_saved_match_on_its_business_date(
    demo_database: Path,
) -> None:
    """Keep delayed bank evidence and omit mismatches on out-of-tolerance days."""
    with closing(db.connect(demo_database)) as con, con:
        con.execute(
            "UPDATE bank_deposits SET deposit_date = ? WHERE reference = ?",
            ("2026-09-22", "DEMO-DEPOSIT-2026-09-21"),
        )
        con.execute(
            "UPDATE bank_deposits SET amount_cents = amount_cents - 1 WHERE reference = ?",
            ("DEMO-DEPOSIT-2026-09-03",),
        )

    reconcile(demo_database, Config())
    report = load_report(demo_database)
    assert any(
        flag.business_date == "2026-09-03"
        and flag.rule_code == "R08_DEPOSIT"
        and flag.evidence["issue"] == "mismatch"
        for flag in report.flags
    )
    rows = {row["business_date"]: row for row in deposit_review_rows(report)}
    assert "2026-09-03" not in rows
    assert rows["2026-09-21"]["deposit_date"] == "2026-09-22"
    assert rows["2026-09-21"]["difference_cents"] == "-10000"


def test_deposit_analysis_distinguishes_ambiguity_from_unexpected_entries(
    demo_database: Path,
) -> None:
    """Keep one ambiguous day with unknown amounts and omit unmatched bank entries."""
    with closing(db.connect(demo_database)) as con, con:
        con.executemany(
            "INSERT INTO bank_deposits (deposit_date, amount_cents) VALUES (?, ?)",
            [
                ("2026-09-01", 1),
                ("2026-09-16", 1),
                ("2026-09-16", 2),
                ("2026-10-02", 1),
            ],
        )

    reconcile(demo_database, Config())
    report = load_report(demo_database)
    assert {
        flag.business_date
        for flag in report.flags
        if flag.rule_code == "R08_DEPOSIT" and flag.evidence["issue"] == "unexpected"
    } == {"2026-09-01", "2026-09-16", "2026-10-02"}
    rows = deposit_review_rows(report)
    ambiguous, _, _ = rows
    assert ambiguous["business_date"] == "2026-09-16"
    assert ambiguous["finding"] == "ambiguous"
    assert ambiguous["expected_deposit_cents"] == "809354"
    assert ambiguous["deposit_date"] is None
    assert ambiguous["actual_deposit_cents"] is None
    assert ambiguous["difference_cents"] is None
    assert {row["business_date"] for row in rows} == {
        "2026-09-16",
        "2026-09-21",
        "2026-09-25",
    }


@pytest.mark.parametrize("command", ["analyze-deposits", "analyze-shortages"])
def test_analysis_rejects_unreconciled_database(
    demo_database: Path, capsys: pytest.CaptureFixture, command: str
) -> None:
    """Return a useful error before running SQL when results are unavailable."""
    assert main([command, "--db", str(demo_database)]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "Run `drawercheck reconcile` first." in captured.err
    assert "First unreconciled date: 2026-09-01." in captured.err


def test_analyze_deposits_explains_duplicate_saved_leads(
    demo_database: Path, capsys: pytest.CaptureFixture
) -> None:
    """Identify conflicting saved evidence before staging it in SQLite."""
    reconcile(demo_database, Config())
    with closing(db.connect(demo_database)) as con, con:
        con.execute(
            """
            INSERT INTO flags (shift_id, business_date, rule_code, severity, message, evidence_json)
            SELECT shift_id, business_date, rule_code, severity, message, evidence_json
            FROM flags WHERE rule_code = ? AND business_date = ?
            """,
            ("R08_DEPOSIT", "2026-09-21"),
        )

    assert main(["analyze-deposits", "--db", str(demo_database)]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == (
        "Saved results contain more than one deposit review lead for 2026-09-21. "
        "Run 'drawercheck reconcile' again, then retry the analysis.\n"
    )


def test_deposit_analysis_preserves_cents_above_sqlite_integer_range(
    demo_database: Path,
) -> None:
    """Amounts derived in Python retain every digit in the SQL output."""
    with closing(db.connect(demo_database)) as con, con:
        con.execute(
            "UPDATE shifts SET opening_float_cents = ? WHERE business_date = ?",
            (MAX_CENTS, "2026-09-21"),
        )
        con.execute(
            """
            UPDATE pos_totals
            SET cash_sales_cents = 1, cash_refunds_cents = 0,
                paid_ins_cents = 0, paid_outs_cents = 0
            WHERE shift_id IN (SELECT id FROM shifts WHERE business_date = ?)
            """,
            ("2026-09-21",),
        )
        con.execute(
            "DELETE FROM safe_drops WHERE shift_id IN (SELECT id FROM shifts WHERE business_date = ?)",
            ("2026-09-21",),
        )
        con.execute(
            """
            UPDATE cash_counts
            SET quantity = CASE denomination_cents WHEN 1 THEN ? ELSE 0 END
            WHERE shift_id IN (SELECT id FROM shifts WHERE business_date = ?)
            """,
            (MAX_CENTS, "2026-09-21"),
        )

    reconcile(demo_database, Config())
    rows = {
        row["business_date"]: row
        for row in deposit_review_rows(load_report(demo_database))
    }
    expected = 2 * MAX_CENTS - 40000
    assert rows["2026-09-21"]["balanced_drawer_count"] == 2
    assert rows["2026-09-21"]["expected_deposit_cents"] == str(expected)
    assert rows["2026-09-21"]["difference_cents"] == str(1000590 - expected)


@pytest.mark.parametrize(
    ("config", "expected"),
    [
        (Config(), [("2026-09-14-R1", 10, 3), ("2026-09-18-R1", 10, 4)]),
        (
            Config(window=1, min_shifts=1, warn_cents=900),
            [("2026-09-03-R1", 1, 1), ("2026-09-08-R2", 1, 1), ("2026-09-18-R1", 1, 1)],
        ),
    ],
)
def test_analyze_shortages_matches_saved_r04(
    demo_database: Path,
    capsys: pytest.CaptureFixture,
    config: Config,
    expected: list[tuple[str, int, int]],
) -> None:
    """The CLI uses the database's saved policy and reproduces the saved R04 leads."""
    reconcile(demo_database, config)
    report = load_report(demo_database)
    before = demo_database.read_bytes()

    assert main(["analyze-shortages", "--db", str(demo_database)]) == 0
    rows = json.loads(capsys.readouterr().out)
    assert demo_database.read_bytes() == before
    assert [
        (row["shift_code"], row["shifts_in_window"], row["shortages_in_window"])
        for row in rows
    ] == expected
    assert rows == [
        {
            "business_date": result.shift.business_date,
            "shift_code": result.shift.shift_code,
            "cashier_id": flag.evidence["cashier_id"],
            "shifts_in_window": len(flag.evidence["window_shift_codes"]),
            "shortages_in_window": len(flag.evidence["shortages"]),
        }
        for result in report.shifts
        for flag in result.flags
        if flag.rule_code == "R04_REPEAT_SHORT"
    ]


def test_analyze_shortages_returns_empty_json_when_no_window_qualifies(
    demo_database: Path, capsys: pytest.CaptureFixture
) -> None:
    """A completed reconciliation with no qualifying windows succeeds."""
    reconcile(demo_database, Config(min_shifts=10))

    assert main(["analyze-shortages", "--db", str(demo_database)]) == 0
    captured = capsys.readouterr()
    assert json.loads(captured.out) == []
    assert captured.err == ""


def test_shortage_window_keeps_open_and_unknown_shifts(worked_shift: Shift) -> None:
    """Tied timestamps, other cashiers, and expiring shortages respect R04 order."""
    config = Config(window=3, min_shifts=2, warn_cents=600)
    shifts = tuple(
        replace(
            worked_shift,
            id=index,
            shift_code=code,
            register_id=f"R{index}",
            cashier_id=cashier,
            business_date=day,
            opened_at=f"{day}T{hour}:00:00",
            closed_at=f"{day}T20:00:00" if code != "F" else None,
            counts=() if variance is None else ((1, 51875 + variance),),
        )
        for index, (day, hour, code, cashier, variance) in enumerate(
            [
                ("2026-09-01", "08", "Z", "cashier_01", -600),
                ("2026-09-02", "08", "B", "cashier_01", -600),
                ("2026-09-02", "08", "C", "cashier_01", 0),
                ("2026-09-02", "08", "J", "cashier_02", -600),
                ("2026-09-02", "09", "A", "cashier_01", None),
                ("2026-09-02", "10", "D", "cashier_01", -600),
                ("2026-09-02", "11", "E", "cashier_01", -600),
                ("2026-09-02", "12", "F", "cashier_01", 0),
                ("2026-09-02", "13", "G", "cashier_01", -599),
            ],
            start=1,
        )
    )
    results = calculate_shifts(tuple(reversed(shifts)), config)
    rows = shortage_review_rows(results, config)
    assert [
        (row["shift_code"], row["shifts_in_window"], row["shortages_in_window"])
        for row in rows
    ] == [("B", 2, 2), ("C", 3, 2), ("E", 3, 2), ("F", 3, 2)]
    assert {row["shift_code"] for row in rows} == {
        result.shift.shift_code
        for result in results
        if any(flag.rule_code == "R04_REPEAT_SHORT" for flag in result.flags)
    }


def test_shortage_window_accepts_variance_outside_sqlite_range(
    worked_shift: Shift,
) -> None:
    """Extreme variances are compared exactly and never bound as SQLite integers."""
    config = Config(
        window=MAX_CENTS, min_shifts=1, warn_cents=MAX_CENTS, review_cents=MAX_CENTS
    )
    shift = replace(worked_shift, opening_float_cents=MAX_CENTS, counts=((1, 0),))
    result = calculate_shift(shift, config)
    assert result.variance_cents < -(2**63)
    assert shortage_review_rows((result,), config)[0]["shortages_in_window"] == 1
