# RESULTS 2026-12-26 — voice axis: ArboTTS Omar v3.1 REJECTED, NeuTTS Mini 1 documented no-add

Axis: English commercial voice (English-only order). Same 3 hook sentences as
Kokoro/Pocket/mesm/Kitten cycles. Isolated venv, no factory change.

## ArboTTS Omar v3.1 (ARBO-TEAM/arboTTS, MIT code, Apache-2.0 v3 weights)
- Male bilingual ID-EN VITS FP32 ONNX 60.57MB (63,516,051 B), 22.05kHz.
  SHA256 verified vs repo SHA256SUMS.txt (1eedc8ad…). Vendor bench (ID):
  UTMOS 3.241, WER 20.53%, RTF 0.033. Legacy v2 weights CC BY-NC-SA — trap noted.
- Install friction (measured): package `__init__` hard-imports torch (clone
  engine) — had to stub the package to import the synthesizer; runtime also
  needs scipy + phonemizer + espeakng-loader (GPL espeak seam). Isolated venv
  331MB before model, vs Kokoro 92MB running.
- Measured here: RT 3.3–3.6x (vendor 30x claim not reproduced on this CPU),
  head silence 0.044–0.046s, tail 0.064–0.109s, WPM erratic 203/133/161
  across the 3 sentences (speed control untested).
- Intelligibility (faster-whisper tiny, same gate as prior cycles): ALL 3
  garbled — s1 "Why does I swap on wall instead of sinking?", s2 "point pale
  floats, but our sinks. Why?", s3 "Your body is mostly one. If and your
  bones." Head-to-head: Kokoro s1 exact, Pocket near-exact all 3, mesm garbled.
  Arbo sits with mesm, below the factory bar; ID-accented English is the cause
  class (trained ID-EN code-switch, vendor ID WER already 20.5%).
- Verdict: REJECTED for English Reels, documented no-add. Registry unchanged.
  Not a Kokoro/Pocket replacement on any axis that matters (clarity, WPM
  stability, install weight); only smaller than Pocket (60 vs 198MB).

## NeuTTS Mini 1 (Neuphonic, 2026-12-22) — documented, no-add
- 53.8M params, 81MB Q8 GGUF, 9 languages, 22 voices (en male `oscar`),
  vendor #1 Open TTS Leaderboard en error 1.07%. Genuinely promising on paper.
- Blockers: weights gated on Hugging Face (account + terms + token — no
  accounts rule, untestable here) and NeuTTS Open License 1.1 = commercial
  only below US$1M annual revenue (conditional, not clean commercial like
  Kokoro Apache-2.0 / Pocket CC-BY-4.0). Revisit only if ungated or Saleem
  approves an HF account step; do not adopt on vendor numbers.
