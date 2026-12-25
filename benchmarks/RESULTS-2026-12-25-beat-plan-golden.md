# RESULTS 2026-12-25 — templates axis: beat_plan GOLDEN profile

## Live search note
Web search result this cycle did not pass the safety check, so nothing from
it was fetched, installed, or acted on. YouTube metadata search returned
generic listicles only. Cycle completed by other means: auditing our own
ready template against the locked GOLDEN spec.

## Defect found (measured, same 6 plans head-to-head)
`templates/ready-templates/beat_plan.py` still encoded the pre-GOLDEN format
(25-40s, beat <=4s, >=6 image + >=2 animated-drawing, caption 2-3 words,
hook must be a question):
- good GOLDEN plan (28s, 12 shots 2.33s, image-only, caption 2w): old FAIL
  ("animated-drawing beats 0 < 2") — the template rejected the locked format.
- same plan with 2 drawing beats (banned flat/programmatic): old PASS.
- declarative English hook: old FAIL (hook-text gate v2 allows declarative).
Old wrong 3/6.

## Fix
Added opt-in `"profile": "golden"` to beat_plan.py; legacy profile unchanged
(legacy skeleton still PASS). Golden rules from the lock: total 27.0-29.5s,
11-13 shots, each 1.8-2.5s, drawing beats banned, >=10 image beats, caption
<=2 words/event, hook <=9 words English (question or declarative).
New: 6/6 (good + declarative PASS; 38s, 8x3.5s, drawing, caption-3w FAIL).
Evidence: hidden_files/reels-tools-research/2026-12-25-1944-templates/.
Library validate OK (303), golden tests 9 pass. Registry unchanged.
