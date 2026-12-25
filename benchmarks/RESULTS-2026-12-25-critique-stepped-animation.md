# RESULTS 2026-12-25 — critique stepped-animation gate (قياس/نقد)

Axis: measurement/critique. Live search first: github_stars measurement
top-5 all already registered/documented (rea-video, VideoPipe,
claude-real-video, claude-video-vision, reelbench-skills) — no new
candidate; YouTube metadata for duplicate-frame/judder detection returned
only A/V-sync test patterns, no tool. No addition (pending cap untouched).

Gap found in our own gate instead: `templates/animation/step_guard.py`
(2026-12-24) measures stepped animation standalone, but
`scripts/reels_critique.py` never called it. Freeze detection needs
>=1.5s holds and hook/semantic sampling is 0.5s, so a frame-duplicated
render passes every critique check.

## Head-to-head, same sample (planted, 540x960, 6s, 30fps container)
- smooth gradients clip: critique 55, defects duration/dead-zone/loudness.
- same clip re-rendered fps=6 -> fps=30 (effective 6fps): critique 55,
  identical defect list — blind. step_guard alone: defect, 25 cycles,
  median hold 4, coverage 69.8%, effective 6.0fps.

## Fix applied
Ported step_guard's pure verdict into reels_critique
(`stepped_from_diffs` + `stepped_animation` sampler 54x96 gray, fps
capped 30): defect at >=8 cycles, >=40% coverage, median hold >=3
(effective <=7.5fps), plus hard score cap 40 (flows into maker_gate and
simulate via score_caps). Animation on twos and static scenes pass.

## After, same sample
- smooth: 55, no stepped defect (unchanged).
- stepped: 40, cap "stepped animation", defect with cycles/coverage.
- Real Reel control honey-golden-v2.mp4: critique 85, no stepped defect
  (11 cycles, coverage 25.5%, median hold 6 — borderline documented:
  2.5D holds exist but under the 40% coverage line; if a future GOLDEN
  render crosses 40% it will be flagged, which is the intent).
- Locked by tests.test_skills.CritiqueSteppedAnimation; full suite
  50 tests OK.

Limit: global frame diffs only; a small smooth element over a held
background can hide stepping (step_guard's documented limit, unchanged).
Kill criterion: false defect on a «الصور»-approved >80 zero-defect Reel
-> narrow coverage/hold thresholds, never delete the check.
