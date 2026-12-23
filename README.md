# DrawerCheck

[![Core checks](https://github.com/GutsJr75/DrawerCheck/actions/workflows/ci.yml/badge.svg)](https://github.com/GutsJr75/DrawerCheck/actions/workflows/ci.yml)

DrawerCheck checks end-of-shift cash drawers. It works out how much cash a
register should hold from its sales records, compares that with the cash that
was actually counted, and lists any differences as leads for a person to
review. Results can be saved as a text, web page (HTML), or spreadsheet (CSV)
report.

It is a personal learning project. Every store, person, and amount comes from
the fictional **Demo Store #001**.

## Try it

**[Open the public demo](https://drawercheck.onrender.com)**. There is nothing
to install.

1. Select **Try the example**. It checks a made-up month: 60 drawers on two
   registers.
2. Open a drawer from the results to see how its expected cash was worked out.
3. Download a report to keep a copy.

[Explore analytics](https://drawercheck.onrender.com/analytics) to see
how two balanced drawers can still leave a $100 deposit difference.
The report includes all three SQL queries and the commands to run them.

To try uploads, select **Upload demo CSVs** and use the seven example files
provided on that screen. To enter one drawer by hand, select **Close a
drawer** and follow the [walkthrough](#check-one-drawer-by-hand). Use fictional
data only. Results disappear when you refresh or close the page. The free
server may take about a minute to wake up after inactivity.

## Project highlights

**A $100 deposit discrepancy with both drawers within tolerance.** On
September 21, 2026, counted cash plus safe drops, minus retained float,
gave the fictional store an expected deposit of $10,105.90. The bank record showed
$10,005.90. DrawerCheck raises a separate deposit review lead, and the SQL
analysis surfaces it alongside days with incomplete records.
[Sample report](examples/sample_report.html#daily)
[Bank input](data/demo/bank_deposits.csv)
[Run the SQL analysis](#analyze-deposit-review-leads-with-sql)

**SQLite index coverage on fresh and upgraded databases.** The importer's
duplicate checks use composite indexes. The regression test inserts 2,000
similar bank deposits or safe drops and searches for a missing record. A
SQLite progress handler interrupts the lookup if it reaches the test's
1,000-instruction limit, so the test measures database work independently
of machine speed. [Lookup test](tests/test_workload.py)

**Six short Tuesdays and three Saturdays with missing counts.** In a paired
12-week fictional experiment, the analysis showed shortages on 6 of 12
R1 Tuesdays after the comparison inputs omitted recorded paid-outs. R2 had
zero shortages among its nine counted Saturdays, with three counts missing.
The SQLite analysis reports both shortage rate and count coverage.
[Case study and chart](docs/CASE_STUDY.md#findings)
[Weekday SQL query](src/drawercheck/sql/analytics/weekday_shortages.sql)

## What a result looks like

One drawer from the example, register R1 on September 3, 2026:

| | Amount |
| --- | ---: |
| Expected cash | $518.75 |
| Counted cash | $498.75 |
| Difference | -$20.00 (short) |

DrawerCheck lists two leads for this drawer: a $20.00 difference that needs
review, and a note that the difference equals one $20 bill. There is no
sign-off lead, because a verifier and a note were recorded. Leads are things
worth checking, not findings about a person.

![Drawer outcome, calculation tape, and count sheet showing a twenty-dollar shortage](docs/screenshots/2026-10-28-m10-block7/2026-10-28-m10-block7-drawer-drawer-fixed-chrome-light-1280.png)

Results groups the 18 leads by drawer and date. Of 60 drawers, 52 balanced
and 51 had no individual leads. On September 27, register R2 was within
tolerance but its closing time needed review. Expand the lead count to
read the explanation or select the register to see the calculation.

![Results showing drawer status separately from review leads](docs/screenshots/2026-12-22-analytics-block3/2026-12-22-analytics-block3-results-chromium-light-1280.png)

The drawer image is from local Chrome on 2026-10-28. The Results image is
from local Chromium on 2026-12-22. The downloadable HTML report
has its own layout. The [screenshot timeline](docs/screenshots/README.md)
shows Start, upload guidance, narrow screens, dark mode, and later fixes.

## Limitations

The main limits, in short. [Limitations in detail](#limitations-in-detail)
below gives examples.

- **Learning project with fictional data.** Not for real cash control, and not
  accounting or legal advice.
- **Example thresholds.** The settings are examples, not industry standards.
- **The website saves nothing.** It has no accounts or run history. The
  command line keeps its records in a local database file.
- **One drawer by hand, or seven files.** Close a drawer takes one drawer by
  hand, but on its own it cannot show patterns over time or a day's bank
  deposit. Checking many drawers needs seven CSV files in a fixed format.
- **One closing shift per register per day**, and simple bank matching that
  can pick the wrong day when amounts repeat.

## Why I am building it

I worked two POS registers at a busy convenience store, where I saw firsthand
how much cash-handling accuracy and clear register records matter during
high-volume shifts. This project lets me model end-of-shift cash drawer
reconciliation in clean, tested Python code and explain the design in a job
interview.

## Project status

| Part | Status |
| --- | --- |
| Command-line tool: imports, checks, explanations, and reports | Done |
| Seven review rules, including the R03 swapped-digit hint | Done |
| Website | Live at [drawercheck.onrender.com](https://drawercheck.onrender.com), with the redesigned screens |
| Closing workflow: enter one drawer by hand, then review it | Live. Manual entry, review, recount, and closing-sheet download passed a hosted Chromium check. [M11 checklist](docs/M11_CHECKLIST.md) |
| Optional rules R06 and R07 | Deferred until after the closing workflow |

Test, CI, hosting, and accessibility evidence is under
[Verification](#verification).

## Check one drawer by hand

**Close a drawer** checks one fictional drawer without preparing any files.

1. Copy the shift slip: business date, register, cashier ID, starting cash,
   and the opening and closing times.
2. Count the cash: write how many of each bill and coin, 0 on lines with
   none. Totals appear after the check, worked out by Python.
3. Copy the register report (or mark it "Not available") and the safe drop
   log (list the drops, "No safe drops this shift", or "Drop log not
   available").
4. Select **Check this drawer**. **Review a drawer** shows the calculation,
   the count sheet, the leads, and which checks ran. One drawer on its own
   cannot show patterns over time or a whole day's bank deposit, so those
   checks say "Not run".
5. Optionally add a recount, which is compared with the first count, and a
   verifier ID and note. The ID is typed text, not a login or signature.
6. Select **Download closing sheet** for an offline, printable copy.

Nothing is saved. A worked example with expected answers is in the
[closing walkthrough](docs/M11_BLOCK1.md), and a finished sheet is in the
[sample closing sheet](examples/sample_closing_sheet.html).

## Try the command line in 3 steps

You need Python 3.12 or newer. All inputs below are fake.

1. Install the command in a virtual environment:

   ```sh
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -e ".[dev]"
   ```

2. Create the example data, load it, and run the checks:

   ```sh
   drawercheck demo-data
   drawercheck import --dir data/demo --db demo.db
   drawercheck reconcile --db demo.db
   ```

3. Create the web page report, then open the file in a browser:

   ```sh
   drawercheck report --db demo.db --from 2026-09-01 --to 2026-09-30 --format html --out demo-report.html
   ```

For an offline example, open the
[committed sample report](examples/sample_report.html). It covers the same 60
shifts and 18 review leads, and works offline with no external files or scripts.

The new one-drawer workflow also has an offline
[sample closing sheet](examples/sample_closing_sheet.html). It keeps the first
count and recount together, lists which checks ran, and prints through your
browser's Print command. The sample uses fictional data only.

## What the checks look for

**Expected cash** = opening float + cash sales + paid-ins - cash refunds -
paid-outs - safe drops. Card sales are not physical cash, so they are left out.

**Counted cash** = each bill or coin value times how many were counted.

**Difference** = counted cash - expected cash. Below zero means short; above
zero means over.

Each lead has a severity: **info** (worth a note), **warn** (worth checking),
or **review** (needs a person to review it). The amounts below are the example
settings in `config.toml`, not industry standards.

| Rule | What it looks for |
| --- | --- |
| R01 Cash difference | A difference over $1.00. It becomes warn at $5.00, and review at $20.00 or 1% of cash sales, whichever is lower (but never below $5.00). |
| R02 Single bill | A difference of exactly $1, $5, $10, $20, $50, or $100, which may be one miscounted bill. |
| R03 Possible swapped digits | A whole-dollar difference of at least $9, in either direction, divisible by 9. This is a rough clue only; it does not prove a typo. |
| R04 Repeated shortages | A cashier short by $5.00 or more in at least 3 of their last 10 shifts. |
| R05 Missing sign-off | A difference of $20.00 or more without both a verifier and a written note. |
| R08 Bank deposit | Each day's expected deposit compared with bank entries dated that day or up to 3 days later: a missing deposit, a different amount, or an entry that matches no day. |
| R09 Missing or inconsistent records | A shift with no cash count or sales totals, impossible times, overlapping shifts, two closing shifts for one register and day, negative expected cash, or a register with no shift that day. |

Flags are leads for review, not findings about a person. Missing information
stays "unknown" instead of being treated as zero. For the formulas, a worked
example, and each rule in detail, see [how it works](docs/HOW_IT_WORKS.md).

## Using the command line

### Create and import data

```sh
drawercheck demo-data
drawercheck import --dir data/demo --db demo.db
```

`demo-data` writes 30 days starting on 2026-09-01, for two registers, using
seed 42. It replaces the seven demo CSV files in `data/demo` and leaves other
files alone. For a separate dataset, choose another folder and database:

```sh
drawercheck demo-data --out data/another-demo --days 7 --seed 17
drawercheck import --dir data/another-demo --db another-demo.db
```

Importing the same files again prints `already imported; skipped` and adds
nothing. The [demo scenarios](docs/DEMO_SCENARIOS.md) list the deliberately
planted problems and the 18 leads they produce. If you leave out `--db`, the
database is `./drawercheck.db`.

### Run the checks and explain one shift

```sh
drawercheck reconcile --db demo.db
drawercheck explain 2026-09-03-R1 --db demo.db
```

This example shift expected $518.75, counted $498.75, and is $20.00 short. It
gets a cash-difference lead and a single-bill hint. It has a verifier and a
note, so there is no missing sign-off lead.

- `reconcile` accepts `--from`, `--to`, `--db`, and `--config`. Running it again
  replaces earlier results for those dates.
- `config.toml` holds the example settings. If the file is missing, built-in
  defaults are used and a notice says so. Changing settings, or importing new
  records, clears earlier results so different settings are never mixed.
- `explain` uses the settings saved when the checks ran, and also shows that
  day's bank-deposit leads.
- After upgrading from an older version, run `drawercheck reconcile` once without
  dates to refresh saved results.

### Export reports

```sh
drawercheck report --db demo.db
drawercheck report --db demo.db --date 2026-09-03
drawercheck report --db demo.db --format csv --out flags.csv
drawercheck report --db demo.db --format html --out review.html
```

Text on the terminal is the default. Reports never rerun the checks; every
date you ask for must already be checked, or the error names the first
unchecked date. `--date` cannot be combined with `--from` or `--to`.

Real output from the demo, shortened:

```text
DAILY SUMMARY
Date       | Shifts | Balanced | Over | Short | Incomplete | Open | Info | Warn | Review | Expected deposit
-----------+--------+----------+------+-------+------------+------+------+------+--------+-----------------
2026-09-01 | 2      | 2        | 0    | 0     | 0          | 0    | 0    | 0    | 0      | $2,100.61
2026-09-02 | 2      | 2        | 0    | 0     | 0          | 0    | 0    | 0    | 0      | $2,489.98
2026-09-03 | 2      | 1        | 0    | 1     | 0          | 0    | 1    | 0    | 1      | $2,698.27

REVIEW FLAGS
[review] 2026-09-03 2026-09-03-R1 R01_VARIANCE: Short by $20.00. Recount recommended.
[info] 2026-09-03 2026-09-03-R1 R02_SINGLE_DENOMINATION: Variance equals one $20 bill. Check for a miscounted or misplaced bill.
```

All formats share the same data:

- **Text and web page:** a daily summary, every review lead, totals by
  cashier, and each shift's amounts. Days with only bank entries show
  `Not calculated (no shifts)` for expected cash.
- **Web page:** a single offline file with light and dark modes, print
  styling, and tables that scroll on narrow screens.
- **Spreadsheet (CSV):** one row per lead. Every cell is protected so a
  spreadsheet cannot run it as a formula.

Report files are replaced safely: if writing fails, the previous file is kept.
A report can never overwrite the database.

### Analyze deposit review leads with SQL

From the repository root, import the committed fictional CSVs into a fresh
database and reconcile the whole month:

```sh
drawercheck import --dir data/demo --db portfolio-demo.db
drawercheck reconcile --db portfolio-demo.db
drawercheck analyze-deposits --db portfolio-demo.db
```

The JSON output shows deposit review leads for days when every drawer was
within variance tolerance. Data-integrity leads, such as an invalid closing
time, can still apply. The output also shows days with drawer records whose
expected deposit could not be calculated.

| Business date | Drawers within tolerance | Finding | Expected | Recorded |
| --- | ---: | --- | ---: | ---: |
| September 16, 2026 | 2 of 2 | Missing bank entry in the matching window | $8,093.54 | Unknown |
| September 21, 2026 | 2 of 2 | Recorded deposit $100.00 below expected | $10,105.90 | $10,005.90 |
| September 25, 2026 | 1 of 2 | Expected deposit unknown because a cash count is missing | Unknown | Unknown |

The runner loads the completed report and stages one row per shift, one row
per report date, and at most one saved deposit review lead per business date.
Run the SQL through `analyze-deposits`, which builds those tables in memory.
The query groups shifts before joining by business date.
The bank posting date comes from the saved matching evidence and can differ
from the business date. An ambiguous match or a missing entry leaves the
recorded amount and difference unknown. Bank-only dates are outside the
query's scope.

Python calculates cash amounts and determines the matching evidence. The
snapshot and JSON store known amounts as strings of integer cents so even
totals outside SQLite's integer range retain every digit. Unknown amounts
appear as `null`.

On the 60-shift demo, `EXPLAIN QUERY PLAN` on SQLite 3.53.1 showed one scan of
the shift outcomes for grouping. SQLite then used the two day-level primary
key indexes to look up the expected amount and review lead for each date.
[SQL query](src/drawercheck/sql/analytics/balanced_drawers_deposit_review.sql)
[Tests](tests/test_analytics.py)

### Analyze rolling shortage patterns with SQL

After reconciling the full fictional demo as shown above, run:

```sh
drawercheck analyze-shortages --db portfolio-demo.db
```

The command uses the saved R04 policy and requires a completed reconciliation
across all imported dates. It returns a JSON list of qualifying windows,
or `[]` when none qualify. With the default policy, the demo shows three
qualifying shortages in the window ending September 14 and four in the
window ending September 18. Both windows contain ten shifts.

| Shift | Shifts in window | Qualifying shortages |
| --- | ---: | ---: |
| `2026-09-14-R1` | 10 | 3 |
| `2026-09-18-R1` | 10 | 4 |

The query uses a SQLite `ROWS` window per cashier, ordered by business date,
opening time, and shift code. Every shift occupies one position, including
the current shift and any open or incomplete shifts. A known shortage at
or above the saved warning threshold adds to the tally. A window can qualify
even when its current shift is within tolerance or has unknown cash. A
qualifying window is a lead to review the records. Python supplies the exact
integer-cent comparison and SQL counts the qualifying shifts.
[SQL query](src/drawercheck/sql/analytics/rolling_shortages.sql)
[Tests](tests/test_analytics.py)

### Generate the fictional weekday experiment

Run from the project root. Choose a new output directory each time:

```sh
drawercheck weekday-data --out data/private/weekday-experiment --seed 42
drawercheck import --dir data/private/weekday-experiment/control --db data/private/weekday-experiment/control.db
drawercheck import --dir data/private/weekday-experiment/comparison --db data/private/weekday-experiment/comparison.db
drawercheck reconcile --db data/private/weekday-experiment/control.db
drawercheck reconcile --db data/private/weekday-experiment/comparison.db
```

Each variant has 168 fictional closings across two registers and 12 weeks.
The comparison omits six $25 paid-outs from the R1 Tuesday POS records
and three R2 Saturday counts. Both variants use the same underlying cash
movements and bank deposits. The separate `scenario_manifest.json` records
the nine omissions for validation.

Under the default policy, R1 Tuesdays are short on 0 of 12 control shifts
and 6 of 12 comparison shifts. R2 Saturdays have known variances on 12 of
12 control shifts and 9 of 12 comparison shifts. The three missing counts
also leave those days' expected deposits unknown.
[Experiment design](docs/PLAN.md#weekday-experiment)
[Generation and reconciliation tests](tests/test_weekday_experiment.py)

### Analyze weekday shortages and coverage

Run the query once per reconciled database:

```sh
drawercheck analyze-weekdays --db data/private/weekday-experiment/control.db
drawercheck analyze-weekdays --db data/private/weekday-experiment/comparison.db
```

The JSON output has one row per register and business weekday. `imported_shifts`
counts each imported shift row in the group, including multiple closings for
the same register and date. Shortage rate divides short closings by closings
with a known variance. Coverage divides known-variance closings by
`imported_shifts`. Detecting absent shift rows requires a separate schedule.
Both rates are rounded to basis points, where 100 basis points equal 1%.

The amount short per $1,000 in cash sales uses only shifts with known
variance and positive cash sales. Monetary fields are exact strings of
cents, with the per-$1,000 amount rounded to the nearest cent. A rate
without an eligible denominator is `null`. The CLI stages reconciliation
results in memory and registers the exact sum used by the packaged query.
[Case study](docs/CASE_STUDY.md)
[SQL query](src/drawercheck/sql/analytics/weekday_shortages.sql)

## Preparing your own CSV files

DrawerCheck needs seven files with the exact column names in the
[input contract](docs/PROJECT_BRIEF.md#5-csv-input-contract-and-import-rules-folder-datademo):
`cashiers.csv`, `registers.csv`, `shifts.csv`, `pos_totals.csv`,
`safe_drops.csv`, `cash_counts.csv`, and `bank_deposits.csv`.

- Money uses exactly two decimal places, such as `1250.75`.
- Cash counts use one row per bill or coin value, with a whole-number quantity.
- Column order can vary. Missing, extra, or repeated column names are errors.
- Files saved from Excel as UTF-8 work, including quoted commas, quoted line
  breaks, and Windows line endings.
- IDs and shift codes cannot start or end with spaces. Invisible control
  characters are rejected so text cannot disguise the output.
- Each error names the file, line, column, and problem. A failed import changes
  nothing, because all seven files are saved together or not at all.
- Records already in the database cannot be overwritten. Import only new
  records, or use a fresh database.

The [troubleshooting guide](docs/TROUBLESHOOTING.md) explains ten common error
messages, with checks and fixes.

## Web request layer (for developers)

Select **Explore analytics** on Start to open `/analytics`. This read-only
report explains a $100 deposit difference, weekday patterns and repeat
shortages using fixed fictional data. Each section includes the SQL and
commands to reproduce its results. From an installed checkout, run
`python scripts/analytics_snapshot.py` to print fresh results for comparison
with the [packaged figures](src/drawercheck/sql/analytics/example.json).

The interactive demo supports example runs, uploads, drawer details,
filtered results, downloads and a separate single-drawer closing workflow.
Results are kept only while the page is open.
M10 checks cover keyboard access, narrow layouts,
200% text, and automated accessibility in Chrome and WebKit. The 320 x 200
reflow test is distinct from actual browser zoom, which remains unverified.
See the [current checklist](docs/M10_CHECKLIST.md) for evidence and limits.
The public demo is deployed from the [Render Blueprint](render.yaml) and live at
[https://drawercheck.onrender.com](https://drawercheck.onrender.com).
The block 6 repair uses two single-threaded sync workers with a 30-second
processing watchdog. User-provided deployment logs show commit `332f01b`,
`Using worker: sync`, and two workers starting. The user reported the other
deployment checks passing on 2026-10-26. See the
[repair notes](docs/M8_BLOCK6_REPAIR.md#public-deployment-confirmation-2026-10-26).
Install the optional packages and run the web tests:

```sh
pip install -e ".[dev,web]"
pytest -q
```

The optional [Browser checks workflow](.github/workflows/browsers.yml)
runs the Flask app locally on a GitHub runner in Chrome and WebKit.
Maintainers can start it from Actions or with `gh workflow run browsers.yml`.
The regular Python jobs skip these cases.

To run them locally, point to a Playwright install. Set
`DRAWERCHECK_WEBKIT_EXECUTABLE` only when using a separate WebKit build.

```sh
DRAWERCHECK_PLAYWRIGHT_MODULE=/absolute/path/to/node_modules/playwright \
DRAWERCHECK_WEBKIT_EXECUTABLE=/path/to/ms-playwright/webkit-XXXX/pw_run.sh \
pytest -q tests/test_web_browser.py
```

To look at the page on your own computer, run
`flask --app drawercheck.web:create_app run` and open the address it prints.

Flask handles web requests using the same Python code as the command line.
Gunicorn runs the app on Linux and macOS hosts, and is not installed on Windows.
The app is created by `drawercheck.web:create_app()`.

| Request | Sends | Returns |
| --- | --- | --- |
| `GET /` | Nothing | The website page, with its local styles and fonts |
| `GET /analytics` | Nothing | A fixed fictional report with three SQL queries |
| `POST /api/demo` | Nothing | Full results for the built-in example |
| `POST /api/check` | The seven CSV files | Full results for those files |
| `POST /api/drawer` | One drawer's entries as JSON | That drawer's result and which checks ran, for the Close a drawer page; see the [contract](docs/M11_CONTRACT.md). |
| `GET /examples/<file>` | Nothing | One of the seven example CSVs, to download |

Results come back as one JSON response containing summaries, shift
explanations, review leads, and all three reports. Money is already formatted,
and Python also sends the count-sheet line totals, the results summary counts,
and the plain words for each code, so the browser never does cash arithmetic. Each request uses its own temporary
database, which is deleted before the response is sent. Nothing is saved on the
server.

Limits keep the public demo responsive. They apply only to the website, not the
command line:

| Limit | Value |
| --- | --- |
| Whole upload | 2 MiB |
| Registers / people | 5 / 100 |
| Shifts and sales-total rows | 1,000 |
| Cash-count rows | 12,000 |
| Bank deposits / safe drops | 2,000 each |
| Characters per value | 256 |
| Whole response | 10 MB |

Uploads over a limit get a short, plain error explaining what to change. The
built-in example uses 2 registers, 5 people, and 60 shifts. See the
[request details](docs/WEB_PLAN.md#m7-request-contract-and-handoff) for the
full contract.

## Project setup for development

```sh
git clone https://github.com/GutsJr75/DrawerCheck.git
cd DrawerCheck
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest -q
ruff check . && ruff format --check .
drawercheck --help
```

- Use Python 3.12 or newer (3.13 or 3.14 recommended). If your system calls it
  `python3`, use that name in the `venv` command.
- Python must include SQLite 3.37.0 or newer. DrawerCheck checks this and
  explains how to fix an older version.
- The `[dev]` extra adds the test runner (pytest) and code checker (Ruff). The
  command-line tool itself needs nothing beyond Python and makes no network
  calls.
- Running `drawercheck` with no arguments prints help. Invalid input prints a
  short message, never a Python traceback, and exits with code 1.

Design choices worth knowing:

- Money is stored and calculated as whole cents, never as decimals that can
  round. For example, `parse_dollars("0.10")` returns `10`, and
  `format_cents(125075)` returns `"$1,250.75"`.
- Each run of checks uses the whole imported history before filtering by date,
  so asking for one day gives the same leads as checking the whole month.
- A date with no leads is marked as checked, so "no problems found" can be told
  apart from "never checked".

Libraries and tools, in plain language:

| Tool | Why it is here |
| --- | --- |
| Python standard library and SQLite | Read CSVs, check exact amounts, and save the command-line records in a local database; the core needs no extra runtime packages. |
| Flask and its Jinja templates | Receive uploads and serve the website using the same Python calculations as the command line. |
| Gunicorn | Run Flask on the public host with separate workers that can be replaced if stalled. |
| Bundled JavaScript | Change views, choose files, filter results, and download reports; it does not calculate cash amounts. |
| pytest and Ruff | Run automated checks and check Python code style and formatting. |
| setuptools | Package the Python code and website assets for installation. |

## Limitations in detail

- **Learning project with fake data.** This is not a tool for real cash
  control, and it is not accounting or legal advice. The project claims no
  banking, compliance, or accounting expertise.
- **Example thresholds.** The settings are examples, not industry standards.
- **Temporary public runs.** The website has no accounts or saved run history.
  Request workspaces are normally removed before the response is sent; a forced
  process kill cannot guarantee Python cleanup runs. The free host can sleep,
  and the worker watchdog is not an exact deadline measured from your click.
  Uptime, traffic capacity, and Render peak memory have not been established.
- **One closing shift per register per day.** Every register listed in
  `registers.csv` is expected on every date that has shifts. There is no store
  calendar, so a day missing from the shift files cannot be detected.
- **Simple bank matching.** Exact matches are reserved first for every day;
  remaining days are then compared with the entries left over, in date order.
  Equal amounts and overlapping date windows can still pick the wrong day. For
  example, if September 1 and 2 each expect $100.00 and the only $100.00 entry
  is dated September 2, September 1 takes it, even if its reference names
  September 2. September 2 is then flagged as missing.
- **Not handled:** one deposit covering several days, several deposits added
  together, weekends and holidays (only a calendar-day window is used), and
  real POS or bank connections. A missing-deposit lead describes the imported
  files, not a real overdue payment.

## Verification

These are the checks actually observed, with their dates. Nothing here is
inferred from a local run.

- **Analytics and Results, 2026-12-23.** Chrome 159 passed the public
  Start, Analytics, Results and Drawer flow, including filter restoration
  and a fictional CSV upload. All nine fetched static files matched
  `a4c6ac9`. The site does not expose its server commit. The
  [core checks for that revision](https://github.com/GutsJr75/DrawerCheck/actions/runs/51245210790)
  passed on Python 3.12, 3.13 and 3.14. The separate
  [Chrome and WebKit run](https://github.com/GutsJr75/DrawerCheck/actions/runs/51245209922)
  passed against the local app in CI, including Results at 320 px and 200% text.
- **Hosted release:** on 2026-10-28 the public assets matched block 7 commit
  `62650f9`. Chrome and WebKit each passed the public example, fake upload,
  reports, and refresh checks. See the [hosted evidence](docs/M10_BLOCK7_HOSTED.md).
- **Automated checks:** [GitHub Actions run 40706484429](https://github.com/GutsJr75/DrawerCheck/actions/runs/40706484429)
  for `62650f9` passed on Python 3.12, 3.13, and 3.14, including both Ruff
  checks and optional web/server tests, observed on 2026-10-28. That block's
  local checks passed 729 tests and 216 Chrome/WebKit accessibility scans with
  no detected violations.
- **Verified locally only:** the [October 29 upload repair](docs/M10_UPLOAD_REPAIR.md),
  which stops an old check from updating replaced files and adds opt-in
  browser regression checks (731 tests pass with them enabled), and the
  November 3 layout fixes. No hosted check has been recorded for them.
- **Not yet verified:** actual 400% browser zoom, a real screen reader, and
  first-time-user testing. No accessibility certification is claimed. The
  [redesign checklist](docs/M10_CHECKLIST.md) separates passes and open checks.
- **M11 closing workflow, local checks:** 838 tests with browser
  checks enabled, 14 committed Chrome and WebKit browser cases, 128
  accessibility scans without violations, and 96 text-size and reflow checks.
  Participant testing, a real screen reader, and actual 400% zoom remain
  unverified. [M11 checklist](docs/M11_CHECKLIST.md)
- **M11 closing workflow, hosted check:** on 2026-12-22, Chromium completed
  the fictional Close a drawer, Review a drawer, recount, and closing-sheet
  download against the public demo. Its CSS, JavaScript, and logo matched
  the files in `3dcc4bb`. [Hosted evidence](docs/M11_CHECKLIST.md#hosted-closing-workflow)
- **M11 repair, GitHub Actions:** the repair commit `cb2c1ef` passed the
  Python 3.12, 3.13, and 3.14 matrix. The later `main` commit `c8b0e09`
  also passed. Both runs were checked on 2026-12-22.
  [Repair run](https://github.com/GutsJr75/DrawerCheck/actions/runs/41965835030)
  [Main run](https://github.com/GutsJr75/DrawerCheck/actions/runs/45525912324)

## More documentation

- [Closing workflow plan](docs/M11_PLAN.md) and [walkthrough](docs/M11_BLOCK1.md) for the manual-entry path.
- [Closing workflow checklist](docs/M11_CHECKLIST.md): what M11 verified and what is still open.
- [Redesign checklist](docs/M10_CHECKLIST.md): verification and open checks.
- [How it works](docs/HOW_IT_WORKS.md): formulas, a worked example, and every rule.
- [Troubleshooting](docs/TROUBLESHOOTING.md): ten exact error messages, with checks and fixes.
- [Demo scenarios](docs/DEMO_SCENARIOS.md): the planted problems and their expected leads.
- [Core checklist](docs/CORE_CHECKLIST.md): what was verified, and how.
- [M8 delivery checklist](docs/M8_CHECKLIST.md): website evidence and remaining manual checks.
- [Interview notes](docs/INTERVIEW_NOTES.md): pitches, honest answers, and resume options.
- [Milestone plan](docs/PLAN.md) and [website plan](docs/WEB_PLAN.md): scope and decisions.
- [Learning log](docs/LEARNING_LOG.md): what was built and checked at each step.
- [Screenshot timeline](docs/screenshots/README.md): dated pictures of the website as each block was built.
- [Original project brief](docs/PROJECT_BRIEF.md): the starting requirements.
  Its website and hosting exclusions were later replaced by the approved
  website plan.

## Further reading

These are background sources, not standards this project implements or is
certified against. The [plan](docs/PLAN.md#reference-review) notes any access
problems and replacements.

- [WCPOS reconciliation reports](https://docs.wcpos.com/reports/reconciliation): expected drawer amounts.
- [Shopify cash-drawer balancing](https://www.shopify.com/blog/balancing-a-cash-drawer): closing practices.
- [Beancount end-of-day close guide](https://beancount.io/blog/2026/09/14/end-of-day-close-z-reports-cash-drawer-daily-sales-reconciliation-guide): background on separate close records.
- [Beancount daily cash and deposit guide](https://beancount.io/blog/2026/10/12/daily-sales-reconciliation-cash-heavy-business-pos-till-bank-deposit-guide): background on the deposit handoff.
- [Manifestly cash-handling checklist](https://app.manifest.ly/public/checklists/cash-handling-checklist): examples of review steps.
- [HotSchedules mobile cash reconciliation](https://help.hotschedules.com/hc/en-us/articles/28816788225293-MacromatiX-Mobile-Cash-Reconciliation): the official replacement reviewed when the original supplied link could not be retrieved.
- [AccountingTools cash over and short](https://www.accountingtools.com/articles/what-is-the-cash-over-and-short-account.html): terminology background.
