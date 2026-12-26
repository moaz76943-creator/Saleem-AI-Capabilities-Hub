# Simulation cycle 2026-12-26 15:26 — black-segment hard cap

Capability served: 5 (retention measurement/repair) + 4 (scene meaning change).
Question: what do I need to make a million-view Reel? A gate that never
ranks a dead-screen variant above a clean one in simulation.

## Gap (measured before)
honey-golden-v2.mp4 (25.81s) critique score_proxy 85, one silence defect.
Same file with 3.0s of black spliced at 10s (audio untouched):
score 65, no score_caps, defects = freeze/static from 10s + silences.
Only a generic freeze defect, so simulate rank could place a
black-holed variant above a clean variant carrying several minor defects.

## Fix
`black_segment_verdict(means)` in scripts/reels_critique.py: run of >=4
samples (2s at 0.5s step) with mean <12 (first-frame black threshold)
= defect + hard cap 40 via score_caps (reaches maker_gate/simulate).
Opening black run stays owned by the first-frame cap 20; a brief 1s
fade-through-black passes. Wired into critique() as `black_segments`.

## After (same files)
- Black-spliced: 65 -> 40, cap "black segment", segment {from 10.0s, 3.0s} exact.
- Clean original: sample means min 24.7, verdict empty (85 unchanged).
- Locked by tests CritiqueBlackSegment (planted/clean/opening/fade).
- Limit: calibrated on one real Reel + planted splice; near-black
  dark scenes (mean 12-25) intentionally pass; white/uniform mid
  segments not covered by this verdict.

## Simulation
simulate.py 1 round workers=2: 16 trials in 48.5s, best proxy variant
(motion+scene_change, hook 0, silence 0) capped 40 by repeated-shot on
the synthetic proxy; current ffmpeg pipeline stays primary, no
production claim.

## Pending resolved before adding
changedetection-io -> EXPERIMENTAL unscored: connector audit only, no
code executed (36,662 stars, HEAD 6cda281 2026-12-25, Apache-2.0; SaaS
plan excluded, self-hosted only). Credential-holding polling service,
install/deps/network unmeasured; cron+trafilatura diff stays primary.
Excellent tool kept, not removed for non-use. UNDER_REVIEW 37 -> 36,
cap 37 -> 36. audar-tts stays on human-listening gate.

## Discovery
github_stars simulation: top registered/documented (rea-video 21,970 /
PySceneDetect / VideoPipe / claude-real-video / claude-video-vision /
reelbench-skills), no addition. daily_top_tools: nothing exceptional
(known=11, documented_no_add=4).
