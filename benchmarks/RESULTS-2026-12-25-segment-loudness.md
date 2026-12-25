# Segment loudness jump gate — 2026-12-25 18:14 cycle (measurement/critique)

Live search head-to-head vs registered stack (video-qa-mcp 79,
shortform-qc 78, takecheck 74, frame-guard 80, deliver-guard 80,
yamnet-music-guard 80, reels_critique). New leads documented, not
added (cap 52/52, resolve-before-add):
- bjskbl-cyber/shorts-qc 0.1.1 (MIT, stdlib+ffmpeg, PyPI): wheel
  failed execution-risk check, deleted unrun; checks overlap
  deliver_guard + shortform-qc (canvas/pix_fmt/loudness/silence/
  black/frozen/subtitle timing). Documented no-add.
- rhinorescuejason-cpu/video-qc-mcp (MIT, zero-dep Node, already
  documented 2026-12-24): integrated loudness + dead air + safe-zone
  proof overlay; caption_guard already gates MarginV/line-width.
  Documented no-add.
- cedrinoalessio-jpg/video-spec-check (MIT, 0 stars): spec-only
  subset of deliver_guard. moonj74-glitch/qc-gate: no license.
  liu1332833534-ship-it/cutline-qc (MIT): flashes/audio jumps at
  cuts overlap splice_guard/shot guards. All documented no-add.
- YouTube metadata (qlHYgcOini0, _duzlVpHbY0, 9-iSl83dF34, ...):
  upscaler/editor listicles, no measurement candidate.

## Applied independently: segment loudness jump gate in reels_critique
Gap: critique measured integrated LUFS + true peak only. One
sentence/scene take far below/above the rest (mixed TTS takes, one
gain error) passes both while the viewer hears a quiet/loud segment.
Gate (`segment_loudness_jumps`, stdlib+ffmpeg): RMS in 2s windows
(1s hop), reference = median of clearly-voiced windows, evaluate
every non-silence window (voiced-only evaluation would exclude the
quiet segment itself — its voiced fraction collapses; measured trap),
defect = 2 consecutive windows both beyond +-5 dB same side.
Calibration, 6 real Reels (honey v1/v2, honey-ref v4, balloon/
brain-freeze/intensive loudnorm): worst single-window deviation
-4.86 dB, sustained pairs 0/6 (no false fire).
Head-to-head planted on honey-golden-v2 (clean: -14.48 LUFS,
TP -1.93):
- -9 dB segment 10-16s + 0.5 dB compensation: integrated -14.64
  LUFS and TP -1.09 both PASS old critique loudness; new gate FAIL
  with 4 jump pairs, deviation -10.38..-7.43 dB at t=10-13s.
- +6 dB segment 16-22s: new gate jump at 16s (+5.93/+6.49 dB);
  true peak also catches this direction (+2.26 dBTP).
- Clean original + intensive-reel-b: no jumps.
Locked by `CritiqueSegmentLoudnessJump` in tests/test_skills.py
(synthetic clean pass / quiet-segment fail). Registry unchanged
(303, cap 52/52), reels-visual-critic stays TESTED 84 with the new
gate in its test evidence; validate OK.
