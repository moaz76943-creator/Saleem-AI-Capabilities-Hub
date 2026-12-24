# Arabic commercial voice axis — 2026-12-24 21:14 (rotation return)

Gap unchanged: no commercially-approved Arabic Reel voice. Prior cycle
(20:14) registered MOSS-TTS-Nano UNDER_REVIEW; synthesis still unrun
(execution-risk block, ~1GB RAM free under parallel cycles — a 764MB fp32
ONNX bundle + runtime risks OOM for other work, so no install attempted).

## Live search, new candidates head-to-head (model_guard.py, reels use,
CPU-only, Arabic required; manifests in goal hidden_files
reels-tools-research/2026-12-24-2114-voice/manifests.json)
- **3arab-TTS-500M-v2-VoiceDesign FAIL guard** — 553M RF-DiT diffusion,
  Arabic-only, voice-design captions (no reference audio needed, male
  narration captions exist), 48kHz, SilentCipher watermark. Weights declare
  Apache-2.0, BUT training data is "publicly available Arabic content"
  incl. substantial religious/Quranic material with rights unstated —
  commercial not explicit at the data layer (same logic that rejected
  StyleTTS2-76M-Arabic). CPU diffusion speed unproven. Rejected until data
  provenance is documented; do not retest on badge alone.
- **KaniTTS-400m-ar FAIL guard** — HF badge says Apache-2.0, vendor's own
  guide (nineninesix.ai, 2026-08-10) corrects: KaniTTS weights are Liquid
  AI LFM 1.0, only Gepard 1.0 is Apache-2.0. Commercial terms unread =
  not explicit. Rejected/waitlist; Gepard has no Arabic checkpoint known.
- **mohamed40/arabic-f5-tts FAIL guard** — explicit Non-Commercial license
  despite 300h MSA claim. Rejected outright.
- **Tiny Voca family** (micro/tiny-voca-arabic, Lahgtna leads) — banned by
  owner rule; not evaluated. **Voxtral Mini 4B Arabic** is ASR not TTS,
  4.4B too heavy here; noted only.

## MOSS update (existing entry, no new slot)
Third-party INT8 ONNX quant (REALBITS/MOSS-TTS-Nano-100M-ONNX-int8):
~198MB LM vs 640MB fp32, claimed RTF 0.25 vs 0.35 (4-thread x86, vendor
claim, unmeasured here), Apache-2.0 inherited. Guard PASS on declared card.
Trust caveat: unofficial quantizer — verify hashes against upstream before
any run; official fp32 remains the reference. This shrinks the future
isolated test to ~240MB total incl. codec, feasible when RAM frees.

## Verdict
No candidate replaces MOSS/Audar/Habibi queue. Next voice step unchanged:
isolated MOSS synthesis of the same diacritized hook sample (int8 route
first), then human listening — pronunciation is a human gate, no score
before that. No registry change this cycle (rejections recorded here).

Sources read 2026-12-24: huggingface.co/ExclusiveMoviesOfficial/
3arab-TTS-500M-v2-VoiceDesign (mirror of sherif1313 source),
huggingface.co/nineninesix/kani-tts-400m-ar + nineninesix.ai KaniTTS-to-
Gepard guide, huggingface.co/mohamed40/arabic-f5-tts,
huggingface.co/REALBITS/MOSS-TTS-Nano-100M-ONNX-int8.
