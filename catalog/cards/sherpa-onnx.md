# sherpa-onnx (offline speech runtime) — rank #121 overall

- **ID:** `sherpa-onnx` · **Type:** Library · **Status:** TESTED · **Score:** 70
- **Domains:** audio, arabic-voice, reels, voice-generation, ai-models · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** Offline ASR/TTS/VAD/diarization/enhancement via onnxruntime, no internet. 16,822 stars 2026-12-23. Includes OfflineDiacritization API (Arabic suitability unmeasured). Each model weights license is a separate gate.
- **Official source:** https://github.com/k2-fsa/sherpa-onnx
- **License:** Apache-2.0 (LICENSE verified 2026-12-23); model weights separate per model · **Commercial rights:** code allowed (Apache-2.0); each model weights must be verified before commercial use · **Output rights:** yours (model license may restrict)
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-23); model weights separate per model · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU-only onnxruntime; venv 64MB measured import test; model sizes vary
- **Install:** pip pinned sherpa-onnx==2.0.4 isolated; download only license-verified models with checksums
- **Recommended for:** evaluate Arabic diacritization/ASR models offline
- **Avoid when:** any model whose weights license is unverified or non-commercial
- **Known limitations:** Arabic model quality unmeasured; model zoo licenses vary; 720 open issues 2026-12-23; weights not tested: Arabic model license/quality unproven; engine import only
- **Alternatives:** primary=whisper-cpp/faster-whisper (registered) · secondary=whisperx (registered) · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** 2026-12-24 isolated venv: pip install sherpa-onnx==2.0.4, import OK, OfflineTts/VoiceActivityDetector classes present; NO model downloaded/run - weights license+Arabic quality separate gate, not adopted as voice · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** offline Arabic ASR/VAD/diacritization candidates on CPU; Android embedding possible

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
