# captions: fairforth-align TESTED_NARROW 78 — local-voice karaoke gap closed (2026-12-25)

## Gap (from 06:44 cycle)
Local voices (Kokoro/mesm/Pocket) give no word boundaries; proportional
timing was KILLED (voiced-time MAE 246ms, 31% within 100ms vs edge-tts
WordBoundary, kite 62 words). fairforth-align was documented no-add
(cap 59/59, wheel blocked). This cycle: isolated test, same sample.

## Candidate gates
- fairforth-align 0.2.0 (PyPI 2026-12-20), model Fairforth/align-20m-v2:
  Apache-2.0 code AND weights (27MB int8 ONNX, CPU, no torch); training
  LibriSpeech MFA times + FLEURS, both CC BY 4.0 per model card —
  commercial layer clean. Truly free, local, no account/key.
- Install isolated venv /tmp (201MB with onnxruntime+numpy+soundfile);
  model blob 26,984,917 bytes pinned by HF cache. Load 4.1s warm,
  align 0.8-1.9s per 4-6s segment, 2.69s for 25.8s honey voice.

## Head-to-head 1 — same 62-word kite ground truth as 06:44
Ground truth = edge-tts WordBoundary (itself coarse; treat as reference,
not human marks).
- fairforth word START: MAE 47ms, median 47ms, p90 69ms,
  58% within 50ms, **100% within 100ms**, max 99ms
- fairforth word END: MAE 62ms, 100% within 100ms, max 96ms
- killed proportional (same sample): MAE 246ms, 31% within 100ms
- All 6 segments: predicted word count = ground truth (62/62),
  punctuation kept on tokens. Vendor claim "66% edges within 20ms"
  NOT reproduced here (8% within 20ms vs WordBoundary reference) —
  do not quote vendor number; our measured 47ms MAE is the claim.

## Head-to-head 2 — real GOLDEN honey Kokoro voice (the actual gap)
voice-v2.wav (Kokoro, 71 words, 25.812s) + script.txt:
- 71/71 words, monotonic, sentence first-word starts vs known Kokoro
  segment boundaries: MAE 19ms (6-28ms, 10 sentences)
- Current captions-v2.ass proportional karaoke vs fairforth starts:
  MAE 77ms, median 50ms, p90 200ms, max 280ms, only 66% within 100ms;
  worst lags: wins? +280ms, slowly./lands. +240ms, spoon +230ms.
  I.e. the shipped karaoke highlight visibly trails the voice on
  sentence-final words; fairforth timing removes that class of defect.
- Word timings saved: goal hidden_files/reels-tools-research/
  2026-12-25-1114-captions/honey-fairforth-words.json (+ test scripts).

## Verdict
TESTED_NARROW 78, registered `fairforth-align`. Preferred word-timing
route for local-voice English Reels (Kokoro factory): align script to
final voice wav, build karaoke chunks from measured starts, break
chunks at sentence gaps (held-highlight gate unchanged). Does not
replace caption_guard (checks the ASS) or edge WordBoundary when edge
voice is used. Factory lock unchanged — adoption in reel_factory is a
production decision, this cycle only proves the tool.
Limits: English sample only (60-language claim untested; Arabic
untested and Arabic production paused); reference is WordBoundary not
human marks; 201MB venv vs 27MB model; HF anonymous download quota
warning seen — pin/cache model blob, never depend on live download
mid-render. Rollback: delete venv+cache, chunk-only captions remain.

## External leads documented, no-add (cap 55/55)
- voxalign 0.4.0 (Apache-2.0/MIT, xlsr-53-english Apache-2.0): Rust/
  Burn, GPU-first, far heavier model than 20M; no advantage measured
  or claimed over fairforth for our CPU factory. Documented only.
- Cohere Transcribe 2.0 Nano ONNX (Apache-2.0): 450M, 2.8GB repo —
  ASR+aligner, oversized for known-script timing. Rejected by size.
- wav2vec2-rs: immature Rust CTC aligner, needs own model plumbing;
  narrower than fairforth package. Documented only.
