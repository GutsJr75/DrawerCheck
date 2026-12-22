# Weekday shortages and missing counts

A register can show a recurring shortage while another has gaps in its
closing records. This experiment tests whether a weekday report can make
both visible. Each variant covers October 5 to December 27, 2026, with
168 scheduled closings across two registers in one fictional store.

## Findings

These are the two register-weekday groups that changed when the same
physical drawers and bank records were reconciled with the comparison
inputs. Both variants used seed 42 and the default $1.00 variance
tolerance.

![Four bars of 12 imported shifts each. R1 Tuesday comparison has six short shifts. R2 Saturday comparison has three unknown variances and zero short shifts among nine known. Both control groups have all 12 variances known and zero shortages.](../src/drawercheck/static/weekday-outcomes.png)

Each bar uses the `analyze-weekdays` counts. The segments are short shifts,
known variances without a shortage, and unknown variances. The chart shows
only the two groups whose results differ between variants.

| Register and weekday | Variant | Known variances / imported shifts | Short / known | Shortage per $1,000 cash sales |
| --- | --- | ---: | ---: | ---: |
| R1 Tuesday | Control | 12 / 12 (100%) | 0 / 12 (0%) | $0.00 |
| R1 Tuesday | Comparison | 12 / 12 (100%) | 6 / 12 (50%) | $13.07 |
| R2 Saturday | Control | 12 / 12 (100%) | 0 / 12 (0%) | $0.00 |
| R2 Saturday | Comparison | 9 / 12 (75%) | 0 / 9 (0%) | $0.00 |

**R1 Tuesdays.** Omitting six recorded $25 paid-outs from the comparison
POS input raised expected drawer cash on those dates. The physical count
stayed the same. Those shifts accounted for $148.25 in shortages against
$11,343.50 in eligible Tuesday cash sales across all 12 R1 closings.
The bank deposits still matched on those dates because the physical
counts and safe drops stayed the same. For review, the relevant records
are the POS totals and paid-out receipts for the six shifts.

**Why did six shortages produce zero repeat alerts?** All six exceeded
R04's $5 cutoff. The rule requires three qualifying shortages within
one cashier's last ten shifts. The six shortages alternated between two
fictional cashier IDs and occurred 14 shifts apart in each history.
Each ten-shift window contained at most one shortage. Grouping by
register and weekday across all 12 weeks revealed the recurring pattern
on R1. [Rolling window SQL](../src/drawercheck/sql/analytics/rolling_shortages.sql)

**R2 Saturdays.** Nine known variances yielded zero shortages. The other
three shifts lacked counts, leaving their variances and expected daily
deposits unknown. The bank file still contained those three entries.
Retrieving the missing counts would complete the comparisons.

## Method and scope

The CLI groups imported shifts by register and business weekday. It
classifies shortages using the saved tolerance, then counts known and
short closings separately. The cash-sales measure sums shortages beyond
tolerance and divides by cash sales from the same eligible group of shifts.
Eligibility requires a known variance and positive cash sales. Python
retains exact cents for the sums and rounds the resulting amount per
$1,000 to the nearest cent. [Packaged SQL](../src/drawercheck/sql/analytics/weekday_shortages.sql)

The two datasets share a single set of fictional cash movements and
deliberately differ in nine recorded items. The analysis uses the
reconciled databases. The scenario manifest is a separate validation
record. These rates describe the planted cases in this fixture. Coverage
uses the number of imported shift rows. Multiple closings for the same
register and date each contribute a row and trigger an R09 review lead.
Detecting missing shift rows requires an independent schedule.

## Reproduce

Generate and reconcile both databases using the
[README commands](../README.md#generate-the-fictional-weekday-experiment).
Then run:

```sh
drawercheck analyze-weekdays --db data/private/weekday-experiment/control.db
drawercheck analyze-weekdays --db data/private/weekday-experiment/comparison.db
drawercheck analyze-shortages --db data/private/weekday-experiment/comparison.db
```

The first two commands each emit 14 register-weekday groups. The last
returns `[]` because no cashier window met the R04 threshold.

To check the chart, use `short_closings` for the short segment. Subtract it from
`known_variance_closings` for the known segment without a shortage. Subtract
`known_variance_closings` from `imported_shifts` for the unknown segment.
The tests verify the paired differences, the empty-denominator cases, and
exact sums beyond SQLite's integer range. [Analysis tests](../tests/test_weekday_analysis.py)
