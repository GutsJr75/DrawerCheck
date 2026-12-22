"""Verify the shipped SQL through the CLI and exact reconciliation evidence."""

import json
from contextlib import closing
from pathlib import Path

import pytest

from drawercheck import db
from drawercheck.analytics import deposit_review_rows
from drawercheck.cli import main
from drawercheck.config import Config
from drawercheck.money import MAX_CENTS
from drawercheck.reconcile import reconcile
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


def test_analyze_deposits_rejects_unreconciled_database(
    demo_database: Path, capsys: pytest.CaptureFixture
) -> None:
    """Return a useful error before running SQL when results are unavailable."""
    assert main(["analyze-deposits", "--db", str(demo_database)]) == 1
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
