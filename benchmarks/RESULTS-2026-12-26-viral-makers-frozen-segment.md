# Frozen-segment hard cap — 2026-12-26 16:26 (viral-reels-makers)

Capability served: (4) scene meaning changes ~every 2s + (5) measured
retention repair. Question: what do I need to make a million-view Reel?
A held still photo mid-Reel is a predicted exit the gate must not pass.

## Gap (measured, same real file)
honey-golden-v2 (clean critique 85) with 3.0s of its own 10s frame held
(textured picture, audio untouched) scored **65 with no cap** — only the
generic freeze defect (-20). Black/white segment caps (15:26/15:44) do
not fire on a real picture, so simulate could rank a still-photo variant
above a clean one with several minor defects.

## Fix
`freeze_segment_verdict` in scripts/reels_critique.py: freezedetect
(start,duration) pairs (duration now parsed), freeze >=2.0s starting
>=0.5s = defect + hard cap 40 via score_caps (reaches maker_gate/
simulate). Freeze from ~0s stays owned by freeze-from-0 cap 20; holds
<2s (beat pause) pass.

## After (same files)
- Planted frozen 3s at 10s: 65 -> **40**, segment detected exactly
  (from 10.0s, length 3.0s).
- Clean honey-golden-v2: **85 unchanged**, no freeze segments/caps.
- Locked by test CritiqueFreezeSegment (cap, clean, opening, brief).

## Limits
Calibrated on one real Reel + planted freeze. Slow zooms/pans that
freezedetect (n=-60dB) treats as motion pass by design; a near-static
scene with tiny movement is not judged here (dead-zone/semantic own it).

## Simulation this cycle
simulate.py 1 round workers=2, 16 trials in 69.2s, best proxy variant
score 40 (capped by repeated-shot on the synthetic proxy) — current
ffmpeg pipeline stays primary, no production claim.

## Pending resolved before adding
miniflux -> EXPERIMENTAL unscored: live web audit only, no code executed
(10,074 stars, Apache-2.0, release 2.3.7 2026-12-24, Go + PostgreSQL;
hosted service paid, excluded; no PostgreSQL measured here; cron +
trafilatura stays primary). Excellent tool not removed for non-use.
Pending 35 -> 34, cap 36 -> 34 (archivebox history gap closed too).
audar-tts stays on human-listening gate.

## Discovery
github_stars viral-reels-makers top all registered/documented no-add
(MoneyPrinterTurbo 150,906 / hyperframes / OpenMontage / hypit
NOASSERTION face-swap / Pixelle-Video stale 2026-06 / video-shotcraft /
Toonflow-app documented / brag / rea-video / openmotion). daily_top_tools
no exceptional (known=11, documented_no_add=4). No addition.
