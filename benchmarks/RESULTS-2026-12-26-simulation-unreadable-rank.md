# RESULTS 2026-12-26 — simulation: unreadable render ranked 85

Capability served: (5) real measurement/repair — the simulation learner must
never mutate toward a variant whose render failed.

## Defect (measured, same sample before/after)
- Planted fake `ffmpeg` (sleep 5, exit 0, no output file): `simulate.trial`
  returned score **85** for a render that produced nothing.
- Root: `reels_critique.critique()` early return for unreadable/missing
  input had `score_proxy=0` but **no `score_caps`**, and
  `simulate.rank_score` = 100 − 15/defect with caps applied → 85, above a
  clean variant with 3 minor defects (55).
- Fix: early return now carries
  `score_caps=[{"reason":"unreadable or missing input","cap":0}]`, so every
  cap consumer (simulate rank, maker gate) hard-fails it.
- After: missing file rank **85 → 0**; clean-with-3-minor stays 55.
  Locked in `CritiqueMissingInput` test (cap + rank assertions).
- Limit: one planted failure class (missing/unreadable); a corrupt-but-
  probeable file still goes through the normal defect/cap path.

## Simulation round this cycle
- `simulate.py --rounds 1 --workers 2`: 16 trials, 51.8s total.
  Best proxy variant (motion+scene_change, hook_delay 1.5s, silence 0)
  rank 92.5, render 7.08s. Note honestly: hook_delay 0 twin was capped 40
  by repeated-shot on the 6s synthetic proxy (4–6s segment matches 2–4s
  layout) — proxy artifact, not a production hook claim. Current ffmpeg
  pipeline stays primary; accumulated results now 114 trials.

## Pending resolution (before any addition)
- `detekt` → EXPERIMENTAL, unscored. Connector audit only, no code
  executed: 7,152 stars, LICENSE Apache-2.0 blob `d227837`, HEAD
  `d8ea649` 2026-12-24 (renovate dependency updates), 159 open issues.
  No Java in this VM, so Kotlin analysis is unmeasured; Android Lint stays
  primary. Excellent tool kept, not removed for non-use. Retest with JDK:
  pinned CLI/Gradle plugin on synthetic Kotlin with known smells vs
  Android Lint (findings / false positives / runtime).
- UNDER_REVIEW 41 → 40, WIP cap 41 → 40. `audar-tts` still waits on the
  human-listening gate.

## Discovery
- `github_stars.py --domain simulation`: top all registered/documented
  (rea-video 21,921 / PySceneDetect / VideoPipe / claude-real-video /
  claude-video-vision / reelbench) — no addition.
- `daily_top_tools.py`: nothing exceptional (known=11,
  documented_no_add=4, duplicate=2, bad_keyword=2, unclear_license=1).
