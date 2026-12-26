# 2026-12-26 measurement/critique: audio integrity gate

External: eko/qc (MIT, Go, 2026-12-22, 7 stars) documented no-add — VMAF/ladder
streaming scope, Go toolchain absent, overlaps shortform-qc/video-qa-mcp wider;
its audio-QC list (DC offset, muted channels, phase, clipping) exposed a gap:
our final-mix gates measured loudness/segment jumps/YAMNet only.
Choky59/media-qc (2026-12-15) same overlap, documented no-add.

Applied independently: system-gate/audio_integrity_guard.py (ffmpeg decode +
numpy): DC>0.01, muted channel, imbalance>6dB, phase corr<0, mono fold<-6dB,
>=48 full-scale samples clipping.

Head-to-head same honey-golden-v4 audio, planted:
- base PASS (dc -0.00136 Kokoro bias, corr 1.0, fold 0.0)
- DC+0.05 FAIL dc 0.0486 — loudnorm input_i identical -14.45 (blind)
- R inverted FAIL corr -1.0 fold -240dB — LUFS/TP identical (blind; phone mono = silence)
- R muted FAIL — LUFS -17.46 only hints, no channel diagnosis
- hard clip x3 FAIL 95336 samples
Real honey v6/v7 PASS, 0 false positives. Registry unchanged 306.
