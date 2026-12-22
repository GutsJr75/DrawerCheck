"""Print the public analytics examples using fresh, isolated fictional inputs."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from drawercheck.analytics import (
    deposit_review_rows,
    shortage_review_rows,
    weekday_summary_rows,
)
from drawercheck.config import Config
from drawercheck.demo import generate_demo, generate_weekday_experiment
from drawercheck.importer import import_directory
from drawercheck.money import format_cents
from drawercheck.reconcile import build_explanation, reconcile
from drawercheck.reports import ReportData, load_report


def _report(source: Path) -> ReportData:
    database = source.with_suffix(".db")
    import_directory(source, database)
    reconcile(database, Config())
    return load_report(database)


def _deposit(report: ReportData) -> dict:
    (row,) = (
        item
        for item in deposit_review_rows(report)
        if item["business_date"] == "2026-09-21"
    )
    expected = int(row["expected_deposit_cents"])
    register_totals = {}
    for result in report.shifts:
        if result.shift.business_date == row["business_date"]:
            explanation = build_explanation(result, report.config, expected)
            register_totals[result.shift.register_id] = format_cents(
                explanation.deposit_contribution_cents
            )
    return {
        "registers": register_totals,
        "balanced": row["balanced_drawer_count"],
        "expected": format_cents(expected),
        "recorded": format_cents(int(row["actual_deposit_cents"])),
        "difference": format_cents(int(row["difference_cents"])),
    }


def snapshot(root: Path) -> dict:
    """Select the published findings from the same three queries as the CLI."""
    generate_demo(root / "demo")
    demo = _report(root / "demo")
    generate_weekday_experiment(root / "weekday", seed=42)
    control = _report(root / "weekday" / "control")
    comparison = _report(root / "weekday" / "comparison")
    examples = {}
    for label, report in (("Control", control), ("Comparison", comparison)):
        examples[label] = {
            (row["register_id"], row["weekday"]): row
            for row in weekday_summary_rows(report.shifts)
        }

    weekdays = []
    for group in (("R1", "Tuesday"), ("R2", "Saturday")):
        for label, rows in examples.items():
            row = rows[group]
            weekdays.append(
                {
                    "group": " ".join(group),
                    "variant": label,
                    "imported": row["imported_shifts"],
                    "known": row["known_variance_closings"],
                    "short": row["short_closings"],
                }
            )
    tuesday = examples["Comparison"]["R1", "Tuesday"]
    return {
        "tuesday_shortage": format_cents(int(tuesday["eligible_shortage_cents"])),
        "tuesday_rate": format_cents(
            int(tuesday["shortage_per_1000_cash_sales_cents"])
        ),
        "deposit": _deposit(demo),
        "weekdays": weekdays,
        "comparison_alerts": len(
            shortage_review_rows(comparison.shifts, comparison.config)
        ),
        "windows": shortage_review_rows(demo.shifts, demo.config),
    }


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        print(json.dumps(snapshot(Path(directory)), indent=2))
