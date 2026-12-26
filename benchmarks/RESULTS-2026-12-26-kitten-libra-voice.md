# RESULTS 2026-12-26 — Voice axis: Kitten-TTS 2 Nano + Libra-TTS (English commercial)

Incumbent: Kokoro-82M TESTED_NARROW 73 (factory-locked, 92MB int8 ONNX,
0.5-0.9x RT here, Apache-2.0 clean); challenger pocket-tts TESTED_NARROW 74
(CC-BY + NC-data taint note); chotu-tts TESTED 70; phonon-31m-en UNDER_REVIEW.

## Candidates found live (2026-12-26)
- Kitten-TTS 2 Pico/Nano/Mini (KittenML, 2026-11-13): Apache-2.0 models +
  voice packs + bundled G2P per official HF card (kitten-tts-2-nano read
  2026-12-26: 17M/lang, int8 ONNX 17.4MB/lang, 24kHz, English male voices
  Otis/Vincent/Max/Danny). Marketing claim: CPU ONNX, no PyTorch needed.
- Libra-TTS (Ekam, 2026-11-19): Apache-2.0, 0.3B distilled from
  Qwen3-TTS-1.7B, 16 langs incl. Arabic, 8 voices, 12 styles; ONNX fp32
  ~1.75GB total, vendor CPU 2.4x RT (Mac), independent CPU report 30-60s
  for one short sentence under load; training-data provenance unstated;
  single-developer repo, near-zero independent validation.
- Pocket TTS small English builds (1.9M/7M/18M, 2026-10): variant of
  already-tested pocket-tts, same CC-BY/taint chain — no new axis value.

## Isolated test: Kitten-TTS 2 Nano (venv, same 3 hook sentences prepared)
- Full `pip install kittenml` (0.9.9) FAILED here: package metadata hard-
  requires torch>=2.6 + torchaudio + transformers + diffusers + spacy +
  misaki + phonemizer...; torch wheel download broke (proxy) and pip hit
  Errno 28 on the 512MB /tmp. The "no PyTorch" claim does not hold for the
  official package route.
- Light route `--no-deps kittenml onnxruntime soundfile numpy
  huggingface_hub` + misaki/num2words/phonemizer/spacy: venv already
  393MB BEFORE torch/transformers; model files fetched (5 files, 6.3MB
  cache); synthesis then crashed in the English frontend:
  `frontend/english.py Fallback.__init__` unconditionally
  `import torch` + `transformers.BartForConditionalGeneration` for the
  OOV G2P fallback. English text-in therefore requires the full
  torch+transformers stack in kittenml 0.9.9 — measured, not marketing.
- No audio produced; no quality/RT/WPM numbers claimed. venv+model deleted.

## Head-to-head verdict (install/license axis, unified sample prepared)
- Size truth: Kitten Nano model 17.4MB but runnable English stack
  >393MB + torch/transformers (GB class) vs Kokoro 92MB ONNX already
  running in the factory vs Pocket 198MB int8 set already measured.
- License: Kitten Apache-2.0 clean on paper (= Kokoro, > Pocket CC-BY),
  but unreachable without the heavy stack; espeak asserted-off in code.
- Libra-TTS: documented no-add — 1.75GB fp32 ONNX + unstated data
  provenance + weak independent validation; no advantage over Kokoro/
  Pocket at ~19x Kokoro's size. Arabic claim noted, untested, not trusted
  for the paused Arabic track without a future isolated test.
- Kitten-TTS 2 family: REJECTED for factory use in current packaging
  (documented no-add, registry unchanged 305, pending cap untouched).
  Revisit only if KittenML ships a torch-free English frontend or a
  sherpa-onnx-class export; then retest same 3 sentences vs Kokoro.
- Factory voice unchanged: Kokoro locked; pocket-tts remains challenger.
Artifacts: goals/goal/hidden_files/reels-tools-research/2026-12-26-0044-voice/
(test_kitten.py; venv+hf deleted after test).
Sources: huggingface.co/KittenML/kitten-tts-2-nano (card read 2026-12-26),
github.com/KittenML/KittenTTS, kittenml 0.9.9 metadata + frontend source
(read locally), Libra-TTS card reports via search 2026-12-26.
