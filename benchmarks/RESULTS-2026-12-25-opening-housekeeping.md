# RESULTS 2026-12-25 opening housekeeping (hook/retention axis)

Live search: reels-analyzer (calibration already adopted 07:14),
shortform-analyzer (paid OpenAI key, rejected before), hook-analyzer
(rejected before), firstframe-audit skill (black/silence duplicate of
hook_check). No new tool adopted; cap 51/51 anyway.

Retention evidence applied instead (associations, not causes):
line-matched 47-Short curves — 31% of 4s survivors leave by 10s,
housekeeping lines (series counts, names, "in this video",
background, early comment ask) are the named cause; 235-Short study —
second line already useful in 27% of hits vs 14% average; 194
animated Shorts — top said 10-11 words in first 3s vs weak 8-9.

Gap: hook_text_defects saw line 1 only. A strong hook followed by
"In this video..." passed every gate.

Applied independently in templates/hook-2s/hook_check.py:
`opening_script_defects(sentences)` — housekeeping/early-CTA pattern
in any sentence starting <10s = defect (same lines late stay legal);
`words_by_3s_est` metric only (GOLDEN 150-165 WPM yields ~8 words/3s,
below the 10-11 study band — pace is factory-locked, made visible,
not gated). CLI: `--script script.txt`.

Head-to-head (same scripts, old line-1 gate vs new):
- Planted housekeeping line2 / series count / early CTA / greeting
  hook: old 0 defects 4/4 blind -> new FAIL 4/4 named with timestamp.
- Good honey script (estimated + real voice-times-v2 timings):
  0 defects both; words_by_3s_est 8.0 estimated, 9.4 real (speed
  0.88 take). Late CTA (>10s) legal, PASS.
Registry 304 unchanged, validate OK, golden 9 pass. Factory lock
unchanged. Limits: English patterns only; "value in line 2" itself
is not machine-judged — only its housekeeping opposite is gated.
