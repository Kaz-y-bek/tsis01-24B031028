# Testing, security and quality

**Scope:** Bolt Version 3 export; checks performed on 6 December 2026 (Kazakhstan local date). Not a final release or teacher checkpoint.

## Automated checks

Chromium 144.0.7559.96 via Playwright: the four exported files were loaded into an isolated browser document with the CSS and JS inlined, preserving their content. Direct file and local URL navigation were blocked by the execution environment; this test does not verify actual HTTP delivery, asset requests, HTTPS, or browser cache. Smooth scrolling was disabled for deterministic navigation checks. Browser screenshots and JSON are actual outputs, not mockups. Node v22.16.0 syntax checks exited successfully.

35 browser observations: 34 passed, 1 failed (navigation accessible name). 18 viewport/language combinations passed measured overflow, logo collision and language-button bounds checks.

The CSV uses the prescribed PASS/FAIL vocabulary. Rows explicitly marked NOT EXECUTED in actual are unmet release gates, not executed failures. Partial scope is noted in the actual column. Do not count pending checks as completed tests.

## Requirements traceability

| AC | Test IDs | Result |
|---|---|---|
| AC-01 | T-01 | PASS (tested scope) |
| AC-02 | T-02 | PASS (tested scope) |
| AC-03 | T-03 | PASS (tested scope) |
| AC-04 | T-04 | PASS (tested scope) |
| AC-05 | T-05 | PASS (tested scope) |
| AC-06 | T-06 | Unmet / partial; see CSV |
| AC-07 | T-07 | PASS (tested scope) |
| AC-08 | T-08, T-09, T-17 | PASS (tested scope) |
| AC-09 | T-10, T-11 | Unmet / partial; see CSV |
| AC-10 | T-12 | Unmet / partial; see CSV |
| AC-11 | T-13 | PASS (tested scope) |
| AC-12 | T-14 | PASS (tested scope) |
| AC-13 | T-15 | Unmet / partial; see CSV |
| AC-14 | T-16 | PASS (tested scope) |

## Manual user testing

The student supplied Bolt screenshots for the initial, second and third versions, including 375 px and three language views. Version 3 screenshots show the Russian desktop header without collision and a closed mobile menu. Independent human testing is still required: ask one person to select a language, open and close the mobile menu, and navigate to Education and Privacy. Record date, device/browser, actions, feedback, observed defects and retest outcome; use a non-identifying participant label. No peer result has been invented.

## Defects and corrections

| Defect | Initial observation | Correction | Retest |
|---|---|---|---|
| D1 | Full display name missing | V2 added localized hero name | Seen in V2/V3 screenshots and dictionaries |
| D2 | Mobile menu persistently visible | V2 honors hidden and closes on interactions | V3 toggle, Escape, outside, scroll and anchor tests passed |
| D3 | Russian desktop navigation overlaps KZ | V3 navigation breakpoint 1320px | 18 viewport/locale checks passed |
| D4 | Desktop-to-mobile transition can leave menu open | V3 matchMedia synchronization | Resize check passed |
| D5 | Navigation landmark accessible name is English in RU/KK | Proposed: use localized aria label via existing dictionary mechanism | Open; retest after change |
| D6 | Contact link absent | Safe fallback currently displayed | Open; confirm acceptable contact method |

## HTTPS, input validation, secrets, authentication, failure handling, backup

- HTTPS: not verified; InfinityFree deployment still pending. Check certificate, resources and public links after release.
- Input validation: no free-text input, form or backend; language selection uses predefined codes and dictionary lookup. No submitted user data.
- Secrets: no credentials observed in four site files. Review tracked files, Git history and evidence before public release; no SSH private keys, account passwords or tokens should enter Git.
- Authentication: not used or needed in static portfolio.
- Graceful failure: unsupported language is ignored by applyTranslations; normal controls supply known codes. JS-disabled content completeness and second-browser behavior not verified. The nav landmark label requires localization. No blanket accessibility or security certification is claimed.
- Backup: student created a public Git repository and prior commits; original Bolt exports retained. Version 3 commit not independently verified yet.
- Privacy: release review should minimize identifying details, avoid personal contact details and review the chosen display name and educational detail combination before hosting. No approved contact link is in Version 3.
- Performance: 23,366 bytes across the four source files; live network measurement pending.

## Evidence

See `tests.csv`, `evidence/v3-browser-results.json`, `evidence/v3-static-checks.txt`, `evidence/v3-browser-check.py`, and the actual version 3 screenshots. The Playwright script is optional reproducibility evidence; Python Playwright and Chromium are needed to rerun it. `CHROMIUM_PATH` can override the executable location.
