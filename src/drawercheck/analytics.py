"""Run review queries over temporary snapshots of reconciled results."""

from contextlib import closing
from importlib.resources import files

from drawercheck import db, errors
from drawercheck.config import Config
from drawercheck.models import ShiftResult
from drawercheck.reports import ReportData
from drawercheck.rules import meets_shortage_threshold

_SCHEMA = (
    """CREATE TABLE shift_outcomes (
        shift_code TEXT PRIMARY KEY,
        business_date TEXT NOT NULL,
        status TEXT NOT NULL
    ) STRICT""",
    """CREATE TABLE deposit_days (
        business_date TEXT PRIMARY KEY,
        expected_deposit_cents TEXT
    ) STRICT""",
    """CREATE TABLE deposit_review_leads (
        business_date TEXT PRIMARY KEY REFERENCES deposit_days(business_date),
        issue TEXT NOT NULL,
        deposit_date TEXT,
        actual_deposit_cents TEXT,
        difference_cents TEXT
    ) STRICT""",
)


def _cents_text(cents: object) -> str | None:
    return None if cents is None else str(cents)


def deposit_review_rows(report: ReportData) -> list[dict[str, str | int | None]]:
    """Return deposit review rows without updating the source database."""
    lead_rows = {}
    for flag in report.flags:
        if flag.rule_code != "R08_DEPOSIT":
            continue
        evidence = flag.evidence
        issue = evidence["issue"]
        if issue not in ("mismatch", "missing", "ambiguous"):
            continue
        if flag.business_date in lead_rows:
            raise errors.ReconciliationError(
                errors.DUPLICATE_DEPOSIT_REVIEW_LEADS.format(date=flag.business_date)
            )
        lead_rows[flag.business_date] = (
            flag.business_date,
            issue,
            evidence.get("deposit_date"),
            _cents_text(evidence.get("actual_cents")),
            _cents_text(evidence.get("difference_cents")),
        )

    query = (
        files("drawercheck")
        .joinpath("sql", "analytics", "balanced_drawers_deposit_review.sql")
        .read_text(encoding="utf-8")
    )
    with closing(db.connect(":memory:")) as con, con:
        for statement in _SCHEMA:
            con.execute(statement)
        con.executemany(
            "INSERT INTO shift_outcomes VALUES (?, ?, ?)",
            (
                (result.shift.shift_code, result.shift.business_date, result.status)
                for result in report.shifts
            ),
        )
        # Python's exact derived cents can exceed SQLite's INTEGER range.
        # STRICT TEXT keeps their decimal digits intact. SQL compares statuses.
        con.executemany(
            "INSERT INTO deposit_days VALUES (?, ?)",
            (
                (day.business_date, _cents_text(day.expected_deposit_cents))
                for day in report.days
            ),
        )
        con.executemany(
            "INSERT INTO deposit_review_leads VALUES (?, ?, ?, ?, ?)",
            lead_rows.values(),
        )
        return [dict(row) for row in con.execute(query)]


def shortage_review_rows(
    shifts: tuple[ShiftResult, ...], config: Config
) -> list[dict[str, str | int]]:
    """Find the shifts whose cashier history meets the saved R04 policy."""
    query = (
        files("drawercheck")
        .joinpath("sql", "analytics", "rolling_shortages.sql")
        .read_text(encoding="utf-8")
    )
    with closing(db.connect(":memory:")) as con, con:
        con.execute(
            """CREATE TABLE shift_shortage_inputs (
                shift_code TEXT PRIMARY KEY,
                cashier_id TEXT NOT NULL,
                business_date TEXT NOT NULL,
                opened_at TEXT NOT NULL,
                is_qualifying_shortage INTEGER NOT NULL CHECK (is_qualifying_shortage IN (0, 1))
            ) STRICT"""
        )
        # Variances can exceed SQLite's integer range. Stage the exact comparison.
        con.executemany(
            "INSERT INTO shift_shortage_inputs VALUES (?, ?, ?, ?, ?)",
            (
                (
                    result.shift.shift_code,
                    result.shift.cashier_id,
                    result.shift.business_date,
                    result.shift.opened_at,
                    int(
                        meets_shortage_threshold(
                            result.variance_cents, config.warn_cents
                        )
                    ),
                )
                for result in shifts
            ),
        )
        return [
            dict(row)
            for row in con.execute(
                query,
                {
                    "preceding_shifts": config.window - 1,
                    "min_shortages": config.min_shifts,
                },
            )
        ]
