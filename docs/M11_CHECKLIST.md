# M11 closing workflow checklist

All nine M11 blocks are complete locally. GitHub Actions evidence was added
on 2026-12-22.

| Check | Status | Evidence |
| --- | --- | --- |
| Fictional walkthrough packet with expected answers | Done | [Block 1](M11_BLOCK1.md), [participant packet](M11_PARTICIPANT_PACKET.md) |
| README leads with the product | Done | [README](../README.md) |
| Input and check contract | Reviewed and implemented | [Contract](M11_CONTRACT.md) |
| One-drawer check matches the CSV path | PASS | Block 4 parity tests for every walkthrough case, with and without sign-off |
| Close a drawer, Review a drawer, recount, closing sheet | PASS locally | [Block 5](M11_BLOCK5.md), [block 6](M11_BLOCK6.md), [block 7](M11_BLOCK7.md), [block 8](M11_BLOCK8.md) |
| Python, web, and lint checks | PASS locally | After the [Python 3.14 test repair](M11_PY314_REPAIR.md), 825 tests passed and 14 opt-in browser cases skipped on Python 3.13.5. Both Ruff checks passed. The earlier run with browser tests passed 838 |
| Chrome and WebKit flows | PASS locally | 14 committed browser cases, including enlarged text, including keyboard, refresh, Cancel, failures, late replies, and safe text ([block 9](M11_BLOCK9.md)). WebKit build 2370 is an unofficial pairing with Playwright 1.65 |
| Accessibility scans | PASS within tested scope | 128 axe-core 4.14.0 scans, no violations; tape contrast incomplete as in M10 |
| Text size, narrow screens, both themes | PASS within tested scope | 96 checks after two fixes: count lines stack at large text, and the closing sheet follows text size ([repair](M11_BLOCK9.md#repair-after-review-2026-11-04)); a committed browser test covers both |
| Unknown stays unknown; zero stays zero | PASS | Missing report, blank count lines, drop log, and times tests |
| Check coverage disclosed | PASS | Review and the closing sheet say which checks ran and which could not |
| Performance | No slowdown attributable to M11 | Eight alternating rounds within a few percent; first cross-day comparison retained |
| CSS and JavaScript budget | 79,117 of 90,000 bytes | `test_static_files_meet_the_performance_budget` |
| Participant usability | UNVERIFIED | No participant session; nobody contacted |
| Real screen reader | UNVERIFIED | Not used |
| Actual 400% browser zoom | UNVERIFIED | Not done |
| Hosted CI | PASS | `cb2c1ef` passed on Python 3.12, 3.13, and 3.14. The later `main` commit `c8b0e09` also passed. [Repair run](https://github.com/GutsJr75/DrawerCheck/actions/runs/41965835030) [Main run](https://github.com/GutsJr75/DrawerCheck/actions/runs/45525912324) |
| Live public closing workflow | PASS in Chromium | Completed manual entry, review, recount, and closing-sheet download on 2026-12-22. [Hosted closing workflow](#hosted-closing-workflow) |

## Hosted closing workflow

On 2026-12-22, the public homepage returned HTTP 200. The served
`app.css`, `app.js`, and `logo.svg` matched the SHA-256 hashes of those files
in `3dcc4bb`. The asset match identifies the tested frontend files. The
running server's commit was unavailable from the public response.
[Public demo](https://drawercheck.onrender.com/)

The hosted smoke check used Chromium 156. Its browser requests went through
the Cloud proxy using Playwright's HTTP client with the configured CA trust.
Starting on the homepage, the check followed **Close a drawer** and entered
fictional [case B](M11_BLOCK1.md#the-cases).

- **Close and review:** expected cash was $685.65 and the first count was
  $665.65, for a $20.00 shortage and three review leads. Entering a fictional
  verifier ID and note cleared the missing-sign-off lead. The cash
  difference stayed at -$20.00.
- **Recount:** adding one $20 bill brought the recount to $685.65. The
  comparison showed both the original -$20.00 and the recount's $0.00.
- **Download:** the closing sheet preserved both counts and the supplied
  reviewer details. The downloaded HTML rendered in an offline browser
  context, applied its print styles, and made zero HTTP requests. The sheet
  showed the repeated-shortage and deposit checks as unavailable.
- **Missing input:** setting the register report to unavailable produced a
  sheet showing unknown expected cash. All four submitted checks returned
  HTTP 200. The browser recorded zero uncaught page errors.

Participant usability, screen readers, and actual 400% browser zoom remain
open.
