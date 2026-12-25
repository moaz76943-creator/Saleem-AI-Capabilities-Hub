# Simulation proxy fix — 2026-12-25 (domain: simulation)

Question of the cycle: what do I need to make a million-view Reel?
Capability 5 (measure retention/exit and repeat the winner) + 2 (hook
understood in 2s). The simulation lab is the measuring instrument; if it
cannot discriminate variants, every tool verdict from it is noise.

## Measured defect in the old proxy (34 accumulated trials)
- `scene_change` had **zero effect**: hue-shift pairs scored identically
  in every trial (best pair 55 = 55 with/without). The hue shift is
  invisible to ffmpeg scene detection and to the aHash semantic detector.
- Constant defects compressed the range: 220Hz tone at -18dB measured
  **-40.05 LUFS in every trial** (loudness defect always), plus the 6s
  proxy duration defect. Best possible score was 55; range 7.5–55.
- Hook text was Arabic; owner order 2026-12-24 is English-only Reels.

## Fix in scripts/simulate.py
- Real meaning change at 2s/4s (layout + colour swap drawboxes).
- Tone calibrated: 1000Hz sine, volume=7dB → **-14.05 LUFS** measured
  (silence variant -14.13), no clipping (peak ≈0.28).
- English hook "Why does oil float?" (DejaVu Sans Bold).
- Ranking score excludes the constant duration<25s proxy defect;
  critique output itself unchanged.

## Re-run: 16 variants, workers=4, 115.7s total
- Range **17.5–100**; best = motion+scene_change+hook@0+no silence = 100
  (only the excluded proxy-duration note remains), semantic changes
  detected at 2.0/3.5/5.0s, hook motion 18, LUFS -14.05.
- Mean score by variable (discrimination, was 0 for scene_change):
  scene_change True 81.2 vs False 40.0 (**+41.2**);
  motion 70.0 vs 51.2; silence 0s 68.1 vs 1s 53.1; hook delay 0 66.2 vs 1.5s 55.0.
- Every planted defect class is now visible: freeze, static hook,
  dead zone 0–6s, silence, too-few-semantic-changes.

Limit: synthetic proxy only — discrimination of the instrument, not
audience retention. Next: run the same grid shape on a real Reel's
first 6s before scheduling.
