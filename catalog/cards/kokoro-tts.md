# Kokoro-82M — rank #103 overall

- **ID:** `kokoro-tts` · **Type:** AI Model · **Status:** TESTED · **Score:** 73
- **Domains:** voice-generation, audio, reels, ai-models · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** 82M TTS, 54 voices, 8 languages, CPU-friendly
- **Official source:** https://github.com/hexgrad/kokoro
- **License:** Apache-2.0 · **Commercial rights:** per license_layers · **Output rights:** yours (transcribed audio keeps its own rights)
- **License layers:** code=Apache-2.0 · weights=Apache-2.0 weights, commercial yes · data=UNKNOWN · audio=Apache-2.0 weights, commercial yes · fonts=UNKNOWN · service=local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (model downloads from Hugging Face)
- **Platforms:** Linux · **Hardware:** CPU ONNX quantized 92MB; synth RTF 0.5-0.9x measured under concurrent render load (floor, re-measure unloaded); RAM fine on 8GB
- **Install:** No install: pinned ONNX model+voice files from Hugging Face run on existing onnxruntime (tested 2026-12-25); kokoro-onnx wheel failed execution-risk check, deleted unrun
- **Recommended for:** local commercial English narration quality candidate for Curious Every Day after G2P route + human listening
- **Avoid when:** Arabic narration; production before human listening and unloaded RTF re-measure; shipping GPL espeak-ng frontend inside an app
- **Known limitations:** no Arabic, no German; RTF <1x under load - re-measure unloaded before production; manual G2P caused pronunciation error; production needs real G2P (espeak-ng GPL frontend = external tool only, never in-app); head/tail silence ~0.42/0.6s must be trimmed; human listening A/B vs Charon pending
- **Alternatives:** primary=chotu-tts TESTED 70 (fast draft voice, distilled from Kokoro) · secondary=phonon-31m-en UNDER_REVIEW (Apache-2.0, install gate blocked) / Charon free quota (not commercial-approved) · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-25-kokoro-phonon-voice.md (3 English hook sentences, Whisper-tiny check, head-to-head vs chotu-tts; human listening pending) · **Security:** REVIEWED narrow: Apache-2.0 code+weights, local ONNX data files only, no install executed · **Next review:** 2026-12-30
- **Last activity:** 2026-12-25 · **Example:** am_michael manual-IPA hook sentences -> 3.6-3.9s audio, -23.5..-24 LUFS, head silence 0.42s tail 0.54-0.67s (trim+loudnorm gates required)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
