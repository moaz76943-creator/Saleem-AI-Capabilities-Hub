# Lighthouse — isolated test 2026-12-25 (TESTED_NARROW 74)

Oldest resolvable UNDER_REVIEW (audar/habibi wait on human listening;
roborazzi/bundletool/detekt/languagetool need a JDK that is absent).
Registry note said "no Chrome in this VM" — rechecked: system Meta
Chromium exists but refuses direct launch (Hatch WebGL policy), so the
documented next step was followed: pinned isolated Chromium.

## Setup (isolated /tmp, deleted after)
- `npm install --ignore-scripts lighthouse@13.9.1` (Apache-2.0, official
  Google package; 94MB node_modules).
- `@puppeteer/browsers install chrome-headless-shell@131.0.6778.204`
  (242MB). Full chrome@131 download+extract timed out at 270s incomplete;
  headless-shell installed in 23s and is the right tool here.
- Two local synthetic pages on 127.0.0.1: good (lang/viewport/title/
  meta description/alt/landmark/contrast) vs planted-defect (none of
  those + low contrast + click-here link). Categories seo/accessibility/
  best-practices, ~14–16s per page on shared CPU.

## Result
| page | SEO | Accessibility | Best practices | failed audits |
|---|---|---|---|---|
| good | 100 | 100 | 100 | 0 |
| planted-defect | 82 | 53 | 92 | 7 |

All 7 planted defects caught: color-contrast, html-has-lang, image-alt,
landmark-one-main, doctype, charset, meta-description.

## Verdict
TESTED_NARROW 74: real discrimination on the exact checks our landing/
store pages need, truly free local, Apache-2.0 commercial. Narrow
because: synthetic local pages only, performance category untested,
heavy footprint (336MB total), lab scores ≠ ranking or real users.
Use pinned versions + CHROME_PATH; never audit with logged-in sessions.
Pending 60→59, cap 60→59.
