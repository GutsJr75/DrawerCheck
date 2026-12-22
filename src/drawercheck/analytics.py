"""Run the deposit review query over a temporary report snapshot."""

from contextlib import closing
from importlib.resources import files

from drawercheck import db, errors
from drawercheck.reports import ReportData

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
