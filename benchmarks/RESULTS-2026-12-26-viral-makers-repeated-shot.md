# RESULTS 2026-12-26 — viral-reels-makers: repeated shot passed critique at 85

Capability served: (4) meaning change every ~2s + (5) measured repair.
Question: what do I need for a million-view Reel? A maker that recycles
a shot must not pass the gate as if meaning kept changing.

## Gap (before)
- Clean sample: honey-golden-v2.mp4 (25.81s) critique score_proxy 85,
  semantic changes every ~1.5s, one defect (9 silences).
- Planted: 12–17s replaced by a copy of its own 2–7s (audio kept).
  Score 85 = clean. Every cut still counted as a semantic change, so
  dead-zone/semantic checks passed a Reel showing the same 5s twice.

## Fix
- `repeated_shot_verdict` in scripts/reels_critique.py: >=4 consecutive
  0.5s samples (2s) matching samples >=4s earlier at hash distance
  <=6, with real variation inside the segment (static scenes stay
  owned by freeze/dead-zone). Defect + hard cap 40, wired into
  critique score_caps. Calibration: clean longest matching run <3
  samples; planted run 10 samples at distance 0.

## After (same two files)
- Clean: 85 unchanged, repeated_shots [].
- Planted: 85 -> 40, detected exactly: 5.0s at 12.0s repeats 2.0s
  (plus a 2.0s sub-repeat listed, one defect only).
- Locked by test CritiqueRepeatedShot (repeat capped; clean and
  static pass).
- Limit: calibrated on one real Reel + planted copy; a deliberate
  loop-seam echo under 2s passes by design; near-duplicate shots
  re-rendered with different captions may exceed distance 6.

## Pending resolved before any addition
- openreel-video -> EXPERIMENTAL, unscored. Connector audit
  @23ae196 (2026-12-26): 6,869 stars, MIT LICENSE read, active same
  day; no execution — browser WebCodecs/WebGPU editor, no
  Chrome/Chromium on this machine, asset licenses UNKNOWN, AI layer
  BYOK optional. Arabic RTL and 1080x1920 export unmeasured. Excellent
  tools are not removed for non-use; retest in a real browser against
  the ffmpeg line on the same sample. UNDER_REVIEW 43 -> 42, cap 43 -> 42.
- audar-tts remains pending on a human-listening gate.

## Live search
- github_stars viral-reels-makers: top results already registered
  (MoneyPrinterTurbo/hyperframes/OpenMontage/video-shotcraft/
  rea-video) or documented no-add (hypit NOASSERTION face-swap,
  Pixelle-Video stale since 2026-06, brag/openmotion). Toonflow-app
  (MIT, 25,277 stars) documented no-add this cycle: AI short-drama
  platform with self-chosen (BYOK/paid) generation models and a
  people/drama focus against standing rules; no addition while the
  pending cap only decreases.
- daily_top_tools: nothing exceptional (known=11, documented_no_add=4).
- simulate.py 1 round, workers=2, 16 trials: best variant
  (motion+scene change, hook delay 1.5s, silence 0) proxy 92.5,
  render 9.16s — current ffmpeg line stays primary.
