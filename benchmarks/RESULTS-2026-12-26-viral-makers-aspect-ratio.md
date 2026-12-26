# Aspect-ratio verdict — 2026-12-26 (cycle 13:26, viral-reels-makers)

Capability served: (2) hook understood instantly + (5) real
measurement/repair (a 3:4 export is letterboxed/cropped in feed,
so the composed hook frame is not the frame shown).

Gap measured on honey-golden-v2 (1080x1920/30, score 85):
- 3:4 crop 1080x1440 scored 85 = clean original, caps []
  (cleared the 720x1280 floor and verticality; ratio unjudged —
  the open limit named in the 12:26 format-verdict benchmark).

Fix: aspect check in format_verdict() (scripts/reels_critique.py) —
vertical ratio deviating >3% from 9:16 is a defect with hard cap 40,
wired through defects + score_caps (maker_gate/simulate see it).
Landscape stays owned by not-vertical (no double cap).
After, same planted file: 1080x1440 -> 40 (aspect ratio cap);
1080x1900 (within 3%) passes. Locked by tests CritiqueFormatVerdict.

Limit: calibrated on one real Reel + planted crop; 3% tolerance is
a delivery-spec judgement, not audience data.

Pending resolved before adding: cogvideox-2b -> EXPERIMENTAL, no
score. Connector audit 2026-12-26, no execution: zai-org/CogVideo
13,435 stars, HEAD 7a1af71 2025-11-04 (readme-only), 2B weights
Apache-2.0, 5B custom license excluded; no GPU here (4 vCPU, 7GB)
vs ~4GB VRAM class, so render time/quality unmeasured and native
720x480 is not 9:16 delivery. Kept (excellent, not removed for
non-use); retest on real GPU A/B vs Wan successor, same hook sample.
UNDER_REVIEW 39 -> 38.

Live search github_stars viral-reels-makers: top results already
registered/documented no-add (MoneyPrinterTurbo 150,887 /
hyperframes / OpenMontage / hypit NOASSERTION face-swap /
Pixelle-Video stale 2026-06 / video-shotcraft / Toonflow-app
documented / brag / rea-video 21,951 / openmotion).
daily_top_tools: nothing exceptional (known=11, documented_no_add=4).

Simulation: 1 round workers=2, 16 trials, 76.9s; best variant
(motion+scene change, hook 0, silence 0) proxy score 40 — capped by
repeated-shot on the synthetic proxy, as in recent rounds; not a
production claim. Current ffmpeg line stays primary.
