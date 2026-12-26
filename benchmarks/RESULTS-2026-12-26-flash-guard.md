# Flash-rate gate (BT.1702) + short-term loudness kill — 2026-12-26 17:44 cycle (measurement/critique)

Live search: PanomaAI/apps `@panoma/video-review` docs (read at source,
github.com/panomaai/apps video/docs/review.md), MotionForge QA skill,
claude-yeux-oreilles, oratis/video-review-skill. All documented no-add:
whole-app/skill overlap with our wider guard suite (black/frozen/cuts/
density/first-frame/contrast/OCR/ASR-WER already gated), no candidate
beats the registered stack head-to-head. Two Panoma rules tested as
lessons instead:

## Lesson killed by measurement: audio.shortterm (AES TD1004)
Rule: fail when max short-term (3s) loudness exceeds integrated +5 LU.
At our spec (-14 LUFS, true peak <=-1 dBTP) it cannot fire: real honey
v1/v2/v3/v6/v7 maxS-I = +0.7..+1.0 LU, maxM-I = +2.8..+3.9 LU; planted
dense pink-noise blast (0.8s, limiter ceiling -1.4 dBTP) reached only
maxM -11.8 / maxS -13.8 at I -14.9 — the TP ceiling physically caps
momentary loudness near -11 LUFS, so S > I+5 (-9) is unreachable
without already failing true-peak. Documented reject, no gate built.

## Gap applied: system-gate/flash_guard.py (BT.1702 / WCAG 2.3.1)
No flash-rate check existed. Planted 4Hz sinusoidal brightness pulse
(luma swing +-14, zero cuts): flicker_guard PASS (sign flips ~27% <
40% threshold), black_segment PASS, shot_list PASS on cuts (scdet
silent at this amplitude) — a photosensitive-flash defect passed the
whole suite. Guard: one decode 54x96 gray, caption band excluded,
zigzag extrema at 18-luma swing (~0.09 relative luminance, just under
the 0.10 rule), flash = non-overlapping opposing swing pair with
darker level <200 luma, defect = >3 flashes in any 1.0s.
Head-to-head same samples: pulse4hz-tiny old PASS -> new FAIL
(4 flashes/1s @0.933s); pulse3hz-small FAIL (4/1s boundary);
pulse0.5hz PASS (worst 1); square-wave dark/bright transitions 4/s
(=2 flashes/s) PASS worst 3 boundary; real honey v2/v6/v7 PASS
worst_1s 1-2, 0 false positives; missing file fails closed.
Limit: mean-luma only — a <25%-area local flash or saturated-red
flash (BT.1702 red rule) is not seen; flicker_guard blocks cover the
local periodic case. Registry unchanged (309).
