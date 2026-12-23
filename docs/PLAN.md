# DrawerCheck plan

## Where things stand

- **Website copy polish complete locally (2026-12-23).** Rewrote web-facing
  headings, paragraphs, labels, validation messages, coverage descriptions,
  and the closing sheet for a consistent, plain-spoken product tone without
  changing calculations, SQL, or CSS/JS size (87,823 / 90,000 bytes).
  Updated unit/browser assertions, regenerated the sample closing sheet,
  and captured [copy polish screenshots](screenshots/2026-12-23-copy-polish/).
  856 tests passed (16 opt-in Node browser cases skipped), both Ruff checks
  passed, and Chromium 320 px / 200% text overflow checks passed. Pushing,
  Node-driven Chrome/WebKit CI, and live Render deployment remain pending.
  [Learning log](LEARNING_LOG.md#2026-12-23-website-copy-polish)

- **Analytics UI Block 4 complete (2026-12-23).** Chrome and WebKit
  passed the browser suite, including Results at 320 px and 200% text.
  On Render, Chrome passed the example, analytics, filter and fictional
  upload checks. Date groups list each matching rule title and keep
  their priority under filters.
  [Mixed lead screenshots](screenshots/2026-12-22-analytics-block4/)
  show two leads on one date. [Verification](LEARNING_LOG.md#2026-12-22-analytics-ui-block-4)

- **Analytics UI Block 3 complete locally (2026-12-22).** Results separates
  drawer status from review leads. Start and Analytics now use consistent
  column spacing. [Screenshots](screenshots/2026-12-22-analytics-block3/)

- **Analytics UI Block 2 complete locally (2026-12-22).** Start gives
  the example and analytics priority. Uploads and manual entry stay
  directly accessible. [Start and report screenshots](screenshots/2026-12-22-analytics-block2/)

- **Analytics UI Block 1 complete locally (2026-12-22).** Start links to the
  new report. [Desktop and phone screenshots](screenshots/2026-12-22-analytics-block1/)
  show the fictional examples. [Remaining UI work](#analytics-and-usability)

- **Python 3.14 test repair published and verified in CI:**
  deep JSON still must return HTTP 400, allowing the two existing plain
  rejection messages, and a controlled recursion-error test checks its exact
  friendly reply. The repair commit `cb2c1ef` passed on Python 3.12, 3.13,
  and 3.14. The later `main` commit `c8b0e09` also passed. See
  [repair evidence](M11_PY314_REPAIR.md#github-actions-verification).

- **Brand refresh complete locally (authorized 2026-11-04):** the user
  requested a professional replacement for the drawer-and-tick icon. The
  shared header now uses an original DC monogram and a stronger wordmark,
  with matching favicon and light/dark vector assets. See
  [brand evidence](BRAND_REFRESH.md). This visual block does not advance M12
  or repair the separately diagnosed Python 3.14 CI test.

- **Portfolio Step 1, Block 1 complete (2026-12-22):** checked GitHub Actions
  and updated the verification records. See the
  [portfolio roadmap](#portfolio-roadmap).
- **Portfolio Step 1, Block 2 complete (2026-12-22):** the public M11 closing
  flow passed in Chromium with fictional case B. The first count, recount,
  sign-off, and download matched the expected results. Participant,
  screen-reader, and actual zoom checks remain open. M12, R06, and R07 stay
  deferred. [Hosted evidence](M11_CHECKLIST.md#hosted-closing-workflow)
- **Portfolio Step 1, Block 3 complete (2026-12-22):** the README highlights
  the fictional September 21 deposit discrepancy and the SQLite
  duplicate-lookup work limit. [Project highlights](../README.md#project-highlights)
- **Portfolio Step 2, Block 1 complete (2026-12-22):** the offline
  `analyze-deposits` command runs a standalone SQL query over the completed
  report. The demo gives two deposit leads on days with balanced drawers
  and preserves the unknown expected deposit on September 25.
  [Run the analysis](../README.md#analyze-deposit-review-leads-with-sql)
- **Portfolio Step 2, Block 2 complete (2026-12-22):** `analyze-shortages`
  uses a packaged SQLite window query and the saved R04 policy. Tests
  compare it with Python results and cover missing cash, tied timestamps,
  and shortages leaving the window.
  [Run the analysis](../README.md#analyze-rolling-shortage-patterns-with-sql)
- **Portfolio Step 3, Block 1 complete (2026-12-22):** audited the default
  demo and specified a paired 12-week fictional dataset for the weekday
  coverage analysis.
  [Weekday experiment](#weekday-experiment)
- **Portfolio Step 3, Block 2 complete (2026-12-22):** `weekday-data`
  generates both variants and the scenario manifest. Each variant imported
  and reconciled independently. The comparison has six short R1 Tuesdays
  and three R2 Saturdays with unknown variances.
  [Reproduce the inputs](../README.md#generate-the-fictional-weekday-experiment)
- **Portfolio Step 3, Block 3 complete (2026-12-22):** `analyze-weekdays`
  groups reconciled shifts by register and weekday. The seed-42 case
  study records the Tuesday shortage and Saturday coverage results with
  their denominators. [Case study](CASE_STUDY.md)
- **Portfolio Step 4, Block 1 complete (2026-12-22):** published the
  weekday chart and README highlights in `9b7c4a3`. The follow-up explains
  why six short Tuesdays produced zero R04 repeat alerts and adds a
  [SQL interview walkthrough](INTERVIEW_NOTES.md#sql-interview-walkthrough).
- **M11 block 1 complete locally (authorized 2026-11-04):** the fictional
  closing walkthrough, field mapping, expected answers, task script, and
  observation sheet are in [M11_BLOCK1.md](M11_BLOCK1.md), with the
  participant handout in [M11_PARTICIPANT_PACKET.md](M11_PARTICIPANT_PACKET.md). Answers were
  confirmed with the real CLI. Participant testing is pending; the agent's
  walkthrough of the current site is not a user test. No application code.
- **M11 block 2 complete locally (authorized 2026-11-04):** the README now
  opens with purpose, the demo, an example result, screenshots, and short
  limitations. Milestone status is a short table; dated test, CI, and hosting
  evidence moved to a Verification section. No evidence files were moved.
- **M11 block 3 drafted (authorized 2026-11-04):** the input and check
  contract is in [M11_CONTRACT.md](M11_CONTRACT.md). The user's reviewer
  confirmed the revised contract ready for block 4 on 2026-11-04.
- **M11 block 4 complete locally (authorized 2026-11-04):** `POST /api/drawer`
  checks one entered drawer in memory with the shared calculations and five
  rules called by name, reports per-rule coverage, and lists every field
  problem at once. Tests cover the walkthrough cases and CSV-path parity.
- **M11 block 5 complete locally (authorized 2026-11-04):** Close a drawer
  and a minimal Review, reachable by address only until block 6 adds
  coverage. Budget raised to 90,000 bytes; performance measured before and
  after with no consistent slowdown. See [block 5 evidence](M11_BLOCK5.md).
  A same-day repair after an outside review clears messages for hidden
  fields and ties choice messages to their controls, with a browser test.
- **M11 block 6 complete locally (authorized 2026-11-04):** Review a drawer
  shows the tape, count lines, leads, which checks ran, and a sign-off with
  Check again; Start now links to Close a drawer. See
  [block 6 evidence](M11_BLOCK6.md).
- **M11 block 7 complete locally (authorized 2026-11-04):** an optional
  recount is checked while the first count is kept and compared, both from
  Python. See [block 7 evidence](M11_BLOCK7.md).
- **M11 block 8 complete locally (authorized 2026-11-04):** Review downloads
  a self-contained HTML closing sheet with both counts, supplied reviewer
  details, settings, and check coverage. It opens offline and has print
  styling. See [block 8 evidence](M11_BLOCK8.md). No push or deployment.
- **M11 block 9 complete locally (authorized 2026-11-04):** end-to-end,
  keyboard, refresh, Cancel, failure, safe-text, text-size, reflow, and
  accessibility checks in Chrome and WebKit; one fix stacks count lines at
  large text on narrow screens; readable times on the closing sheet. See
  [block 9 evidence](M11_BLOCK9.md) and the [M11 checklist](M11_CHECKLIST.md).
  Participant, screen-reader, and actual zoom checks remain open.
  A same-day repair runs every web test in CI, commits the large-text browser
  test, and makes the closing sheet follow text size.
- **Delivered:** M0 through M8 block 7, including the command-line core, web
  request layer, four website views, public hosting, and documentation wrap-up.
  The public learning demo is at
  [drawercheck.onrender.com](https://drawercheck.onrender.com).
- **Verified on GitHub:** [run 40426134663](https://github.com/GutsJr75/DrawerCheck/actions/runs/40426134663)
  passed for M9 block 1 commit `c5af7a4` on Python 3.12, 3.13, and 3.14, including
  optional web/server tests. Inspected on 2026-10-26; no hosted result is
  claimed for the later documentation commit.
- **Block 6 deployment follow-up closed:** user-supplied Render screenshots
  show `332f01b`, sync workers, and processes 59/60 at one startup. The user
  reports the other checks passing. See `docs/M8_BLOCK6_REPAIR.md` for the
  separation between screenshot, user-reported, local, and hosted evidence.
- **Remaining manual validation:** no real screen reader has been run. The
  user confirmed on 2026-10-26 that no unfamiliar participant has tried the
  app and deferred a possible friend usability check. These are not passes or
  full accessibility certification. See `docs/M8_CHECKLIST.md`.
- **Results and evidence:** `docs/CORE_CHECKLIST.md`, `docs/M8_CHECKLIST.md`,
  and `docs/LEARNING_LOG.md`.
- **M9 authorized (2026-10-26):** build optional rules in three contained blocks:
  R03 swapped-digit hint, R06 no safe drop, then R07 unusual refunds/voids with
  a shortage. Block 1 (R03) is complete, pushed, passing on GitHub, and live.
  Local verification passed 708 tests. The public example and seven-file fake
  upload both returned the expected 18 leads on 2026-10-26. See
  `docs/M9_BLOCK1.md` for exact checks and limits.
  R06 and R07 remain unfinished; the approved M10 redesign comes first.
- **M10 block 1 complete locally (authorized 2026-10-26):** after finalizing
  [REDESIGN_PLAN.md](REDESIGN_PLAN.md), the user approved implementation of
  block 1 before the remaining M9 rules. Shared ledger colours, self-hosted
  Atkinson fonts, responsive type/spacing, logo, header, breadcrumbs, footer,
  and scrollbar styles now apply to all views. Final local verification:
  709 tests, both Ruff checks, and Chrome checks at 320/1,280 px in both themes.
  [Block 1 evidence](M10_BLOCK1.md) records screenshots and audit limitations.
  No new hosted CI or deployment result is claimed.
- **M10 block 2 complete locally (authorized 2026-10-26):** the user's "go for
  block 2" authorized the Results summary and layout. Results now separates
  drawers, drawer leads, and whole-day leads in a Full run slip. Filters,
  secondary downloads, and level definitions form a responsive side column.
  Python supplies the added counts and weekday labels, including overnight
  clock dates. That block kept the list flat. See
  [block 2 evidence](M10_BLOCK2.md).
  Review checkboxes and report restyling remain deferred.

- **M10 block 3 complete locally (authorized 2026-10-27):** Results now groups
  all 18 example leads into nine drawers and two whole-day dates. Unfiltered
  sections use server counts; filtered groups preserve full-run drawer order
  and overall level. Added More detail previews and kept rule-code access,
  exact outcomes, native controls, and report contents. Local checks include
  48 filter combinations and seven synthetic edge cases. See
  [block 3 evidence](M10_BLOCK3.md). The user reports pushing `b777b7a` before
  authorizing block 4; no new hosted CI or deployment result was inspected.

- **M10 block 4 complete locally (authorized 2026-10-27):** Drawer details
  now has a human title, exact Expected/Counted/Difference strip, qualified
  input ticks, supplied-zero row toggle, rule-specific limits, and Next through
  the filtered review order without wrapping. Verified every example drawer
  and seven synthetic count/input cases. See [block 4 evidence](M10_BLOCK4.md).
  No new hosted CI/deployment claim.

- **M10 block 5 complete locally (authorized 2026-10-27, completed 2026-10-28):**
  Start now puts its entry actions before the example description, qualifies
  the shared tape's input ticks, and explains Count, Compare, Review in a
  numbered sequence. The always-visible sleeping-server hint is removed;
  request notices, Cancel, retry, upload, and refresh recovery remain.
  See [block 5 evidence](M10_BLOCK5.md). No new hosted CI or deployment claim.

- **M10 block 6 complete locally (authorized 2026-10-28):** Prepare files
  has two numbered steps, a native chooser/drop area, compact file rows with
  qualified Ready ticks, named missing-file guidance, and responsive side help.
  File replacement, real validation errors, focus links, size limits, Cancel,
  and retry are verified. See [block 6 evidence](M10_BLOCK6.md).
  No new hosted CI or deployment claim.

- **M10 block 7 local checks complete (authorized 2026-10-28):** fixed the
  tape's invalid region role and Chrome's expanded-count overflow. Final local
  checks pass 729 tests and 216 Chrome/WebKit accessibility scans; original
  drawer records, all flags, and reports agree. README, interview notes, and
  [M10 checklist](M10_CHECKLIST.md) record actual evidence. Block 6 CI run
  40664015982 and its public smoke check are observed. The two fixes were
  initially pending publication; the hosted follow-up below closes that gap.
  Actual 400% browser
  zoom, a screen reader, and first-time-user testing remain unverified.
  See [block 7 evidence](M10_BLOCK7.md). No push or deployment performed.
  Stop for **next**; do not begin the remaining M9 rules automatically.

- **M10 block 7 hosted follow-up complete (authorized 2026-10-28):** the
  user's "do block 7" authorizes the remaining hosted checks. Published runtime
  assets and markup match `62650f9`; CI run 40706484429 passes all three Python
  versions. Chrome/WebKit each pass the example, fake upload, drawer, three
  reports, refresh, and eight focused repair scans. See
  [hosted evidence](M10_BLOCK7_HOSTED.md). This follow-up changes documentation
  only; the agent did not push or deploy. Manual validation gaps remain open.
  At that follow-up, M9 R06 was next, then R07. The 2026-11-04 roadmap above
  now takes priority; neither rule has been implemented.

- **M10 upload repair complete locally (authorized 2026-10-29):** the
  whole-M10 review found
  that replacing a CSV while checking could apply the old response to the new
  selection. The user's "Go for it" authorizes this contained repair and
  repeatable browser regression coverage before R06. Accepted files now stop
  the pending upload wait; unknown filenames leave it running. See
  [repair evidence](M10_UPLOAD_REPAIR.md). Final checks pass 731 tests with
  optional browser QA enabled, both Ruff checks, and JavaScript syntax checks.
  Publication and hosted verification
  of this repair remain separate from the earlier M10 hosted release.

- **Hallmark polish complete locally (authorized 2026-11-03):** a static and
  rendered design audit with the Hallmark skill found three small CSS items,
  now fixed. See decision 82. Eyebrow and side-stripe findings were reviewed
  and kept on purpose. A large-text overflow found by the follow-up checks was
  fixed (decision 83). No push or deployment performed.

How the scope grew:

- 2026-10-22: the user approved a public interactive demo, built in M7 and M8
  after the core milestones. `docs/WEB_PLAN.md` holds the agreed web scope.
- 2026-10-22: the design direction was set: a minimal, professional interface
  for beginners, with focused views and optional explanations. The audience,
  wording, and usability decisions are in `docs/WEB_PLAN.md` and `DESIGN.md`.
  That update was design only; each later milestone was authorized separately.
- 2026-11-04: the user chose both cashier and manager tasks, on separate
  pages, and authorized updating the plan. [M11_PLAN.md](M11_PLAN.md) records
  the research-based assumptions, walkthrough, README cleanup, temporary
  one-drawer workflow, and a later local saved-records milestone. Planning
  approval does not authorize those work blocks or real-data operation.

## Purpose and boundaries

DrawerCheck is a personal learning project using fictional data for **Demo Store #001**. It compares a closing drawer count with POS records, flags differences for human review, and later compares daily cash with simplified bank deposits. It must be simple enough to explain in a job interview.

Build an offline Python command-line core with SQLite, integer cents, and text, HTML, and CSV reports. The core's runtime dependencies are standard library only. Development tools are pytest and Ruff. Use Python 3.12-compatible code, a `src` layout, setuptools, and the `drawercheck` console command. Add a separately installed Python web layer for the public demo after the core is complete.

Do not build POS or bank integrations, user accounts, machine learning, compliance features, additional currencies, tips, payroll, or bank file formats. Hosting the public demo is included in the revised scope. R03, R06, and R07 are optional and require a later request. Flags describe records, never conclusions about people. Do not claim business use, loss reduction, professional expertise, or compliance with a standard.

### Approved scope amendment: public frontend

On 2026-10-22 the user chose both a polished recruiter demo and an interface for uploading CSVs and running checks. They then explicitly chose a **public app where visitors can upload CSVs and run checks**. This supersedes the original brief's exclusions of web UI and cloud hosting for this demo, and permits optional web dependencies. The original brief stays unchanged as a historical record; this plan and the [web plan](WEB_PLAN.md) record the amendment.

Use Flask to connect browser requests to the existing Python functions, with HTML, CSS, and minimal JavaScript for interaction. The browser must not recalculate money or rules. Each run uses an isolated temporary database; there is no shared visitor ledger, login system, or saved run history. Public uploads are for synthetic demo data only. Keep the command-line installation independent of web packages, and keep the downloadable HTML report self-contained and free of JavaScript.

The original 10 to 20 hour estimate covered the core scope. The additional web milestones expand that scope; do not promise the original estimate still covers the whole project. Continue splitting work into blocks intended to fit within one hour. No web implementation starts during M2 through M6.

### Workflow roadmap amendment (planning authorized 2026-11-04)

Plan separate **Close a drawer** and **Review a drawer** pages that share one
temporary drawer record. Start with fictional task walkthroughs and README
cleanup before writing application code. M11 adds manual entry without the
seven-file preparation requirement; it does not replace the existing CSV or
example paths. Python continues to own all cash calculations and rule results.

M11 has no saved history, logins, access restrictions between the two pages,
or cross-device handoff. It must disclose which checks ran and which lack the
necessary history or whole-day context. Public runs remain fictional and
temporary. Existing report protections, resource caps, screenshot preservation,
and historical evidence remain in force.

M12 is a later planning direction for a local web interface with saved closing
records, review status, traceable corrections, and tested backup/restore. It
requires its own storage and access design review and implementation approval.
It does not authorize public persistence or the use of real business records.
The exact blocks, completion checks, and gates are in [M11_PLAN.md](M11_PLAN.md).

### Portfolio roadmap

Work in 30 to 60 minute blocks and review each block before starting the next.
The examples use fictional data and neutral review language. The CLI core
continues to use only the Python standard library at runtime.

1. **Verify and present the existing project.**
   - **Block 1, complete:** confirm the published repair and passing GitHub
     matrix, update the status docs, and select the README examples below.
   - **Block 2, complete:** verified live Close a drawer, Review a drawer,
     recount, and closing-sheet download in Chromium. The served frontend
     assets matched `3dcc4bb`.
     [Hosted evidence](M11_CHECKLIST.md#hosted-closing-workflow)
   - **Block 3, complete:** added the $100 deposit discrepancy and the SQLite
     index coverage example near the top of the README with links to
     the sample evidence, SQL workflow, and lookup test.
     [Project highlights](../README.md#project-highlights)
2. **Demonstrate analytical SQL.**
   - **Block 1, complete:** `analyze-deposits` stages shift outcomes,
     daily amounts, and saved deposit leads in memory. The packaged SQL
     groups drawer statuses before joining the day-level data. Python is
     the source for money and bank matching. Tests execute the same SQL
     through the runner and cover the September 21 mismatch, September 25
     unknown, delayed deposits, and exact totals above SQLite's integer range.
     The review follow-up checks ambiguous and unexpected entries, bank-only
     dates, and unreconciled input. If saved evidence has multiple qualifying
     leads for one date, the command names the date and asks for a fresh
     reconciliation.
   - **Block 2, complete:** added `analyze-shortages` with a deterministic
     `ROWS` window per cashier. It reproduces the saved R04 leads under
     the default and custom policies. Python compares exact cents before SQL
     counts shortages, so large variances need no SQLite numeric conversion.
     The review verified the empty result and unreconciled input through the CLI.
3. **Test a weekday pattern on a separate fictional dataset.**
   - **Block 1, complete:** audit the golden fixture and specify the
     [weekday experiment](#weekday-experiment). The demo remains the reference
     for the exact 18 review leads.
   - **Block 2, complete:** generate paired CSVs and a validation manifest
     with `weekday-data`. The seven canonical CSVs in each variant import
     and reconcile under the default policy. Tests verify the planned
     differences and confirm the golden demo still matches the generator.
   - **Block 3, complete:** `analyze-weekdays` runs the packaged SQL over
     each reconciled variant. The case study reports coverage, shortage
     rate, and amount short per $1,000 in eligible cash sales. The review
     follow-up names the coverage denominator `imported_shifts` and verifies
     that both rows count when two closings share a register and date.
     [Case study](CASE_STUDY.md)
4. **Show the weekday findings.**
   - **Block 1, complete:** generated a single chart from two fresh
     seed-42 CLI runs, with short, known without shortage, and unknown
     counts displayed separately. The README links the finding to the
     chart and the query. [Figure and results](CASE_STUDY.md#findings)

#### Weekday experiment

**Question.** Can a reviewer find a recurring drawer discrepancy by register
and weekday while seeing gaps in count coverage? The 60-shift demo has 7 to
10 shifts with known variances per weekday and only six short shifts in
total. R1 cash sales go from $1,001.14 to $6,805.21 over that month because
the generator adds roughly $200 per day to keep deposit amounts distinct.
Those inputs support the golden tests and the worked September examples.
[Demo scenarios](DEMO_SCENARIOS.md) [Generator](../src/drawercheck/demo.py)

**Inputs.** Use one fictional store, two registers, and 12 complete weeks
starting Monday, October 5, 2026. Each variant has 168 scheduled closings
and a separate SQLite database. Generate canonical CSVs with a local seeded
random generator. Keep cash sales within a bounded range with a repeatable
weekday effect and seeded variation. Keep ordinary count differences within
75 cents. Use the same underlying physical counts, cash movements, and bank
entries in both variants. In the control, record a $25 cash paid-out for R1
on Tuesdays in weeks 1, 3, 5, 7, 9, and 11. In the comparison, omit that
paid-out from the POS totals for those sessions and omit the R2 counts on
Saturdays in weeks 3, 7, and 11. Store those nine planned changes in a
separate scenario manifest for validation.

**Analysis.** Group by register and business weekday. Report imported
shifts, closings with known variance, shortages beyond the saved
tolerance, and known cash sales for the shifts used in the monetary
comparison. Use known-variance closings as the shortage-rate denominator
and imported shifts as the denominator for known-variance coverage.
Each variant imports one shift per scheduled closing. In other datasets,
each imported row counts and detecting absent rows requires a schedule.
For the amount short per $1,000 in cash sales, use shifts with a known
variance and positive cash sales. Sum the absolute shortages beyond
tolerance and divide by the total cash sales over those eligible shifts,
then scale to $1,000. A group without an eligible denominator has an
unknown rate.

**Acceptance checks.** The same seed reproduces both variants. Both import
and reconcile using separate databases. R1 Tuesdays show 0 of 12 short
closings in the control and 6 of 12 in the comparison. R2 Saturdays show
9 of 12 known variances in the comparison, with three unknowns. The manifest
checks the generated evidence and stays outside the analysis query.
Present the results as recovery of a designed pattern in fictional data.
Consider a CSV adapter or a larger workload if a later analysis calls for
one.

### Analytics and usability

1. **Complete locally.** Serve a read-only report at `/analytics`. Package
   the fictional results offline and compare them with fresh queries in
   tests. This keeps database work out of the request and avoids storing
   visitor data. Show SQL and reproduction steps on demand.
2. **Complete locally.** Keep navigation on Start so opening the separate
   report is a deliberate choice before entering data. Both buttons span
   narrow screens. The facts stack at large text sizes. The weekday table
   is narrower, with a clearer description of eligible shifts. Fixed a
   narrow count sheet overflow found in Chromium at 200% text.
3. **Complete locally.** Python counts the five drawer statuses separately
   from review leads. Native disclosures keep the difference, drawer status
   and overall priority visible. Buttons move focus between sections without
   replacing the filter URL. Start uses equal fact columns and more space
   between steps. Analytics pairs the weekday table with its interpretation.
4. **Complete.** The [Chrome and WebKit run](https://github.com/GutsJr75/DrawerCheck/actions/runs/51245209922)
   passed after fixing the narrow Results status table. The live Chrome
   check exercised Start through Results, Analytics and a fictional upload.
   [Verification notes](LEARNING_LOG.md#2026-12-22-analytics-ui-block-4)

## Working agreement

- M0 creates only this file. No application code, dependency installation, or generated data. Review the plan and stop for **go**.
- Starting with M1, complete one milestone, run the tests and both Ruff checks, add the learning-log entry, and commit that milestone. Summarize in at most five lines and stop for **next**.
- Each learning-log entry has three bullets: what was built, what was learned, and one interview question. Record M0's learning entry during M1 so M0 still creates only this file.
- Explain decisions briefly in plain English. Use small functions, descriptive names, type hints, and a one-line docstring on each public function. Use frozen dataclasses where practical. Do not use em dashes or middle dots.
- Choose the simplest reasonable option and update Decisions below. Ask only when blocked. Do not silently add features or weaken required checks.
- Treat 10 to 20 hours as the user's planning estimate, not a promise. The work blocks below target 30 to 60 minutes each. Split any growing block before continuing; defer optional polish instead of dropping required correctness checks.

## Milestones, files, and completion checks

Paths below are relative to the repository root. Each milestone includes relevant tests and a learning-log update, except M0.

| Milestone | Work blocks, each intended to fit within one hour | Main files | Completion check |
| --- | --- | --- | --- |
| M0: Plan | Read references; identify gaps; write and review this plan. | `docs/PLAN.md` only | Plan covers milestones, files, risks, decisions, and reference access. Stop for **go**. |
| M1: Skeleton | Package and help command; money and errors; connection helper and tests. | `pyproject.toml`, `.gitignore`, `LICENSE`, `README.md`, `AGENTS.md`, `CLAUDE.md`, `src/drawercheck/{__init__,cli,money,errors,db}.py`, `tests/{test_money,test_db,test_cli}.py`, `docs/LEARNING_LOG.md` | Editable installation works; `drawercheck --help` works; money parsing rejects invalid forms; connection closes on success and failure; pytest and Ruff pass. |
| M2: Database and imports | STRICT schema and `init-db`; deterministic demo generator; row validation and inserts; rollback, duplicate, and CSV edge tests. | `db.py`, `demo.py`, `importer.py`, `cli.py`, `errors.py`, `data/demo/*.csv`, `tests/{test_demo,test_importer}.py`, `docs/DEMO_SCENARIOS.md` | `demo-data` and `import` work; all seven files import together; any failure rolls back; identical files are skipped; malformed-CSV tests pass. Scenario expectations are documented but later rules are clearly marked pending. |
| M3: Core reconciliation | Config, models, and formulas; R01/R02/R05; R09 and missing-data handling; saved flags and `explain`. | `config.toml`, `src/drawercheck/{config,models,reconcile,rules}.py`, updates to `db.py`, `cli.py`, `errors.py`, `tests/{test_config,test_reconcile,test_rules}.py`, `docs/HOW_IT_WORKS.md` | Worked example gives 51,875 expected cents, -2,000 variance cents, and 119,875 deposit cents. S1, S2, S4, S7, and S8 pass. Repeated reconciliation gives the same flags. |
| M4: Reports and usable demo | Shared report data and text output; polished escaped HTML with clear summaries and tables; safe CSV, CLI errors, and README demo. | `src/drawercheck/reports/{__init__,text,html,csv_out}.py`, `csv_safety.py`, updates to `cli.py`, `errors.py`, `tests/{test_reports,test_csv_safety}.py`, `examples/sample_report.html`, `README.md` | All three formats work; CSV protects every cell; HTML is offline and readable; README has three demo steps and a clearly marked screenshot placeholder. Sample report honestly says pattern and deposit rules arrive in M5. |
| M5: Patterns and deposits | R04 and its history tests; R08 and matching edge cases; full demo expectations and refreshed sample. | Updates to `rules.py`, `reconcile.py`, reports, `tests/{test_deposits,test_golden}.py`, `docs/{DEMO_SCENARIOS,HOW_IT_WORKS}.md`, `examples/sample_report.html` | Every required rule has triggered and not-triggered tests. Full S1 to S8 expected flag set matches exactly; S9 preserves all row counts. Deposit matching limits are demonstrated. |
| M6: Core polish and delivery | README and concept docs; tested troubleshooting; CI and fresh-install verification; interview material and core checklist. | `README.md`, `docs/{HOW_IT_WORKS,TROUBLESHOOTING,INTERVIEW_NOTES,LEARNING_LOG}.md`, `.github/workflows/ci.yml`, `tests/test_troubleshooting.py` | Original core checklist is verified. Career material describes only existing features; the public web app is still planned. |
| M7: Web request handling | Optional Flask installation and shared pipeline; bounded uploads and isolated temporary runs; web error handling and in-process tests. | `src/drawercheck/web.py`, `pyproject.toml`, `errors.py`, `tests/test_web.py`, CI updates, `docs/WEB_PLAN.md` | The same demo or CSV data gives the same results through CLI and web. Failed and concurrent requests cannot leave shared data. Upload limits, cleanup, escaping, and report contents are tested. Stop before M8. |
| M8: Frontend and public demo | Responsive upload/demo screen; results, shift details, and report downloads; browser verification; deployment configuration and public smoke check. Split screen work, browser checks, and deployment into separate blocks. | `src/drawercheck/templates/`, `src/drawercheck/static/`, package-data configuration, `render.yaml`, `README.md`, `docs/{WEB_PLAN,INTERVIEW_NOTES,LEARNING_LOG}.md`, actual demo screenshots | Visitors can run the built-in demo or upload the seven synthetic CSVs, inspect results, and download all report formats. A real public URL and working flow must be observed before claiming deployment complete. Refresh career material after verification. |
| M9: Optional rules | Authorized 2026-10-26, split into R03, R06, and R07 blocks. Start with R03 and stop for review after each block. | Relevant rule, demo, test, and documentation files | Each rule has boundary and pipeline tests, neutral wording, updated demo expectations, and core/web parity. |
| M10: Frontend redesign | All views implemented; local checks and hosted verification complete on 2026-10-28 for runtime 62650f9. Manual gaps remain explicit. M9 R06/R07 remain separately authorized future work. Stop for next. | [REDESIGN_PLAN.md](REDESIGN_PLAN.md), [M10_CHECKLIST.md](M10_CHECKLIST.md), web presentation, tests, and design documents | Accurate counts, filter-aware navigation, preserved results/caps, responsive/accessibility evidence, dated screenshots, and separate hosted/manual status. Evidence in docs/M10_BLOCK1.md through docs/M10_BLOCK7_HOSTED.md; no automatic continuation. |
| M11: Fictional closing workflow | All nine blocks complete locally. The repaired GitHub matrix and hosted Chromium check passed. Participant, screen-reader, and actual zoom checks remain open. Approve and finish one block at a time. Takes priority over R06/R07. | [M11_PLAN.md](M11_PLAN.md), README, web/core adapters, templates/static files, relevant tests and evidence | A participant can count, compare, review, and export a fictional drawer without seven CSVs; unavailable checks and temporary state are explicit. Participant testing remains unverified until observed. |
| M12: Local saved closing records | Future direction only. Begin with a separately approved storage/access contract; then split local serving, saving, history, review, corrections, recovery, and verification. | Future M12 plan, local web/storage code, relevant tests and documentation | Reopening preserves records, reviews do not change cash outcomes, corrections retain originals, and a verified restore recovers the full history. No public persistence or real-data readiness claim. |

## Intended structure

Keep the data flow visible: CSV files enter `importer.py`, records are stored through `db.py`, `reconcile.py` prepares the calculations, `rules.py` returns flags, and report modules display the results. `cli.py` connects these steps without containing the business math.

| File or folder | Responsibility |
| --- | --- |
| `money.py` | Strict dollar-string parsing and the single cents-to-currency formatter. |
| `errors.py` | Application exception classes and all user-facing error templates. Also hold the documented informational notices for skipped files and missing config. |
| `db.py` | Connection setup, schema, fixed SQL statements, and database reads/writes. No ORM or migration framework. |
| `importer.py` | Exact headers, row validation, duplicate detection, SHA-256 checks, and one import transaction. |
| `models.py` | `Shift`, `ShiftResult`, and `Flag` dataclasses. Evidence is a small dictionary serialized as JSON. |
| `config.py` and `config.toml` | Defaults, TOML loading, and validation of configurable thresholds. |
| `reconcile.py` | Expected cash, counted cash, variance, daily deposit totals, rule inputs, and atomic replacement of flags. |
| `rules.py` | Small pure rule functions, which return flags without reading files or changing the database. Register rules in `RULES`; call the daily deposit rule once for its daily context. |
| `demo.py` | Reproducible fictional CSVs and deliberately chosen scenarios. |
| `reports/` and `csv_safety.py` | Text, self-contained HTML, and protected CSV exports. Reuse the same calculation helpers. |
| `tests/` | Unit tests, temporary-database tests, CLI smoke tests, and the full-demo expected-output test. |
| `docs/` and `examples/` | The math, learning log, scenarios, troubleshooting, interview notes, and an actual generated HTML report. |
| `web.py`, `templates/`, and `static/` | The optional Flask layer and browser screens, added in M7/M8. Call the shared Python core; never duplicate the reconciliation math in JavaScript. |

## Decisions

These choices resolve gaps in the brief without adding a larger product. Revisit a choice only when implementation evidence requires it.

1. **Development environment.** An existing Python 3.13.5 installation reports SQLite 3.47.1, satisfying both requirements. Its executable is `/Users/mdamdadhossain/.local/share/uv/python/cpython-3.13.5-macos-aarch64-none/bin/python3.13`. Use it to create `.venv` in M1. Do not rely on the system Python, which reports 3.9.6. Document generic setup commands for other machines rather than this personal path in README.

2. **Money input is deliberately strict.** Accept ASCII dollar strings with exactly two decimal digits, with an optional minus sign in the general parser. Reject exponent notation, commas, currency symbols, spaces, NaN, infinity, and different decimal lengths. Construct `Decimal` from the validated string, then convert to cents. Enforce each input column's nonnegative or positive requirement separately. Reject values outside SQLite's signed 64-bit integer range before insertion. Format negative values as `-$20.00`, using integer arithmetic.

3. **Percentage thresholds never use binary floats.** Load TOML using `parse_float=Decimal`. Convert the configured percentage to an exact integer numerator and denominator. Calculate percentage cents with integer division, rounding down to a whole cent. The review threshold is `max(warn_cents, min(review_cents, percentage_cents))`. At zero cash sales the floor remains `warn_cents`. Validate nonnegative tolerances, `within_tolerance_cents < warn_cents <= review_cents`, a positive finite percentage, and sensible history settings. Test boundary cents explicitly. [TOML documentation](https://docs.python.org/3/library/tomllib.html)

4. **Preserve all supplied defaults.** Use 100 cents tolerance, 500 warn, 2,000 review, 1.0 percent, three short shifts within ten, 2,000 cents for verifier/note requirements, 20,000 retained cents per register, and three calendar days of deposit lag. Keep the 40,000-cent drop setting documented as inactive until R06 is requested. A missing config uses defaults with one informational line; a malformed existing config is an error. These are example policies, not standards.

5. **Connections and transactions have different jobs.** `db.connect(path)` first checks SQLite >= 3.37.0. Open with `autocommit=True`, set `PRAGMA foreign_keys = ON` and `sqlite3.Row`, then set `autocommit=False` before returning. This enables foreign keys before opening a transaction. Close the connection if setup fails. Every caller uses `with closing(db.connect(path)) as con:` and an inner `with con:` for a transaction. Bind values with `?`; never format SQL. Avoid `executescript` inside the import transaction. [Python transaction documentation](https://docs.python.org/3.13/library/sqlite3.html), [SQLite foreign-key setting](https://www.sqlite.org/pragma.html#pragma_foreign_keys)

6. **Use the supplied schema with one small bookkeeping addition.** Keep the nine supplied tables and indexes on shift business date and cashier. Enforce the allowed denominations during import and with a database CHECK constraint. Add a small STRICT `reconciled_dates` table in M3, recording each processed date, the config snapshot, and completion time. This distinguishes a successful run with zero flags from a run that never happened. No general audit system or schema migration tool.

7. **Imports use a fixed, readable contract.** Require the seven named CSV files and their exact column names; column order may vary. Reject duplicate header names and rows with missing or extra fields. Use `utf-8-sig`, `newline=""`, and strict CSV parsing. Ignore fully blank records. Empty files are errors; header-only files import zero rows. Keep physical source line numbers, including both locations in duplicate errors. Validate dates and timestamps in the exact specified forms; allow blank optional fields only.

8. **Import everything or save nothing.** Import cashiers and registers before shifts, then dependent records and deposits, inside one transaction including `import_log`. Hash the raw bytes that are actually parsed. Skip already-recorded hashes without changing rows. Detect duplicate business keys in a file, including cashier/register IDs, shift codes, POS shift codes, and count shift/denomination pairs. For drops and deposits, reject exact repeated records. Changed files do not silently update existing records: explain conflicts and use a fresh demo database for regenerated datasets. No upsert or data-repair command in MVP. `import` can initialize an absent database so the required demo command chain works without a separate `init-db` step.

9. **Incomplete data is not zero cash.** No count rows means counted cash and variance are unknown, with R09 review. Count rows whose quantities are all zero mean a real zero count. Missing POS totals likewise produce an explicit R09 review and unknown expected cash. Do not run variance-dependent rules on an unknown variance, include it in a cashier shortage total, or claim a complete deposit total for that day. Reports show an incomplete status/count. Invalid timestamp ordering is accepted as well-formed input so R09 can flag S8; it does not erase otherwise available monetary calculations.

10. **Keep exact variance and tolerance status separate.** Preserve the signed difference in cents even when it is within tolerance. Reports classify such a drawer as balanced within tolerance and still show its actual difference in details. R01 alone has the tolerance exemption. R02 independently checks its six listed bill amounts, including $1. Ordinary demo noise will stay strictly below $1 so it does not create unplanned R02 flags.

11. **Keep reconciliation repeatable and reports current.** Replace flags and completion markers for the requested inclusive date range in one transaction. A successful import of any new rows clears previously calculated flags and markers in the same transaction; skipped files do not. Store the effective config so reports and `explain` use the same settings. If a later reconciliation changes settings, clear prior results before saving the new range rather than mixing policies. A zero-flag completed date can be reported. If a requested date containing shifts has not been reconciled, print the required text: `No flags found. Run \`drawercheck reconcile\` first.`

12. **Date ranges must not change the underlying evidence.** An omitted endpoint uses the relevant earliest or latest stored date, never today's date. Reject reversed ranges. Load earlier cashier shifts for R04 even when they fall before `--from`. Evaluate register overlaps against surrounding shifts too. Order history by business date, opening time, and shift code, including the current shift and excluding later shifts. Retain incomplete shifts in the history window but do not count them as short. Report the actual window size when fewer than ten shifts exist. R04 can flag a later balanced shift if its rolling window still qualifies; document all such expected occurrences.

13. **One closing shift per register/day remains the supported model.** Do not silently sum multiple closing counts as if they were independent drawers. If this assumption is violated, add R09 review and mark that day's deposit calculation incomplete. Detect actual register overlaps separately; adjacent shifts where one ends exactly when the next starts do not overlap. Open shifts are listed as open and excluded from closing arithmetic; a day with an open or uncounted drawer is incomplete for deposits.

14. **Fill the one missing deposit branch conservatively.** As amended by decision 49, reserve exact matches for all positive expected daily deposits first, processing dates in order. Search inclusive windows through `D + max_lag_days`, breaking exact-match ties by deposit date then ID. Then process unresolved dates in order using only remaining bank entries. With exactly one candidate, consume it and flag the difference, using its absolute size for severity. With no candidate, flag missing. If multiple candidates remain, issue a review flag saying no unique match was found and leave them unmatched. Remaining unmatched deposits receive info flags. Do not combine deposits.

15. **Deposit matching uses the full imported history.** Recompute greedy matching in memory across all available business dates and deposits, then save flags whose business date falls in the selected range. Attribute unexpected deposits to their deposit date. This prevents a filtered run from borrowing a deposit already consumed by an earlier day. No persistent matches table is needed. An incomplete day's expected deposit is unknown, so it cannot be matched; any remaining bank entry must remain visibly unmatched. Missing-deposit flags describe the imported dataset, with no claim that the real-world waiting period has elapsed.

16. **Choose demo inputs to exercise the actual algorithm.** Fix the start at 2026-09-01 and use `random.Random(seed)` with integer draws. Apply explicit scenario overrides after normal data generation. Assign S3 and S4 to R1 where the brief omits the register, and control cashier_03's schedule so S3 remains inside the ten-shift window. Choose enough sales for S4's $5 difference to be warn rather than review. For S5, omit the September 16 deposit and put the separate September 17 to 19 deposits on September 20, keeping the missing day's search window empty. For S6, keep only its mismatched deposit inside September 21 to 24 by moving September 22 to 24 deposits to September 25. Each later deposit remains within its own allowed lag. Omit the September 25 day's own deposit because S7 makes its expected total unknown. Keep ordinary deposit amounts distinct. These are deliberately constructed examples, documented as such. Shorter `--days` runs include only scenarios whose shift dates exist; positive day counts are required.

17. **Explain the matching limitation with concrete numbers.** Suppose September 1 and 2 each expect $500. The only imported $500 deposit, dated September 2, actually belongs to September 2. Greedy matching assigns it to September 1 and reports September 2 missing. Amount/date alone cannot identify ownership. Also document combined multi-day deposits, overlapping windows, weekends/holidays, and incomplete records as limitations. Do not silently replace the specified simple algorithm with a complex matcher.

18. **Make CLI behavior consistent.** Keep all requested subcommands. Add `--db PATH` to `report` and `explain` so every database command can use the same temporary or user-selected database. Default to `./drawercheck.db`. Report defaults to text on stdout; `--out` writes the selected format to a file. `--date` cannot combine with range arguments. `main(argv)` returns 0 or 1, with help returning 0. Override argparse's default error handling to use exit 1 and an error template from `errors.py`. Translate expected input, configuration, SQLite, unknown-shift, and output-path failures without Python tracebacks. [argparse documentation](https://docs.python.org/3/library/argparse.html)

19. **Reports stay safe and easy to explain.** HTML contains inline CSS, semantic tables, a viewport tag, light/dark styles, a generated-on line, the demo banner, and written severity labels. Escape every displayed dynamic value with `html.escape`; no JavaScript or remote assets. Apply `sanitize_cell` to every CSV header and data cell after converting it to text, preserving and protecting all six specified dangerous first characters. Test rendering with hostile-looking strings. Pass a fixed generation timestamp in tests so only the actual report uses the current clock.

20. **Use evidence-based wording and documentation.** R04 will say that repeated shortages need review and recounting, without presenting the example's unsupported claim about the most common cause as a measured fact. Required troubleshooting entries will quote actual `errors.py` messages and have tests that trigger them. Choose ten genuine errors, including money format, denomination, unknown shift, old SQLite, locked database, read-only database, unwritable report path, report before reconciliation, bad CSV headers, and invalid config. Describe skipped imports and missing config as informational notices, not failures. Keep source/product names only in attributed reading and tooling references; all business examples and identities remain fictional.

21. **Keep instruction files and delivery lightweight.** `AGENTS.md` stays under 150 lines and includes the project summary, commands, conventions, stop points, and documentation links. `CLAUDE.md` contains only `@AGENTS.md`. Ignore `.venv/`, caches, build output, `*.db` and SQLite sidecar files, and `data/private/`. Use an MIT license attributed to DrawerCheck contributors rather than inventing a personal legal name. Commit milestones locally; publishing or claiming remote CI success is a separate observable step.

22. **Recheck CI versions during M6.** The supplied GitHub tutorial currently shows `actions/checkout@v6` and `actions/setup-python@v5`, while the official latest-release pages currently show v7.0.1 and v7.1.0 respectively. Follow the tutorial's structure, use supported current action releases after checking again, and document that update rather than claiming its examples are current. Test Python 3.12, 3.13, and 3.14. Add the badge once the actual repository/workflow URL is confirmed. [GitHub tutorial](https://docs.github.com/en/actions/tutorials/build-and-test-code/python), [checkout release](https://github.com/actions/checkout/releases/tag/v7.0.1), [setup-python release](https://github.com/actions/setup-python/releases/tag/v7.1.0)

23. **Keep new-chat handoffs in the repository.** Preserve the user's original brief unchanged in `docs/PROJECT_BRIEF.md`, since this plan does not repeat every schema, CSV header, or scenario detail. Startup instructions read the plan, learning log, original brief, Git history, and current files before stating progress. A question about the next step does not authorize starting it.

24. **Make cent conversion independent of Decimal precision.** After validating the two-decimal spelling, use `Decimal.as_integer_ratio()` and integer arithmetic to obtain exact cents. This also preserves the SQLite storage limits if another caller changes the decimal context's precision. [Decimal documentation](https://docs.python.org/3.13/library/decimal.html#decimal.Decimal.as_integer_ratio)

25. **Catch cleanup warnings in pytest too.** Keep the required `-W error::ResourceWarning` setting and additionally treat `pytest.PytestUnraisableExceptionWarning` as an error. Python can emit a leaked connection warning during object cleanup, where it cannot raise to a normal caller; pytest reports that situation using this second warning category. Explicit connection-closure tests remain required. [pytest cleanup warning documentation](https://docs.pytest.org/en/stable/how-to/failures.html#warning-about-unraisable-exceptions-and-unhandled-thread-exceptions)

26. **Add the public app after the core, using one set of calculations.** The user approved an interactive public frontend on 2026-10-22. Use an optional Flask web layer, HTML/CSS, and minimal JavaScript; use Gunicorn for the Linux hosting process. Keep all calculations, rule decisions, money formatting, import validation, and report generation in shared Python functions. Write the M2 onward core functions so callers supply paths and receive results/errors, rather than depending on CLI output. No new web packages are installed as part of this planning update. [Flask deployment documentation](https://flask.palletsprojects.com/en/stable/deploying/)

27. **Public runs are temporary and independent.** Give each request its own temporary upload directory and SQLite database; close and remove them after preparing its response, including on failure. Return the report content needed for viewing/downloads without a shared on-disk results store. Set explicit upload and workload limits. Do not use the developer's default database, trust uploaded filesystem paths, log CSV contents, or expose another visitor's results. See `docs/WEB_PLAN.md` for the initial limits and verification scope.

28. **Treat hosting as a verified delivery step.** Render's free web service is the initial deployment candidate, using Flask and Gunicorn. Recheck service limits, availability, and any costs during M8. Its documented sleep behavior and temporary filesystem fit a small stateless demo, with an availability tradeoff that must be explained in README. Do not rely on local SQLite files for saved public data. A static GitHub Pages site cannot execute our Python upload/reconciliation pipeline; it is suitable only for a viewable sample. [Render Flask guide](https://render.com/docs/deploy-flask), [Render free-service limits](https://render.com/docs/free), [GitHub Pages scope](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

29. **Share a small CSV contract, not a generic import framework.** Keep the seven header tuples and denomination list in `csv_contract.py`, used by the generator and importer. Use seven explicit import handlers with fixed parameterized SQL. The internal row dataclass carries the file/physical-line context and small value-check methods; immutable `ImportResult` records let the CLI and future web layer display outcomes without printing from the importer.

30. **Hash the bytes actually parsed and keep first-import rollback complete.** Read each required file once, hash those bytes, decode with `utf-8-sig`, and check CSV headers/record widths before opening a database connection. Do record validation, table creation, inserts, and import-log writes in one transaction. A late failure also rolls back newly created tables, though SQLite may leave an empty database file. Header-only files log zero rows. Capture the physical starting line before each CSV record so quoted newlines and blank lines do not mislabel later errors. [Python CSV documentation](https://docs.python.org/3.13/library/csv.html)

31. **Preserve incomplete records for the appropriate review stage.** Import validates exact date/time spelling and real calendar values, but intentionally does not enforce closing-time order, require POS/count rows for every shift, or reject overlapping shifts. M3's R09 owns those checks. New imported rows clear flags and any `reconciled_dates` table already present; M2 itself creates only the original nine tables. Exact repeats of drops/deposits, including blank optional references, are rejected as duplicates; resolving genuinely distinct identical events needs a richer input contract and is outside the MVP.

32. **Keep the demo inputs deliberate and the verification claims staged.** Store the generated default seven CSVs in `data/demo/`. Tests verify deterministic bytes, no changes to global random state, exact S1/S2/S3/S4 differences, S5/S6 deposit windows and amounts, and S7/S8 input conditions. `DEMO_SCENARIOS.md` records the complete expected flag table but labels rule execution as pending M3/M5. M2 does not claim to have reconciled anything. Translate SQLite database failures, including a non-database file, without tracebacks at the CLI.

33. **Keep generated demo bytes stable across checkouts.** Write the generated CSVs with LF line endings and pin `data/demo/*.csv` to LF in `.gitattributes`. This avoids Git whitespace warnings and makes the committed-input comparison reliable across operating systems. The importer still accepts CRLF, BOMs, and the other supported spreadsheet variations; hashes always describe the actual input bytes.

34. **Keep M3 policies exact and saved results explainable.** Validate settings for both file and Python callers. Partial TOML files override defaults; unknown keys/sections and invalid types are errors. Store the percentage as a canonical decimal string in a sorted JSON snapshot, without binary floats. `explain` returns shared calculation data using that saved snapshot and the saved flags; only the CLI prints it. New databases now create ten STRICT tables. Existing nine-table M2 databases gain `reconciled_dates` within the successful reconciliation transaction. Mark only selected dates containing shifts; empty selections report an error without changing saved results.

35. **Keep closing arithmetic separate from register timing.** Open shifts have unknown closing amounts and do not require closing count/POS records yet, but their open intervals participate in overlap checks. Invalid closed intervals receive their own R09 flag and are excluded from overlap comparisons; otherwise available cash amounts remain usable. Adjacent intervals are not overlaps. Multiple closing shifts on one register/day receive R09 flags and make the daily deposit unknown. Calculate denomination products and aggregate sums in Python integers to avoid SQLite aggregate overflow. M3 calculates complete daily expected deposit amounts but performs no bank matching or repeated-shortage checks.

36. **Bound policies before expensive numeric operations.** The approved M3 repair limits the review percentage to greater than 0 through 100, with at most six effective decimal places, and deposit lag to whole days from 0 through 31. Remove redundant trailing zeros without Decimal context rounding before formatting or creating fractions. Convert TOML numeric conversion failures to the shared config error. These are project limits, not standards; defaults remain unchanged. M5 must separately protect date-window arithmetic near the calendar's maximum date.

37. **Treat the register input as the demo's expected daily roster.** Every register in `registers.csv` is expected on each business date present in the shift inputs. A missing shift produces one date-level R09 review flag per missing register and an unknown daily deposit. Preserve those flags in the same transaction as shift flags and include them in command totals and explanations. Never invent a shift or attach an absent register to another cashier. No operating schedule or entirely missing business date is inferred. Real inactive-register schedules remain outside the demo scope.

38. **Preserve multiline free text while protecting terminal output.** Reject unsafe Unicode control/formatting characters and line separators in imported text, allowing LF, CR, and tab in free-text fields. Reject surrounding whitespace, tabs, and line breaks in ID/code columns, including references and optional verifier IDs, without silently trimming them. Use `text_safety.terminal_text` on CLI output and errors, including old database values and user-supplied paths. Render line breaks, tabs, and unsafe controls as visible escapes. M4 text reports must use the same helper; keep HTML escaping and CSV cell protection as separately required defenses.

39. **Distinguish empty selections from invalid order and missing setup.** Explicit reversed endpoints remain an error. A one-sided or explicit range matching no shifts reports `No shifts match the requested date range.` and makes no result changes, including under new settings. Existing databases without the original input tables receive an import instruction before data reads; retain support for M2 databases without completion markers.

40. **Do not mix the repaired review policy with old saved flags.** The M3 repair introduced policy version 2, initial M5 used version 3 (decision 47), and the two-pass M5 repair uses version 4 (decision 49). `explain` asks for reconciliation again when a snapshot predates the current policy. A successful reconciliation automatically clears earlier-policy flags and markers before saving its range, even when the numeric settings match. After updating, run reconciliation without date filters to refresh all imported dates. This is one small snapshot field, not a migration framework.

41. **Name numeric config failures separately from file-format errors.** An integer too large for the parser or an exponent outside Decimal's supported range receives an out-of-range-number message, with guidance to check the integer size or exponent. Invalid UTF-8 and malformed TOML keep the existing file-format message. Test both classifications through config loading and the CLI; do not echo thousands of digits into an error.

42. **Build reports from one read-only saved-result snapshot.** Load selected imported records, completion markers, saved flags, saved settings, cashier names, and the expected register roster in one owned connection/transaction. Every selected date containing shifts must be completed; zero-flag completed dates work. Refuse old policy versions and mixed settings. Reuse `calculate_shifts` and `calculate_deposits` without running reconciliation or changing results. Inject report generation time in tests. `--date` excludes range options; missing endpoints use imported dates, and empty ranges retain the existing specific error.

43. **Keep exact cashier amounts separate from status counts.** Daily balanced/over/short/incomplete/open counts use the saved tolerance and preserve all known signed differences. Cashier over, short, and exact net totals include known differences within tolerance; show known/incomplete/open record counts and exclude unknown/open shifts from money sums. Display unknown totals when a cashier has no known variance. Expected deposits remain unknown on incomplete days, and date-level missing-register flags appear in every report without invented shift codes. M4 explicitly labels R04 and R08 as M5 work.

44. **Use format-specific output protection.** All dynamic HTML values pass through `html.escape`; inline CSS supplies semantic tables, explicit severity labels, light/dark preference, print rules, and focusable horizontal table regions. No scripts or remote assets. `sanitize_cell` protects every CSV header and value with the six required prefixes, using the CSV module to preserve quoting/newlines. Text tables and flag lines reuse `terminal_text`; do not apply whole-message terminal escaping to structured HTML/CSV output. The report's restrained static-document style is recorded in `DESIGN.md`, with no M7/M8 application implementation.

45. **Write complete reports without risking SQLite storage.** `--out` writes UTF-8 through a closed temporary file in the target directory and then replaces the target atomically. Clean partial output on failure and preserve the previous report. Refuse database paths, symlink/hardlink aliases, and SQLite journal/WAL/SHM paths. Parent directories must exist; translate failures with the shared report-output error. Default stdout output remains the selected format with no success-message contamination. The M4 sample was generated from all 60 fake shifts; browser preview was blocked by the tool's local-file URL policy, so visual/narrow-screen/print rendering is not claimed as verified. Keep the README screenshot placeholder explicit.

46. **Close the M4 review findings before M5.** Keep the base CSS selector valid and give the demo banner a dark fallback background; check the generated stylesheet and regenerate the sample. New output files use exclusive temporary-file creation with mode `0666`, letting the OS apply the caller's umask without changing it. Existing reports retain their permission bits, applied to the closed temporary file before atomic replacement; failures preserve the old report. Retaining ownership and extended access rules is outside this guarantee. Keep the required unreconciled guidance and append the first unchecked selected date. Cache each report's shift-code lookup and share the unavailable-amount label between text and HTML, still delegating currency formatting to `money.py`.

47. **Enable the required M5 rules.** Initial M5 used policy version 3; decision 49 supersedes its matching order under version 4. Register R04 with the shift rules, keeping a bounded earlier-history window per cashier and including the current shift once. R08 processes all imported daily amounts and bank entries before filtering saved results, consumes exact or unique mismatch candidates once, and leaves ambiguous candidates unmatched. Clip calendar windows at `date.max`. Require a fresh reconciliation for older saved policies. No persistent match table, optional rules, web code, or new dependencies are needed.

48. **Keep bank-only dates visible without inventing business activity.** Default ranges and completion markers cover observed shift and bank-entry dates, including entries after the last shift and datasets containing only bank entries. Reports support zero-shift dates with no missing-register flags or inferred cashier records. The expected amount stays unavailable internally; display `Not calculated (no shifts)` for bank-only dates and retain `unknown` for incomplete closing days. Empty selections retain the existing central error. Bank-only dates do not count as incomplete closing days in the HTML metric. Read-only exports use saved flags; they never rerun matching.

49. **Reserve all exact matches before reviewing leftovers (approved 2026-10-22).** The user approved option (b) after a reproduced one-cent deposit change produced an ambiguous flag plus an unexpected-entry flag. This deliberately amends the original brief's section 7 per-date greedy sequence and decision 14; keep the original brief unchanged as history. Pass one reserves exact matches across all dates, in date order with bank-date/ID tie breaks. Pass two applies the unique-mismatch, missing, and ambiguous branches to unresolved days, also in date order. Keep full-history context before filtering in both passes. This produces one warning for September 2's $2,489.98 expected amount versus $2,489.99 recorded, while preserving all 16 default demo flags. Bump saved-policy version to 4, describe differences as less/more than expected while retaining signed evidence, and retain the documented equal-amount and calendar limitations. This is an M5 repair; M6 remains awaiting authorization.

50. **Make daily deposit leads easy to find in `explain`.** Display saved R08 leads directly below the expected daily deposit under `Daily deposit review for YYYY-MM-DD`, including severity, message, and evidence. Keep other daily record leads separate and show each deposit lead once. This improves the visibility of existing saved flags without changing reconciliation, policy version 4, or milestone progress.

51. **Finish local M6 work without claiming unobserved CI.** Add ten exact troubleshooting symptoms tied to real CLI paths and central error messages, honest interview/sharing material, a README CI badge and concept links, and `docs/CORE_CHECKLIST.md` with PASS/FAIL evidence. Use fresh local clones of the candidate source snapshot for separate Python 3.12/3.13 installs and a core-only install; no Python 3.14 interpreter is available locally. At the initial local handoff the connected repository was read-only and reported zero runs, so hosted CI stayed FAIL. The later user push and observed successful run close that check under decision 53; M7 is still not started automatically.

52. **Use verified current Actions releases for the M6 matrix.** Follow the linked GitHub Python workflow structure, using `actions/checkout@v7.0.1` and `actions/setup-python@v7.1.0` verified from their release pages on 2026-10-22. The tutorial still shows older majors, so the release checks supersede those sample tags. Test Python 3.12, 3.13, and 3.14 with editable dev installation, both Ruff checks, pytest, and installed CLI help. Grant only `contents: read`, disable persisted checkout credentials, and keep publishing/deployment out of this workflow. Primary references are linked in `docs/CORE_CHECKLIST.md`.

53. **Close M6 from observed hosted evidence.** After the user published `75c221c`, inspect run `39912675717` and its three jobs/logs. The run passed on Python 3.12, 3.13, and 3.14, with 559 tests, both Ruff checks, and installed help successful in each job. Record the exact run URL and tested SHA in the core checklist and mark all eight rows PASS. Keep the SQLite lock/read-only troubleshooting tests as deterministic message-translation checks; no real-lock extension is needed for M6. This evidence update changes documentation only, not runtime code, tests, or the workflow. M7 still requires **next**.

54. **Build a stateless M7 request layer.** The user explicitly authorized M7 on 2026-10-23. Add optional Flask 3.1.3 and Gunicorn 26.2.0-compatible version ranges, keeping unconditional dependencies empty. Use `create_app()` with `POST /api/demo` and `POST /api/check`; the latter accepts exactly seven fixed CSV names under repeated `files` fields. Reject extra fields, URL options, duplicate files, and client paths. Preserve input bytes. Use built-in `Config()` defaults, never a developer's working-directory config. A fresh temporary directory holds each run's inputs and database. Import with the existing validator, reject over 1,000 imported shifts before reconciliation, and return fully buffered JSON containing formatted results, shared explanations, and all three complete reports. Delete the workspace before returning; no run IDs, server-side history, or later download endpoint is needed. The browser must treat JSON strings as text. Screens, filters, browser checks, and deployment stay in M8.

55. **Bound and close upload resources, including aborted parsing.** Flask limits the entire request to 2 MiB, including multipart overhead. Exactly 2 MiB is accepted when valid; larger requests get 413. Limit multipart forms to eight parts and 128 KiB per non-file field as additional parser bounds, while still accepting only the seven files. A small request subclass tracks every file stream as it is opened, then closes it even when a size limit interrupts parsing before `request.files` is assigned. Preserve resource-warning failures in pytest. Test known-length and terminated WSGI streams, temporary-directory cleanup, connection closure, and simultaneous runs. Send no-store JSON responses, disable debug, and expose readable source-file/physical-line/field errors without CLI instructions or internal paths. Log unexpected exception types only. A shared `build_explanation` helper preserves the existing CLI's contribution arithmetic.

56. **Repair M7 workload bounds and beginner-facing errors before M8.** The user authorized the review repair on 2026-10-23 after reporting small uploads with excessive deposit/drop records and internal CSV wording. Add optional per-file record limits to the shared CSV reader, applied before opening SQLite: web runs allow 1,000 shifts, 2,000 bank deposits, and 2,000 safe drops. Count parsed records, not physical lines; exclude blank records and headers. CLI imports have no default record cap. This supersedes decision 54's post-import shift check. Add non-unique `IF NOT EXISTS` indexes on the full duplicate-check keys: bank `(deposit_date, amount_cents, reference)` and drop `(shift_id, amount_cents, dropped_at, bag_number)`. Imports and `init-db` safely add them to existing databases. Group flags by date and shift before attaching/summarizing them; reuse date/daily-flag lookups across web shift details. Preserve calculation policies, ordering, duplicate rules, and all default-demo results. Translate web header/record/encoding locations and CSV parser failures using central messages and an optional parser-reason attribute, preserving CLI messages and structured source metadata. Tests must verify early rejection, boundaries, multiline/BOM/CRLF handling, existing-database upgrades, and bounded SQLite lookup work without wall-clock assertions. Keep observed timings separate from correctness tests. Gunicorn timeout and CSP remain M8 work.

57. **Bound rosters and result amplification before publishing M7 repairs.** The user authorized this follow-up on 2026-10-23. Web runs now allow 5 register records and 100 people, using the same pre-database CSV caps as shifts/deposits/drops. A combined fixture at all five caps produces about 8.2 MB with ordinary identifiers; 10 registers would exceed 10 MB. Roster caps alone are insufficient: 256-character escaped IDs reproduced a 19.6 MB response. Apply a web-only 256-character maximum to each data field before opening SQLite, and an optional core budget of 1,000 expanded other-shift-code references for web reconciliation. Count multiple-closing group sizes before constructing evidence and overlap pairs before appending their two references; reject excess before rule evaluation. Default core/CLI calls retain no new limits. Encode the complete JSON payload incrementally into a buffer capped at 10,000,000 bytes, including all embedded reports, escaping, and newline. Reject oversized results with a short plain error, never truncated leads/reports; also check error-response sizes. The response budget does not equal a process-memory guarantee. Test roster boundaries, pre-database field rejection, same-day/cross-date overlaps, calculation-budget boundaries, a combined maximum-size fixture, escaped identifiers, exact serialized-size boundaries, cleanup, and normal demo parity. No dependency, calculation-policy, frontend, timeout, CSP, or deployment changes are part of this repair.

58. **Apply the schema's natural row maxima before parsing excess POS/count records.** While finishing the roster/response repair, cap web `pos_totals.csv` at 1,000 records and `cash_counts.csv` at 12,000, derived from 1,000 shifts and the twelve allowed denominations. Valid input already has at most one POS row and twelve count rows per shift. These early limits prevent oversized invalid files from being fully accumulated before key/reference validation. All seven web files now have explicit row limits; core defaults still omit them. Fill all seven caps in the combined response fixture, including zero-count rows for the otherwise uncounted example shift, and test excess POS/count rows before db.connect.

59. **Settle the M8 visual system and behaviour rules before building screens (approved 2026-10-23).** The user asked for a design that meets industry standards and looks distinctive rather than generic, and chose to record the rules in documentation before M8 starts. `DESIGN.md` now sets WCAG 2.2 AA as the target and defines colour tokens with calculated contrast ratios, self-hosted IBM Plex fonts, a spacing scale, component rules, a "what to avoid" list, a performance budget, and three signature elements: the drawer tape, the count sheet, and a plain-facts results summary. `WEB_PLAN.md` adds addresses for each view so Back, refresh, and copied links work; upload, loading, and slow-start behaviour; the security headers; and the Python additions the screens need (count line totals, a summary block, and one label lookup per response), so the browser still does no arithmetic. Refinements accepted the same day: Render shows its own loading page while a sleeping server wakes (about one minute), so our slow-start message covers only checks made after our page loads; Cancel stops the browser waiting and ignores late responses without claiming to stop Python; accessibility checks cover both 200% text resizing and 400% desktop zoom; and the M8 additions must keep the existing combined-limits response test under the unchanged 10 MB budget (8.2 MB measured before M8). This changes no code and does not start M8. Revisit any choice, such as the font, if M8 implementation evidence requires it.

60. **Build M8 block 1: screen data and the page shell (authorized 2026-10-23).** The user asked to build M8 in seven reviewed blocks and authorized block 1 after installing the frontend-design and Playwright plugins. Add `labels`, `summary`, and per-count `line_total_amount` to the web JSON, all from Python integers; the labels use the run's tolerance for the "Balanced" wording. Serve `GET /` from a Jinja template and local static files, and send the planned Content-Security-Policy and `Referrer-Policy: no-referrer` on every response. Fonts are the Latin1 WOFF2 subsets from IBM's official GitHub releases `@ibm/plex-sans@1.1.0` and `@ibm/plex-mono@2.5.0`, downloaded once; the Mono zip matched GitHub's published SHA-256, and the Sans release publishes none. The demo notice reverses `text` and `surface` instead of adding a colour token. The footer links to the repository and the example report on GitHub; serving the report from the site would need a looser style policy for its inline CSS. Package data lists the template, CSS, JavaScript, fonts, and licence, and a test fails if a new static file is not covered. The combined-limits response grew to 8,539,525 bytes under the unchanged 10 MB budget. The plugins were installed but not loaded in this session, so a headless Firefox screenshot was the only browser check; the full accessibility and browser checks remain block 5.

61. **Build M8 block 2: Start and Prepare files (authorized 2026-10-23).** The Start view shows the example tape for `2026-09-03-R1` as static HTML; a test compares every line with the server's own calculation, so the page needs no request before a visitor acts. Example inputs are served by `GET /examples/<file>`, which runs the same demo generator in a temporary folder (about 3 ms), instead of shipping copies that could drift. Browser-side messages join the server's in `errors.py` and reach the script through the template, keeping wording out of JavaScript. Buttons switch views directly and a busy button ignores repeat presses; block 4 replaces this with addresses, Cancel, and the timed messages. Results show one sentence until block 3. Drag and drop stays optional and unbuilt. Firefox's built-in WebDriver BiDi, driven by a small Node script, was used for browser checks because the Playwright plugin was not loaded in this session; no browser was downloaded.

62. **Keep screenshots as a dated timeline in the repository (user rule, 2026-10-23).** After block 2 the user asked for the screenshots to be committed, with dates in the names and a separate folder for each timeline, so progress is easy to see, and asked that every agent know the rule. Folders are `docs/screenshots/<YYYY-MM-DD>-<milestone>-<block>/`; filenames repeat the date and label, then view, state, theme, and width. Earlier folders are never changed. `docs/screenshots/README.md` indexes them, and the rule lives in AGENTS.md so every agent reads it at the start of a task. Blocks 1 and 2 were backfilled from the screenshots taken during their checks (19 images, about 3 MB). This applies to all later screenshot work, including the block 5 and 7 screenshots.

63. **Build M8 block 3: Results and Drawer details (authorized 2026-10-23).** Results shows the plain-facts line from Python's `summary`, the leads by level, and every lead ordered "Needs review" first, then by date and drawer; the browser sorts codes but never counts or calculates. The day and cashier tables listed in this plan's experience section are included as closed sections that fill when opened, so large uploads stay quick to show. Drawer details shows the tape, the count sheet, this drawer's leads apart from whole-day leads, and plain sentences on the limits and the bank-deposit contribution, all from Python's strings. Both tapes now come from one `TAPE_LINES` list in `web.py`; the Start example's amounts moved there too, still checked against `/api/demo`. Only drawers with their own leads can be opened until block 4 adds addresses. Wording avoided deadlines ("soon") and claims about causes; cashier totals say they describe records, not people.

64. **Repair block 3 after an outside review (authorized 2026-10-23).** The user brought a review of blocks 1 to 3; each claim was checked against the code and measured in Firefox before any change. Confirmed and fixed: the deposit sentence blamed a missing count even for counted drawers on incomplete days (three reasons now, in order: open, no count, day incomplete; no calculation change); drawer `2026-09-27-R2` widened the page to 362 px at 320 px because the tape's status line could not wrap; tape labels and error links were 22 px tall against DESIGN.md's 24 px rule; error links had 2 px between them; a hidden label kept stale text; an old Start error lingered; and the contrast test omitted the review colour as plain text (it passes at 6.36:1 or more). Focus rings on view headings, `main`, and the error summary appeared for keyboard users, not mouse users; they were removed because those are not controls. Not changed: guarding the file input against an empty change event, since cancelling the dialog fires `cancel`, not `change`. Option 1 for opening any drawer (links on whole-day leads plus a closed "All drawers" section) moves into block 4.

65. **Build M8 block 4: navigation and states (authorized 2026-10-23).** Views use `#/` addresses so Back, Forward, refresh, and copied links behave normally; filters replace the address instead of adding history entries; the skip link's `#main` is ignored by the router. Results live only in the page: a refresh or copied results or drawer link shows Start with "Results are not saved", and an unknown drawer code shows its own view. Downloads turn the report strings already in the response into files in the browser, so no server file is needed. Waiting uses the button's own words, Cancel, a notice after 5 seconds, and a 90-second limit with "Try again"; these timings live in `web.py`. Cancel, the time limit, and leaving the view end the wait at once and ignore any late answer. Option 1 from decision 64 is in: whole-day leads link to that date's drawers, and a closed All drawers section links to every drawer. Because the plan forbids the browser counting leads, the filter line describes the filter in words rather than "3 of 16". Prepare files shows server and connection failures beside its button instead of in the file error summary. CSS and JavaScript now total 52,441 bytes against the 60 KB budget, so block 5 has about 7.5 KB of room.

66. **Check M8 block 5: accessibility and browsers (authorized 2026-10-23).** After a session restart loaded the Playwright plugin, the user installed Google Chrome and chose to download Playwright's WebKit build (296 MB in `~/Library/Caches/ms-playwright/webkit-2368`, removable) to cover Safari's engine. Checks used the plugin's Playwright 1.64 copy and axe-core 4.14.0 (released 2026-10-05, SHA-512 matched the registry), run as scratch scripts rather than committed tooling, so the project gains no Node dependency. Results: 0 WCAG 2.0 to 2.2 A/AA violations and 0 best-practice findings in 136 scans; keyboard, 400% zoom, 200% text, reduced motion, live regions, and local-only requests all pass. Fixes: full row-header names on the Drawer details tape, a 44 px date list in WebKit, a two-column Drawer details layout only when it fits, the notice inside the header landmark, a favicon, and `.playwright-mcp/` in `.gitignore`. Accepted: WebKit's console message about its own select styling under the strict style policy, macOS opening the date list on the down arrow, and 200% text at 320 px (beyond WCAG's separate tests). WebKit reaches links and buttons with Option+Tab, as Safari does by default. No real screen reader or usability participant has been used; both remain open before M8 is done.

67. **Repair the block 5 checks after an outside review (authorized 2026-10-24).** The user brought a review of block 5; each claim was checked before any change. Confirmed: the two WebKit screenshots at 390 px of Results and Drawer details were identical pictures of Start, because Playwright's `page.goto` to the address the page is already on reloads it in WebKit (not in Chrome) and clears the in-memory results. The same step made WebKit's 400% zoom check measure Start for Results, Drawer details, and the missing-drawer view. The app behaved as designed; only the checks were wrong. Fixed in the scratch scripts: moves inside the app change `location.hash`, and every scan, measurement, and screenshot first confirms the one visible view and its address. A guard test shows the old step now fails in WebKit. All block 5 checks were rerun with the guard and match block 5's results, and WebKit's 400% zoom now confirms 320 px on every view. New pictures are in `docs/screenshots/2026-10-24-m8-block5-repair/`; the block 5 folder is unchanged, with a note in its index row. Not changed yet: the hidden "Minus" inside each Drawer details row header, which is also named in full ("Minus Cash refunds"). Whether it is spoken twice depends on the screen reader, and removing it risks losing the operator, so decide after a VoiceOver check. The check scripts stay outside the repository, as in decision 66. No site code changed.

68. **Configure and verify M8 block 6: Render Blueprint and live public deployment (authorized 2026-10-24).** Rechecked Render's official Flask, Free tier, Python version, and Blueprint docs on 2026-10-24. Render's Free web service provides 0.1 CPU and 512 MB RAM, sleeps after 15 minutes of idle time (waking in about one minute with Render's loading page), and has an ephemeral filesystem. Added `render.yaml` with `type: web`, `name: drawercheck`, `runtime: python`, `plan: free`, `buildCommand: pip install ".[web]"`, `startCommand: gunicorn --bind 0.0.0.0:$PORT --workers 1 --threads 4 --timeout 30 "drawercheck.web:create_app()"`, `healthCheckPath: /`, and `PYTHON_VERSION: 3.13.5`, with no disk or database. Using one worker with four threads keeps memory safely within 512 MB RAM while handling concurrent requests in separate temporary directories. Added `test_render_blueprint_matches_stateless_gunicorn_contract` in `tests/test_web_page.py`, which checks the Blueprint fields and runs `gunicorn --check-config` with those exact options. After the user pushed `0ec9baf` and deployed on Render, GitHub Actions [run 40075833849](https://github.com/GutsJr75/DrawerCheck/actions/runs/40075833849) passed on Python 3.12, 3.13, and 3.14, and the live site at `https://drawercheck.onrender.com` passed the full smoke check (security headers, `Try the example`, all seven `/examples/<file>` downloads, synthetic seven-CSV upload, all three report downloads matching local CLI output, `"Results are not saved"` on a fresh tab/reload, cold-start messaging, zero console errors, and zero third-party requests). Screenshots of the live site are in `docs/screenshots/2026-10-24-m8-block6/`. Block 7 (wrap-up) awaits **next**.

69. **Repair the block 6 review findings (authorized 2026-10-24).** The user asked to implement the three review suggestions. Replaced one threaded Gunicorn worker with two explicit sync workers, each with one thread and a 30-second worker timeout. This handles two checks concurrently while allowing a stalled worker to be stopped and replaced; it avoids adding timers or subprocesses to the reconciliation code. A new Unix-socket integration test uses the deployment command with a shortened two-second timeout: it failed with the old threaded settings, then passed with sync workers, proving another visitor can finish, stalled Python work stops, its temporary workspace is deleted, and a later demo succeeds. Two simultaneous combined-workload uploads, each with 1,000 drawers, passed locally in 2.36 and 2.30 seconds; the sampled sum of master and worker RSS peaked at 152.6 MiB on macOS, not Render. Changed the Start link to "Upload demo CSVs" and added a refresh/close reminder beside report downloads. Added the runtime test to optional-web CI. New screenshots are in `docs/screenshots/2026-10-24-m8-block6-repair/`. No push, Render setting change, live deployment, or new hosted CI result is claimed. Block 7 still waits for **next**.

70. **Finish M8 block 7 documentation (authorized 2026-10-26).** The user explicitly requested block 7 after supplying deployment screenshots and reporting the remaining repair checks passing. Independently observed repair CI run 40085196045, including successful optional-web steps on Python 3.12/3.13/3.14. The screenshots identify source `332f01b`, sync workers, and two worker PIDs at the same startup; they do not prove an effective timeout value. README now leads with the public demo, temporary results and host wake-up behavior, embeds two existing dated screenshots with local/public provenance, and explains each tool. Interview notes now describe the delivered website, shared Python calculations, isolation, Cancel versus server timeout, and honest project-sharing text. Added the M8 checklist with explicit unverified items. The user says no unfamiliar participant has tried the site and defers a possible friend check until later. Screen-reader validation also remains open, including whether the tape operator is spoken twice. Block 7 delivery is complete with these gaps recorded, not a claim that all validation passed. No UI code, new screenshots, hosting settings, repository metadata, push, or new feature milestone is included.

71. **Start M9 in three reviewed blocks (authorized 2026-10-26).** The user explicitly asked to proceed with M9. Block 1 implements R03_TRANSPOSITION_HINT: use the magnitude of a known variance, require whole dollars at least $9 and divisible by 9, and return an info-level hint only. Both shortages and overages qualify; no floating-point arithmetic or proof of a specific typo is implied. Reuse Python rule evaluation, generic report rendering, server-owned public labels, and existing browser lead components. The unchanged demo inputs already contain qualifying $45 and $9 shortages, so their two extra notes raise the expected total to 18. Cover the requested +$27 example in a focused test instead of changing deterministic CSVs. Bump the saved policy version so old results cannot silently mix old and new rule sets. R06 and R07 remain subsequent blocks and are not implemented here; resolve R07's historical median details before that block.

72. **Finalize the redesign proposal without starting M10 (planning authorized 2026-10-26).** The user requested "Finalize the redesign plan first." Preserve the proposed ledger palette, Atkinson fonts, and grouped drawer review, with the corrections in `docs/REDESIGN_PLAN.md`: compact Results, secondary downloads, separate drawer and whole-day counts, qualified tick wording, and filtering before grouping. Python supplies displayed counts and date labels; the browser only presents and navigates. Build Results and Drawer details before Start polish if M10 is approved. Defer optional review checkboxes and report restyling. Keep the existing calculation rules, resource caps, safe rendering, and no-outside-requests requirement. The archived concept review covers desktop light views only, not mobile, dark, interaction, or accessibility validation. The recommended M10-before-R06/R07 order remains a proposal; explicit M10 block 1 approval is required before code, then stop after each block for `next`.


73. **Deliver M10 block 1 only (authorized 2026-10-26).** The user's "I give you my approval" approves the next block under the finalized redesign plan, before the remaining M9 rules. Apply the shared ledger palette, Atkinson fonts, responsive type/spacing, drawer-and-tick brand mark, surface header, wrapping footer, and breadcrumbs. Keep the existing views and calculations until their own blocks. Use two Fontsource 5.3.0 Latin variable fonts (51,748 bytes total), preload Next only, and ship each original licence through package data. Reuse the existing hash routing and back-to-results role in the shared breadcrumb macro, preserving filters and heading focus. The existing CSS remains the canonical token owner; DESIGN.md mirrors it, with a drift test. WEB_PLAN.md remains the behavior contract and the audit manifest points to it. Verified local browser evidence and the generic static audit's seven external-handler detection limitations are in docs/M10_BLOCK1.md. Stop for next before block 2; no push, deployment, rule changes, or optional review checkboxes are included.

74. **Deliver M10 block 2 only (authorized 2026-10-26).** The user's "go for block 2" authorizes the Full run Results slip, responsive side column, quiet downloads, and Python count/date additions. Count affected drawers once by their highest own severity; count any flag without a shift identity as whole-day, while preserving R08-only deposit-day semantics. Shared English date labels also include opening/closing clock dates because the existing drawer view can cross midnight. Keep the DOM order filters, review, downloads, definitions and optional detail, with one control set and no positive tabindex. Put detailed lead counts in a closed disclosure. The no-leads tick draws once per run, stays still under reduced motion, and hides when no drawers qualify; it never means an exact match. Retain the flat list, current report contents, financial arithmetic, and all resource caps. Stop for next before block 3 grouping. Local checks, screenshots, budgets, and the unchanged generic audit limitations are in docs/M10_BLOCK2.md; no new hosted CI or deployment claim.

75. **Deliver M10 block 3 only (authorized 2026-10-27).** The user's "go for block 3" authorizes Results grouping, severity sections, filter cases, More detail, and required empty states. Filter leads before grouping, then retain the full-run drawer order and highest overall level. Use Python's section counts only without filters. Group every whole-day rule by date, keep its code in a disclosure, and link once to existing drawers. Give each drawer a linked register/date title and one visible unique code for same-register/date shifts; keep exact Python difference/status values. Reuse one lead-row renderer in Results and Drawer details, with rule codes retained on the latter and repeated date/drawer metadata replaced by its existing page context. Keep native filters, safe DOM insertion, resource caps, full-run downloads, and hash history. Reject inherited object keys as invalid filter values. No new core/server arithmetic or response fields are needed. Stop for next before block 4; evidence and limits are in docs/M10_BLOCK3.md.

76. **Deliver M10 block 4 only (authorized 2026-10-27).** After reporting the block 3 commit pushed, the user authorized Drawer details. Use a human register/date title with unique code/cashier/times beneath, and three exact Python outcome values. Status and own-lead level remain independent. Mark known tape inputs with qualified availability ticks; no outputs or unknowns are ticked. Fold only supplied zero rows when positive quantities exist, preserving all-zero versus absent counts and native aria-expanded/controls behavior. Keep full own/day leads and provide applicable saved-policy limit_text in Python's drawer response fields. Add Next through the filtered unique drawer sequence with no wrap and retain filtered Back links. Permit internal tape/count scrolling for large values and wrap outcome figures. Preserve core flags, reports, all resource ceilings, and the deferred checkboxes. Reuse existing styles and trim duplicate source comments already documented in DESIGN.md to stay under 60 KB. Stop for next before block 5; local evidence and remaining validation limits are in docs/M10_BLOCK4.md.

77. **Deliver M10 block 5 only (authorized 2026-10-27).** The user's "Start block 5" authorizes Start under the approved plan. Reuse the shared title scale, actions, example tape, six input-availability ticks, definitions, route handler, and request controls. Shorten the lead and move the example description after the actions. Add Count, Compare, Review as a native ordered list with responsive columns and existing spacing. Remove only the always-on sleeping-server hint, retaining the five-second notice and 90-second browser timeout. Preserve fake-data wording, keyboard focus, duplicate prevention, Cancel, retry, upload, and refresh recovery. No JavaScript or server/core changes are needed. Keep the 60 KB CSS/JS cap unchanged; 130 bytes remain. Finish evidence in separate October 27/28 screenshot folders without replacing earlier captures. Stop for next before block 6. See docs/M10_BLOCK5.md for checks and remaining limits.

78. **Deliver M10 block 6 only (authorized 2026-10-28).** After block 5's summary named Prepare files as next, the user's "Go for it" authorizes that block. Use a native two-step list, dashed drop area around the normal chooser, compact state/size/purpose/Example rows, Ready ticks qualified as added files, named missing-file guidance, and side help below/above the existing 960 px breakpoint. Both selection paths call addFiles and preserve same-name replacement, limits, server file problems, summary/row/input focus, waiting, Cancel, retry, and refresh behavior. New progress messages stay in errors.py. Rename the shared Results grid classes to work-layout/work-main and reuse them; remove unused legacy styles and redundant high-level comments while retaining why-comments. Keep all resource caps and calculations unchanged. Wrap long Prepare text and align long error links with the first bullet line. Stop for next before block 7; local evidence and remaining gaps are in docs/M10_BLOCK6.md.

79. **Deliver M10 block 7 local verification and prepare hosted follow-up (authorized 2026-10-28).** The user's next "Go for it" authorizes final redesign checks and documentation. Run the two-engine/theme/width/state matrix, keyboard, 200% text and narrow reflow, compare the pre-M10 snapshot, and measure unchanged resource ceilings. Fix two observed issues: move the named tape region from figure to a div wrapper, and allow severity count chips to break between inline blocks. Preserve figure/caption semantics, labels, focus, and financial results. Record 216 final scans without detected violations and retain initial failures. Earlier M8 zoom tooling emulated a 320 x 200 viewport plus DPR 4; correct that claim rather than calling it actual browser zoom. Native app control timed out, so real zoom remains unverified alongside screen-reader/usability checks. Observe block 6's real CI and public assets/functions, but do not push/deploy: local QA fixes need a later user publication and specific hosted follow-up. Update README/interview notes and the M10 checklist with these limits. Stop for next, with no remaining M9 rule authorization.

80. **Close block 7's hosted follow-up only (authorized 2026-10-28).** The user requested "do block 7" after the next-step summary identified hosted verification. Verify published runtime 62650f9 using CI run 40706484429, matching CSS/JS hashes and corrected tape markup, and real Chrome/WebKit example, seven-file fake upload, all reports, refresh, and focused count/tape checks. Sixteen public scans detect no WCAG A/AA/best-practice violation or page overflow. Record the initial Render wake-up separately from the later successful application responses. Make documentation/evidence changes only; no agent push or deployment. Keep actual browser zoom, screen-reader speech, and first-time-user testing unverified. The next implementation block remains M9 R06, requiring explicit approval.

81. **Invalidate a pending upload when accepted files change (authorized 2026-10-29).** Reuse stopWaiting in the shared addFiles handler for both the chooser and drop area, before replacing an accepted file. The prior upload's success or error must not update the new selection or a later run, even if abort does not stop delivery. Preserve the replacement and allow an explicit new check; ignored filenames do not interrupt the pending upload. Add opt-in Chrome/WebKit checks against real Flask responses held by test-only gates, with no production endpoints or application dependency. Keep all caps, cash calculations, visual styling, and the remaining M9 rules unchanged. Commit dated captures and evidence, then stop for next.

82. **Apply a small Hallmark polish (authorized 2026-11-03).** The user asked for an audit "to see what AI flags our website has", then approved the small fixes. Two changes in `app.css`: `padding-left: var(--space-group)` on `.check-process ol` and `.prepare-steps` (same 1.5rem, now tokenised) and `text-wrap: balance` on h1 to h3. A third, `overflow-x: clip` on `html` and `body`, was tried and reverted the same day: at 200% text in a 320 px window the original page overflows by 25 to 232 px (a horizontal scrollbar), and `clip` would hide that content with no way to reach it. Those overflows were then fixed at their causes the same day (decision 83). To stay under the 60,000 byte CSS/JS budget (it had 17 bytes spare), two identical rules were merged into their earlier twins (the 3px focus ring for `.file-input:focus + .button`, and the underline hover for `.help summary`); CSS/JS now totals 59,958 after decision 83. Kept on purpose after review: the "Full run" label on Results (it states that the slip ignores the filters below it, which the heading does not say) and the 4px left borders on error, waiting and note boxes (each has text and a native alternative would drop the severity cue). Hallmark's other findings were false positives: the global `:focus-visible` ring and `.button:active` and `[aria-disabled]` styles exist; the 48 "straight quotes" are Jinja code; the stamp rule applies to Hallmark builds, not this locked design system. The audit tool and its puppeteer-core install live outside the repository; `.hallmark/` output is ignored.

83. **Fix the large-text overflow at 320 px at its causes (authorized 2026-11-03).** The user approved fixing the sideways scroll found at 200% text in a 320 px window. Three causes, three small changes. Start's grid column grew to fit the example tape, whose amounts cannot wrap, so the heading and buttons were pushed off screen: grid children get `min-width: 0` and the Start tape gets the same labelled, focusable scroll region as Drawer details (`aria-label="Example count tape"`). Rule codes with underscores under a drawer lead could not break: `overflow-wrap: anywhere` on `.lead-item`. The header wordmark was 25 px too wide: its size is now `min(1.25rem, 8vw)`, unchanged at normal text and slightly smaller only when text is enlarged on a very narrow screen; letting the word break across lines was tried and rejected as ugly. The `.tape` and `.count-sheet` rules had identical bodies and were merged to stay under 60,000 bytes (now 59,958). Start gains one keyboard stop for the tape region, as Drawer details already has. Open limit: at 200% text in a 320 px window a long word such as "September" in the Drawer title breaks across lines. No core, server, or calculation changes.

84. **Give Results' outcome column one width (authorized 2026-11-03).** The user pointed out that "Difference" started at a different horizontal position in each review row. Each row is its own flex line and the outcome block took the width of its own text, so "Balanced (within $1.00)" pushed its left edge further left than "Missing records". `.group-outcome` now has `flex: 0 1 12rem`, so every row shares one left edge. 12rem was chosen by measuring: the widest outcome in the demo is about 176 px, and 13rem or more would stack the rows at the 960 px layout where they sit side by side today. The shrink value keeps the block inside the screen at 200% text in a 320 px window (a first version with no shrink overflowed there and was fixed before release). Longer wording would wrap inside the block. CSS/JS totals 59,977 bytes. No core, server, or calculation changes.

85. **Plan a cashier and manager workflow before more rules (planning authorized 2026-11-04).** The user chose both audiences on separate pages, permitted research-based assumptions, then asked to update the plan so work proceeds one step at a time. Use a fictional small US convenience store with one closing count per register/day as a working assumption, not an observed business requirement. Follow the separately gated blocks in `docs/M11_PLAN.md`: first a fictional walkthrough, then README cleanup, then manual-entry checks and the two temporary views. Keep R04/history and R08/deposits unavailable in isolated checks, disclose partial R09 coverage, and never fabricate supporting records to imply complete checks. M12 saved local records require a separate reviewed contract. Retain all existing evidence paths and screenshots. This documentation update does not authorize coding, participant outreach, deployment, or real-data use. Earlier next-R06 statements describe the old schedule.

86. **Prepare the fictional closing walkthrough (M11 block 1, authorized 2026-11-04).** The user's "go for block 1" authorizes the walkthrough only. Use three registers on one fictional day: R1 balanced within tolerance at -$0.25, R2 short $20.00 without sign-off, and R3 with no register report. The invented register report prints no expected cash, so the count comes first. Confirm every expected answer by writing the packet as the seven CSVs and running import, reconcile, and explain, rather than relying on hand arithmetic. Keep those files and the generator script outside the repository, as in decision 66; the tables in `docs/M11_BLOCK1.md` hold every figure block 4 needs. The agent's walkthrough of the current local site is recorded as agent observations, not user testing. No screenshots were taken because the site's appearance did not change. Participant testing stays pending and carries into block 9; nobody was contacted. Five new block 3 questions are listed in `docs/M11_BLOCK1.md`.

87. **Separate the participant packet from the answer key (block 1 repair, 2026-11-04).** An outside review found that task 1 asked for a count from a drawer description that did not exist, with no blank sheet, and the completed sheets sat beside the tasks. `docs/M11_PARTICIPANT_PACKET.md` now holds everything a participant may see, including a "not available" choice on the figures form; `docs/M11_BLOCK1.md` is the facilitator guide with the answer key and result cards. Drawer C's count is in the packet because another cashier counted it. Result cards follow current lead wording except drawer C, which tests "register report" in place of "POS totals". Expected answers are unchanged.

88. **Lead the README with the product (M11 block 2, authorized 2026-11-04).** The user's "next" authorizes the README front page. Order: purpose, Try it, What a result looks like (the September 3 R1 drawer and both existing October 28 screenshots, captioned as predating the November 3 layout fixes), short Limitations, Why, and a five-row status table. The milestone-heavy status text moved, unchanged in substance, to a Verification section near the end that separates hosted evidence for `62650f9`, local-only fixes after it, and unverified checks. The detailed section is renamed "Limitations in detail" so the brief's required items stay. The planned manual entry appears only as planned. No new screenshots, because the site did not change; no evidence or screenshot paths moved.

89. **Draft the one-drawer input and check contract (M11 block 3, authorized 2026-11-04).** The user's "next" authorizes the contract only. Proposed: real opening and closing times from the report rather than a new closed flag, so no placeholder time and no change to `Shift`; explicit R01, R02, R03, R05, and R09 calls with R04 and R08 reported "not run"; only the whole register report may be unknown; every count line needs a number; drops as a list or an explicit none; one optional recount; all JSON values as strings; all field errors returned at once; no server storage at all; card sales, voids, and no-sale counts become `int | None` because manual entry does not collect them. The core's "Missing POS totals" message stays for now. Found while drafting: CSS/JS is 23 bytes under its 60,000-byte budget, so the user must choose a budget option before block 5. Not approved until the user reviews it.

90. **Revise the contract after the user's review (M11 block 3, 2026-11-04).** The user chose one combined 90,000-byte CSS/JS budget, with conditions: every application CSS/JS file counts, the limit is a ceiling, a local Chrome baseline is measured before block 5 changes assets and repeated in block 9 (a slowdown over 20% is investigated; both figures are project choices), and loading is split only if measurements show a benefit. Block 5 updates DESIGN.md and the budget test together. Contract clarifications: times and starting cash come from a shift slip, now in the participant packet for every drawer, and missing times or a missing drop log are sent as `null` and answered with a plain "cannot check" message instead of a guess; the recount response carries the first count's difference and status from Python with a labelled basis; R09 coverage lists checked and unavailable parts from the actual inputs, so "expected cash not negative" is unavailable without a report; and a delivery table states what blocks 4 to 8 each build, with recount and the closing sheet unavailable until blocks 7 and 8. Only money and count values are required to be strings. The contract still awaits the user's review.

91. **Build the shared one-drawer check (M11 block 4, authorized 2026-11-04).** The reviewer's confirmation that the contract was ready, relayed by the user, authorized block 4 only. `drawercheck/drawer.py` validates the entries, builds a `Shift` in memory, and calls R01, R02, R03, R05, and R09 by name in the CSV path's order, so both paths list leads identically. `reconcile.shift_outcome` was split out of `calculate_shift` so the outcome can be calculated without running every rule; `calculate_shift` behaves as before. `PosTotals` card sales, voids, and no-sale counts are now `int | None`. Validation reuses `parse_dollars`, `has_unsafe_controls`, and the importer's ID rules, with new limits for this path only (each amount $999,999.99, each quantity 99,999, 20 drops). Every message is in `errors.py`. A test caught `str.capitalize()` turning "ID" into "id"; a small helper capitalizes only the first letter. The endpoint uses no workspace, database, or log of values; tests make any workspace use fail. `recount` must be `null` and `initial_count` and `closing_summary` are `null` until blocks 7 and 8. The README request table lists the endpoint as unused by any page.

92. **Build Close a drawer (M11 block 5, authorized 2026-11-04).** The user's "go for block 5" authorizes this block. The performance baseline was recorded before any asset change; the budget then became 90,000 bytes in DESIGN.md and the test, which now counts every subfolder. The page follows the contract's order (shift slip, count, report, drops, check); an early draft put the count first and was swapped back to match the contract. The count sheet is a narrow paper table without running totals, because totals are cash arithmetic. Neither choice group starts chosen, so "no report" and "no drops" are never assumed; unchosen groups are the only checks made in the browser. Field problems use one focused summary plus inline messages; count errors take a full-width row after a 320 px screenshot showed labels and messages squeezed letter by letter. Review is deliberately minimal (outcome and leads) and both pages stay unlinked from Start until block 6 shows check coverage. After-measurements showed DOMContentLoaded +22.7%, so both versions were remeasured in three alternating rounds; the spread between runs exceeded the difference, so it is not treated as a regression. The committed WebKit regression test could not launch with the installed browser build, which is recorded rather than worked around in the committed test.

93. **Repair Close a drawer messages (M11 block 5 repair, 2026-11-04).** An outside review, relayed by the user, reproduced two problems: messages for fields hidden by a choice stayed, with summary links that could not focus a useful control; and messages for the choice groups and "Times not available" were only visual. Each message now has one owner (input, fieldset, or checkbox) carrying `aria-invalid` and `aria-describedby`. A choice clears messages for fields it hides or disables and for the group it answers. Removing a drop clears drop messages before renumbering, rather than moving messages between rows, because the server's numbering no longer matches. A committed opt-in browser test covers all three and fails on `cc96418`. Both browser scripts accept `DRAWERCHECK_WEBKIT_EXECUTABLE` so an installed WebKit build can be named; this closed the earlier WebKit gap locally, with the unofficial version pairing recorded. The WebKit stylesheet notice is described as predating block 5 with its source not established.

94. **Build Review a drawer (M11 block 6, authorized 2026-11-04).** The user's "next" authorizes this block. Review reuses the drawer tape (one shared fill function now serves Drawer details and Review), shows Python's count lines, leads, and per-rule coverage with the records check's checked and unavailable lists, and adds a sign-off with Check again. The sign-off lives on Review; editing it hides the old result rather than showing leads that no longer match, and a late reply is ignored through the existing stop mechanism. A new check from Close a drawer clears the sign-off, because a sign-off belongs to the figures it was given with; this also avoids sign-off errors appearing for fields on a hidden page. The sign-off limit in the page text comes from the settings, not a typed $20.00. With coverage shown, Start links to Close a drawer. Screenshots caught a full-width note field and a mid-word break of "Quantity" at 320 px from the view's wrapping rule; both were fixed before commit. No saved-review claim is made.

95. **Add the recount comparison (M11 block 7, authorized 2026-11-04).** The user's "next" authorizes this block. The server checks the recount and returns the first count's figures against the same expected cash, with no rules run on the first count, so the page compares two Python results instead of subtracting. The recount sheet starts blank rather than copying the first count, so a recount stays an independent count. The recount lives on Review beside the sign-off and shares its stale handling: any recount edit or removal hides the result until Check again. Removing a recount clears its entries; a new check from Close a drawer clears both recount and sign-off. Recount messages begin "Recount:" so a problem cannot be read as the first count's. `parse_drawer` now returns the recount separately and the shared count-line builder serves both counts.

96. **Export the checked closing snapshot (M11 block 8, authorized 2026-11-04).** The user's "Go for block 8" authorizes the HTML download and print styles. `reports/closing_sheet.py` renders the same formatted Python response that Review displays, with no second calculation or rule pass. Shared escaped tables and inline CSS keep the existing full-run HTML unchanged. The file retains both counts, unavailable checks, supplied unverified reviewer details, generation time, and example settings. Review reuses the existing Blob download helper and hides the action with stale results. The export is a snapshot, not saved history; later edits require checking and downloading again. Offline browser tests, hostile-text tests, and A4 page inspection cover the new output. No CSV format, persistence, dependency, or limit changes.

97. **Finish M11 with end-to-end verification (M11 block 9, authorized 2026-11-04).** After reviewing block 8, the user asked for its two small follow-ups and then block 9. The closing sheet now shows opened and closed as date words plus a 24-hour time, built from Python's date labels; the sample was regenerated and a test now fails if it drifts from the generator. A committed end-to-end browser test covers keyboard use (WebKit reaches links with Option+Tab, as Safari does), refresh, Cancel on both pages, network and server failures with retry, markup-like IDs shown as text, and the 20-drop limit. The first text-size matrix passed while the entry count sheet was in fact 478 px wide in a 240 px space at 200% text in a 320 px window, because the check only treated hidden overflow as a failure. The sheet is now a size container that stacks each line below 12.5rem, a width that grows with text, so normal text keeps two columns; the matrix now also fails on unnamed sideways scrolling. A first performance comparison across days showed +45% to +71%; eight alternating rounds against the block 5 baseline code under the same load showed changes within a few percent, so no M11 slowdown is claimed and both results are kept. Participant, screen-reader, actual zoom, hosted CI, and live checks are recorded as unverified. M12 is not started.

98. **Repair block 9's verification gaps (2026-11-04).** An outside review, relayed by the user, found that CI never ran the M11 web tests (the full suite ran before Flask was installed, then only three older files), that the large-text layout check lived only in a scratch script, and that the closing sheet's 200% text rows tested nothing because the sheet used the M4 report's fixed pixel sizes. CI's web step now runs the whole suite. `tests/browser/large_text.cjs` covers both count sheets and the sheet, failing on `039a135` and `19c27ff` respectively. The sheet sets on-screen text sizes in rem, equal to the old sizes at default settings, leaving print sizes and the full-run report unchanged; once text could grow, long rule codes were cut off by the report frame's hidden overflow, so the sheet's paragraphs and list items now wrap long words. The test opens the sheet on its own page because the site's style policy blocks its inline CSS on the site's page. Evidence corrections: all of M11 was already on GitHub, and performance was measured on the 78,617-byte build. Block 9 files are corrected in place with notes, and new evidence and screenshots sit beside them.

99. **Give DrawerCheck a distinct brand mark (authorized 2026-11-04).** The user asked to create and place a business-style logo. Use an original geometric DC monogram with filled, joined letterforms instead of a generic drawer-and-tick pictogram. Keep the established pine/green palette and local Atkinson wordmark, with light/dark SVG exports selected by `picture` and a padded favicon variant. Fixed fill attributes avoid inline SVG styles under the existing security policy. Header size/gap follow its text size, and the adjacent visible name supplies the link's accessible label. No external asset license, dependency, calculation, or navigation change. Preserve the user's existing uncommitted WEB_PLAN.md edit.

100. **Make the deep-JSON test portable (authorized 2026-11-04).** The user explicitly said "go fix" on the proposed contained repair. A 16,000-level array can either hit the parser's recursion guard or parse and then fail the drawer's object-shape validation. Keep HTTP 400 and allow only the two existing complete plain-error replies for that case. Other unreadable and wrong-shape cases keep exact-message assertions. A separate test forces `RecursionError` during parsing and requires the exact friendly reply, restoring the parser before decoding the response. Reproduce the old CI failure with a controlled parser-success probe, then verify the repaired test with both parser outcomes. No application code, input limit, Python-version matrix, or browser behavior change. Commit locally and stop before publication and hosted verification.

## Math and test commitments

All monetary values below are integer cents internally:

- Expected drawer = opening float + cash sales + paid-ins - cash refunds - paid-outs - safe drops.
- Counted drawer = sum of denomination cents multiplied by quantity.
- Variance = counted drawer - expected drawer.
- Expected daily deposit = total counted cash + total safe drops - retained float multiplied by registers closed, only when the day's required inputs are complete.
- Worked example: 20,000 + 125,075 - 1,200 - 2,000 - 90,000 = 51,875 expected; 49,875 counted gives -2,000 variance; 49,875 + 90,000 - 20,000 = 119,875 deposit.

The count sheet stays independent of POS totals. Explain blind counting as a human practice, without pretending code can prove when someone looked at the expected total. Card sales are imported but excluded from cash calculations.

Use the supplied denomination list: 10000, 5000, 2000, 1000, 500, 200, 100, 50, 25, 10, 5, and 1 cents. R02 uses only 100, 500, 1000, 2000, 5000, and 10000 cents.

The test suite must cover:

- Money parsing/formatting, `0.10`, negative display, invalid precision, exponent rejection, and no float-based money arithmetic.
- Parameterized formulas and threshold boundaries; triggered/not-triggered cases for every implemented rule.
- BOM, missing/wrong/extra/duplicate headers, empty/header-only files, blank lines, quoted commas, multiline records, Windows line endings, invalid row widths, exact file/line/column errors, duplicate locations, and transaction rollback.
- Hash-based repeated imports with no row-count changes; fresh-data imports invalidating old results; repeated reconcile with identical output; partial date ranges with earlier history.
- Connections closed normally and on failure. Set pytest `addopts = "-W error::ResourceWarning"`; only change the warning strategy if demonstrated flaky, keeping explicit closure tests and recording why.
- Deposit exact/mismatch/missing/unexpected/ambiguous outcomes, inclusive lag boundaries, tied amounts, the documented greedy failure, and incomplete days.
- Each translated CLI error through `main(argv)` and temporary paths; no network or dependence on today's date. Simulate permission failures where OS behavior would otherwise vary.
- HTML escaping and all six CSV danger prefixes: `=`, `+`, `-`, `@`, tab, and carriage return.
- A full-demo test asserting the complete expected flag set by date, shift, rule, and severity, not merely that selected flags exist. S1 must lack R05, S2 must include it, S3 must include R04 on September 14 and 18, S4 must remain warn, S5 must be missing, S6 must be a review mismatch, and S7/S8 must have their intended integrity findings.

## Risks and how to contain them

| Risk | Planned response |
| --- | --- |
| Import validation grows beyond the time budget. | Separate header handling, value parsers, and explicit per-file handlers. Avoid a generic import framework. |
| One error creates misleading follow-on flags. | Preserve unknown values; suppress calculations that need missing inputs; show incomplete days explicitly. |
| Demo expectations fight the greedy deposit rule or history window. | Pin scenario dates, cashier assignments, deposit timing, and expected flags. Test the complete generated output in M5. |
| Partial runs reuse deposits or miss prior cashier history. | Calculate against full required context before filtering stored/output dates. |
| Reporting zero flags incorrectly means no reconciliation. | Store completion separately from flags and test a clean, balanced dataset. |
| A documentation example is mistaken for a standard. | Attribute references and label thresholds, matching, and demo data as learning examples. |
| Python or SQLite behavior differs by machine. | Check SQLite at startup; use the verified local interpreter; test supported Python versions in CI. |
| CI cannot be observed locally. | Finish the workflow and local verification, report the exact remote access limitation, and do not mark remote CI as passing without a real run. |
| Web work expands the project or duplicates calculations. | Finish M2 through M6 first. Keep a separate optional web layer and call the same tested core functions. |
| Public uploads mix visitors' data or consume unbounded resources. | Use a fresh temporary workspace per request, fixed input filenames, explicit limits, and cleanup/isolation tests. |
| A free host sleeps or loses local files. | Keep the app stateless, explain delayed first loads, and verify current hosting limits at deployment time. |

## Verification and milestone handoff

README and AGENTS.md will include these commands, with Python 3.12 or newer as a prerequisite and 3.13/3.14 recommended for development:

```text
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest -q
ruff check . && ruff format --check .
drawercheck --help
```

After each implementation milestone, record the commands actually run and their outcomes, add its three-bullet learning entry, commit only the milestone files, and stop. M0 has no tests or linter yet, so its verification is a document and scope review, not a claimed test pass.

At M6, test a clean checkout with a new environment and run the exact required demo chain:

```text
drawercheck demo-data && drawercheck import --dir data/demo && drawercheck reconcile && drawercheck report --from 2026-09-01 --to 2026-09-30
drawercheck explain 2026-09-03-R1
drawercheck report --from 2026-09-01 --to 2026-09-30 --format html --out examples/sample_report.html
```

Print PASS or FAIL for each definition-of-done item, with an explanation for anything not verified. Do not describe an unrun check as passing. The checklist covers the fresh install and quality checks, demo chain, S1 explanation, complete expected flags, tested troubleshooting messages, CSV safety, and observed GitHub CI plus the finished README. Count tests with an actual collection command before using a number in career material.

M6 completes the original core checklist. M7 and M8 add the checks in `docs/WEB_PLAN.md`; complete those before calling the expanded project finished. Keep core tests free of external network dependencies, use Flask's in-process client for web tests, and use a local browser for UI verification. Check the actual public deployment separately during M8.

## Reference review

Reviewed on 2026-10-22. Concept references were consulted before the implementation plan. Their broader accounting, staffing, and security guidance does not expand this project's scope. The supplied brief, with the explicit public-frontend amendment above, is the implementation contract. Web references are recorded in `docs/WEB_PLAN.md`.

### Reconciliation concepts

| Supplied reference | Access and use |
| --- | --- |
| [Drawer reconciliation](https://docs.wcpos.com/reports/reconciliation) | Read. Confirms the float, cash sales, refunds, drops, and payouts relationship. |
| [Balancing a cash drawer](https://www.shopify.com/blog/balancing-a-cash-drawer) | Read. Supports independently counting before comparison and documenting cash movements. |
| [End-of-day close and three-way reconciliation](https://beancount.io/blog/2026/09/14/end-of-day-close-z-reports-cash-drawer-daily-sales-reconciliation-guide) | Read. Background for blind counts and separate POS, physical cash, and bank comparisons. |
| [Daily sales and bank deposits](https://beancount.io/blog/2026/10/12/daily-sales-reconciliation-cash-heavy-business-pos-till-bank-deposit-guide) | Read. Background for preserving the prepared deposit amount through the bank handoff. Use the brief's explicit float/refund/payout formula. |
| [Example cash-handling checklist](https://app.manifest.ly/public/checklists/cash-handling-checklist) | Read. Example thresholds and second-person review only; does not establish industry standards or validate every DrawerCheck default. |
| [Supplied cash-count article](https://help.hotschedules.com/hc/en-us/articles/4404885792781) | Direct retrieval failed and the exact article was not located. Read this official replacement: [Mobile Cash Reconciliation](https://help.hotschedules.com/hc/en-us/articles/28816788225293-MacromatiX-Mobile-Cash-Reconciliation), which describes blind counts and required variance comments. Do not claim the original page was read. |
| [Cash over and short](https://www.accountingtools.com/articles/what-is-the-cash-over-and-short-account.html) | Read. Background for recording differences; no ledger posting or professional accounting claims will be added. |

### Python, database, and tooling references

| Reference | Detail used in the plan |
| --- | --- |
| [sqlite3](https://docs.python.org/3/library/sqlite3.html) | Parameters, row objects, explicit transaction behavior, and connection ownership; also checked the Python 3.13 page. |
| [Decimal](https://docs.python.org/3/library/decimal.html) | Construct from strings and avoid float conversion; enforce the CSV spelling separately. |
| [argparse](https://docs.python.org/3/library/argparse.html) | Subcommands and deliberate override of the normal usage-error exit code. |
| [csv](https://docs.python.org/3/library/csv.html) | Correct newline handling, readers/writers, and physical line tracking. |
| [tomllib](https://docs.python.org/3/library/tomllib.html) | Binary file loading and `parse_float=Decimal`. |
| [dataclasses](https://docs.python.org/3/library/dataclasses.html) | Readable records with frozen fields where appropriate. |
| [random](https://docs.python.org/3/library/random.html) | A dedicated seeded generator for fake data, independent of global state. |
| [html](https://docs.python.org/3/library/html.html) | Escaping text and quoted values. |
| [contextlib](https://docs.python.org/3/library/contextlib.html) | `closing()` reliably closes owned connections. |
| [SQLite STRICT tables](https://www.sqlite.org/stricttables.html) | Minimum SQLite version and stricter storage types. |
| [pytest getting started](https://docs.pytest.org/en/stable/getting-started.html) | Assertions and isolated temporary paths. |
| [Ruff](https://docs.astral.sh/ruff/) | Linting and formatting configured in `pyproject.toml`. |
| [GitHub Python CI tutorial](https://docs.github.com/en/actions/tutorials/build-and-test-code/python) | Matrix workflow structure; official action release pages were checked separately as recorded in Decision 22. |
| [Claude instruction files](https://code.claude.com/docs/en/memory) | A `CLAUDE.md` file can import the shared `AGENTS.md`. |
| [AGENTS.md guidance](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Project conventions and instruction-file scope. |

The rolling `/3/` Python links may show newer APIs than the supported minimum. During implementation, verify any unfamiliar API against the Python 3.12 or 3.13 documentation rather than adopting a newer-only feature.
