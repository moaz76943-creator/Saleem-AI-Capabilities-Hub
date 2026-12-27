# Measurement/critique cycle 2026-12-27 07:14 — CRF45 soft-frame cap

Live search: eko/qc + VideoMetricsLab verdicts stand (documented);
QtVideoAnalyzer (MIT-0, GUI frame analyser) + CrypticSignal
video-quality-metrics (VMAF reference-metric) documented no-add —
wrong scope, duplicate of tested ffmpeg metrics, cap held.

Open gap from 2026-12-26 sample-rate cycle closed: CRF45 low-bitrate
video. Planted A/B same honey-golden-v2: clean 3.28Mbps scored 85;
CRF45 re-encode (0.26Mbps) also scored 85, zero caps — critique never
measured sharpness. Head-to-head detectors on same files:
blockdetect blind on this flat content (1.27 clean vs 2.21 CRF45,
defect line >40); raw bitrate floor unsafe (real v3-v7 = 1.31-1.73Mbps,
deliver_guard 1.5 floor would false-positive v3/v3c/v4); blurdetect
separates cleanly (median/soft-frac: clean 5.65/0.10, v6 5.52/0.00,
v7 5.54/0.00, CRF45 7.97/0.88).

Fix: `blur_verdict` + `blur_values` (fps=2, native res) in
scripts/reels_critique.py, frame_guard line (median >7 or >30% >7),
hard cap 40 via score_caps; blur_median/blur_soft_frac recorded.
After, same files: CRF45 85 -> 40 capped "soft/over-compressed
frames", clean stays 85. Locked by CritiqueBlurVerdict test.
Validate OK, registry 310 unchanged.

Limit: calibrated on honey family only; grain masks blur (known
frame_guard limit); adds one fps=2 decode to critique. Human/peer
eye still gates beauty.
