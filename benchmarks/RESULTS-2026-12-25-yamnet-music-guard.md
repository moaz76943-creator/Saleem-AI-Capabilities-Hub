# RESULTS 2026-12-25 — YAMNet zero-music guard (measurement/critique axis)

Gap: «zero music» was a red line with no measured detector — every guard
(frame/hook/splice/shortform-qc/takecheck) is blind to a music bed.

Candidate: Google YAMNet (Apache-2.0) ONNX raw-waveform export
`audiomagic/yamnet-onnx` (mel frontend baked in, 16kHz mono in, 521 AudioSet
scores out), yamnet.onnx 16,093,355 bytes
sha256 d3835ffbbd4a1bb3e777f0ca217b5007907f5171dd5d17c4236b95b2af8f908e.
Runs on existing onnxruntime 1.32 (~/workspace/tools/pylibs), CPU, ~0.5s/patch-set.
PANNs CNN14 documented no-add: 323MB ONNX (20x), CC-BY-4.0 weights, embedding
export lacks classifier head; inaSpeechSegmenter heavier TF stack.

Head-to-head, same planted set (Music class idx 132, 0.96s patches hop 0.48s):
- honey-golden-v2 voice+Foley (clean): mean 0.000 max 0.017, Speech 0.988
- synth chord-arpeggio music bed (defect): mean 0.905 max 0.996, frac>0.3 0.96
- voice + music bed -15dB (defect): mean 0.061 max 0.224
- voice + music bed -25dB (defect): mean 0.019 max 0.107
- dings-only clean SFX: mean 0.006 max 0.022
- silence: 0.000
Old state (no detector): 0/3 defects caught. New gate FAIL if max>0.08 or
mean>0.03: 3/3 defects caught incl. buried -25dB bed; clean margin 3.3x+.

Real-file check (music_guard.py, exit codes verified): PASS honey-golden-v1
(max 0.024), ant-strength-v1 (0.002), apple-browning-v1 (0.002),
bat-echolocation-v1 (0.006), brain-freeze-v1 (0.001).

Verdict: yamnet-music-guard TESTED_NARROW 80 — complementary final gate for
the zero-music red line, not a quality score. Limits: synthetic bed only so
far (real recorded music untested — no music files kept by policy; bed at
-35dB likely passes, inaudible anyway); tonal Foley near threshold needs
human ear; scores uncalibrated across classes (Music class only used).
Gate script + test: goals/goal/hidden_files/reels-tools-research/2026-12-25-1314-measure/
(music_guard.py, test_yamnet.py, model not committed to library).
