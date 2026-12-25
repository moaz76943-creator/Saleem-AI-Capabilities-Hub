# captions: word-timing estimation killed + held-highlight gate (2026-12-25)

## Gap
English production now has local voices (Kokoro/mesm) with NO word
boundaries; only edge-tts gives WordBoundary. Question: can estimated
timing from known script + audio energy carry word-highlight karaoke?

## Head-to-head, same sample (kite-lift-en, 6 segments, 62 words)
Ground truth = edge-tts WordBoundary offsets. Challengers use only the
segment audio + script words (what a local voice gives us):
- plain char-proportional: MAE 326ms, median 207ms, 23% within 100ms
- plain syllable-proportional: MAE 321ms, 23% within 100ms
- voiced-time mapping (silence removed, -38dB spans): MAE 246ms,
  median 126ms, p90 515ms, 31% within 100ms, 74% within 200ms
- sentence-aware allocation: identical MAE 246ms (same math)
- chunk-start (3-word) error still MAE 225ms, max 1337ms
Verdict: estimation KILLED for word-highlight (visible lag/lead on most
words). Local-voice Reels need a true forced aligner or chunk-only
captions; never proportional karaoke. Test script kept in goal
hidden_files/reels-tools-research/2026-12-25-0644-captions/test_align.py.

## External candidate (documented, no-add: UNDER_REVIEW cap 59/59)
- fairforth-align 0.2.0 (PyPI 2026-12-20, Apache-2.0 code AND 27MB
  int8 model, CPU ONNX, no torch): known-transcript word timestamps,
  vendor-measured 66% of English word edges within 20ms (TIMIT sample,
  development scores), 79% LibriSpeech vs MFA. Exactly our gap and far
  lighter than whisperx (DEPRECATED heavy) / Qwen3-ForcedAligner-0.6B
  (Apache-2.0 but 1.84GB, 80ms bins) / nyra-forced-aligner (WavLM-large,
  GPU-recommended, license unverified). Wheel download failed the
  execution-risk check and was deleted unrun, so NO score and no
  adoption; next captions cycle: resolve one UNDER_REVIEW first, then
  register + isolated test vs the same 62-word ground truth above.
- faster-whisper word_timestamps: cached models incomplete locally
  (no model.bin), ASR timing also guesses the words; not retested.

## Applied gate: held highlight (caption_guard v2.1)
Real defect in latest Reels: chunk crosses a sentence pause, so one
word stays highlighted through silence (kite "wings" 1.59s). Measured
1018 highlight events in 14 real caption files: median 0.35s, p90
0.70s, p95 0.79s. New rule: highlight event >1.20s = defect
("stuck through pause; split chunk at sentence gap"), >0.90s warning.
Before/after: kite +2 named defects, swing-pump +3, straw-bend +3,
domino +0 (no false positive); planted held-highlight FAILs, planted
good PASSes. Production rule: chunking must break at sentence gaps
>0.5s even mid-3-words; guard now enforces it before burn-in.
Registry 292 validate OK, golden 9 pass.
