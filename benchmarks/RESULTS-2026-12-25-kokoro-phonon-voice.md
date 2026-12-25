# RESULTS 2026-12-25 — Voice axis: English commercial TTS (Reels English-only order 2026-12-24 23:02)

Incumbents: Charon free quota (~10/day, not commercial-approved), chotu-tts
TESTED_NARROW 70 (0.99MB distilled from Kokoro, 4.2x RT measured, -21.9 LUFS,
human listening pending), kokoro-tts UNDER_REVIEW unscored (never run here).

## Candidates found live (web, 2026-12-25)
- Phonon 31m-en (Gradium, released 2026-10-20): NEW to library. Official HF
  card read in full: weights+tokenizer+voices Apache-2.0 commercial, runtime
  MIT OR Apache-2.0, 64.5MB q8 GGUF, English 24kHz, ~100 voices, vendor Elo
  2098 vs Kokoro 2043 (vendor-run, not ours). License trap documented: every
  40m Phonon model is CC BY-NC 4.0 — only 31m-en is commercial. Install route
  ptts 0.10.1 wheel FAILED the execution-risk check here (deleted unrun, same
  gate that stopped uppercut-synth); no score, registered UNDER_REVIEW in the
  slot Kokoro's test freed. Next: isolated test via a route that passes the
  gate (Transformers route needs torch — heavy on this VM) + human listening.
- Chatterbox: MIT but retired research since 2026-08, outputs watermarked —
  documented no-add vs Kokoro/Phonon. Qwen3-TTS/VoxCPM2: Apache but GPU-class
  (0.6-2B), wrong weight class for this VM. XTTS/F5 weights NC — already out.

## Kokoro-82M isolated test (existing onnxruntime, no new install)
Route: onnx-community/Kokoro-82M-v1.0-ONNX model_quantized.onnx (92MB,
sha256 fbae9257...) + voices/am_michael.bin, manual IPA phonemes (no G2P
package passed the install gate this cycle — kokoro-onnx wheel also flagged
and deleted unrun), 3 English hook sentences, CPU under concurrent Reel
render load (nice 10), so timings are a floor not a ceiling.

| sentence | audio | synth | RTF | LUFS | head/tail silence | Whisper-tiny check |
|---|---|---|---|---|---|---|
| Why does ice float on water instead of sinking? | 3.80s | 7.99s | 0.5x | -24.0 | 0.42/0.67s | exact |
| Orange peel floats, but orange sinks. Why? | 3.62s | 4.10s | 0.9x | -23.5 | 0.41/0.58s | 1 word misheard (tiny ASR) |
| Your body is mostly water, even your bones. | 3.88s | 5.02s | 0.8x | -23.9 | 0.43/0.54s | "beddy" — my manual phoneme bɛdi was wrong, synthesis faithful |

Defects/gates: head silence ~0.42s + tail ~0.6s must be trimmed before mux
(hook dead-air rule); -24 LUFS needs loudnorm to -14; manual G2P is the
pronunciation defect source — production needs a real G2P (misaki/espeak-ng,
GPL frontend = external-tool use only, never shipped in app).

## Head-to-head vs chotu-tts (same voice family am_michael)
chotu: 4.2x RT, 0.99MB, -21.9 LUFS, distilled/tiny, expressiveness narrow.
Kokoro: ~0.8x RT under load (re-measure unloaded), 92MB quantized, full
54-voice model, vendor Elo 2043, Apache-2.0 code+weights+voices.
Verdict: neither replaces the other yet — chotu stays the fast draft voice,
Kokoro becomes the quality candidate pending (a) unloaded RTF re-measure,
(b) G2P route passing the install gate, (c) human listening A/B vs Charon.
No production adoption, no scheduling change this cycle.

## Registry
- kokoro-tts: UNDER_REVIEW -> TESTED_NARROW 73 (frees one pending slot).
- phonon-31m-en: added UNDER_REVIEW unscored in that slot (cap stays 59/59).
Evidence: goals/goal/hidden_files/reels-tools-research/2026-12-25-0144-voice/
(kokoro/test_kokoro.py, kokoro_s1..s3.wav + sha256 in run log).
Sources: huggingface.co/gradium/phonon-31m-en (card read 2026-12-25),
gradium.ai/phonon, voiceen.com commercial-license audit 2026-12-18,
micdrop.dev Dec-2026 open-TTS ranking.
