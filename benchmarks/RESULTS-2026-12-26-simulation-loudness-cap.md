# Simulation cycle 2026-12-26 17:26 — far-off loudness cap

Question: what do I need for a million-view Reel? Capability 5 (measure/repair)
+ 3 (clean audible voice). Gap: critique passed a near-inaudible Reel uncapped.

- Before: honey-golden-v2 attenuated -16 dB = -30.54 LUFS scored 70, caps []
  (generic loudness defect + extra silence defects only), so simulate could
  rank it above a clean variant with several minor defects.
- Fix: `loudness_verdict` in scripts/reels_critique.py — deviation >1.5 LU
  from -14 keeps the existing defect; deviation >6 LU adds hard cap 40 via
  score_caps (reaches maker_gate/simulate). None stays no-audio's cap (20).
- After, same file: 70 -> 40, cap "loudness far from -14 LUFS". Clean -14.5
  passes, -17 defect-only, -6 capped. Locked by CritiqueLoudnessFarOff test.
- Limit: calibrated on one real Reel + planted attenuation; 6 LU is a spec
  judgement (viewer reaches for volume/exits), not audience data.

Simulation: simulate.py workers=2, 16 trials in 131.3s, best proxy 40 capped
by repeated scene — ffmpeg line stays primary, no production claim.

Pending resolved before any addition: deepfilternet UNDER_REVIEW ->
EXPERIMENTAL, unscored (5,288 stars, MIT/Apache-2.0 code, release 0.5.6
2023-08-31 dormant upstream, weights license UNKNOWN, numpy<2; ffmpeg afftdn
stays primary; excellent tool kept, not removed for non-use). Pending 33->32.

Live search github_stars simulation: rea-video 21,987 / PySceneDetect /
VideoPipe / claude-real-video / claude-video-vision / reelbench — all already
registered/documented, no addition. daily_top_tools: nothing exceptional
(known=11, documented_no_add=4, bad_keyword=2).
