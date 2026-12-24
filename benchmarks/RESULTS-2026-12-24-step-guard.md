# Step guard — animation frame-rate honesty (2026-12-24, cycle animation)

Gap (capability 4, film-quality motion): a 30 fps container can carry
animation updating every 4-5 frames; freeze guards need >=0.3 s holds,
so 0.13 s holds pass while motion visibly steps. No existing guard
measured effective animation rate (rg duplicate/held/stepped over
templates: only motion_guard freeze-burst >=0.3 s).

Method: templates/animation/step_guard.py (stdlib+ffmpeg, MIT). Samples
54x96 gray at native fps (cap 30), thresholds relative to clip motion
scale p95 (held <=20% p95, jump >=60% p95). Defect: median hold >=3
frames (effective <=7.5 fps), >=8 hold-jump cycles, >=40% coverage.
Warning at median hold 2 (10 fps). On-twos (15 fps) and static pass.

Measured:
- Synthetic diff series: 60 clean (smooth / on-twos / static /
  smooth+pause) 0 false positives; 60 planted (hold 3/4/5 + jump)
  all detected. Easing sinusoid velocity series: pass.
- Real ffmpeg clips: gradients smooth pass, gradients fps=6 duplicated
  to 30 DEFECT (20 cycles, 56% coverage, median hold 4, effective
  6.0 fps), fps=15->30 pass, static pass; testsrc2 smooth pass,
  testsrc2 fps=5->30 DEFECT (29 cycles, 97%, hold 5, effective 5.0).
- Two generator/threshold failures corrected before judging: absolute
  jump threshold 2.0 missed subtle-motion stepped clip (jump diff
  0.08) -> relative thresholds; drawbox without per-frame eval made a
  static clip (all diffs 0) -> testsrc2 source.

Limit: global diffs only; small smooth element over static background
can hide stepping; deliberate stop-motion flagged by design; synthetic
+ lavfi evidence, calibrate on a real Reel before scheduling use.
Registry: step-guard-check TESTED 80.

Pending resolution same cycle: mcp-registry TESTED_NARROW 64 — official
API search=video (limit 5) returned only paid x402 remote MCPs incl.
deprecated duplicates; discovery source only behind active+isLatest+
free/local filter, github_stars stays primary. changedetection.io
isolated pip install stalled 10 min at 15MB (network) and was killed;
stays UNDER_REVIEW, no score, no removal. Pending 61->60.
