# Piper (piper1-gpl) — rank #128 overall

- **ID:** `piper-tts` · **Type:** AI Model · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** voice-generation, audio, reels, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Fast local neural TTS, ONNX CPU, many voices
- **Official source:** https://github.com/OHF-Voice/piper1-gpl
- **License:** GPL-3.0 engine · **Commercial rights:** per license_layers · **Output rights:** yours (transcribed audio keeps its own rights)
- **License layers:** code=GPL-3.0 engine · weights=per-voice MODEL_CARD; commercial UNKNOWN until checked per voice · data=UNKNOWN · audio=per-voice MODEL_CARD; commercial UNKNOWN until checked per voice · fonts=UNKNOWN · service=local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (model downloads from Hugging Face)
- **Platforms:** Linux · **Hardware:** PyTorch/F5 DiT ~336M params, checkpoint ~1.3GB class; CPU-only speed/RAM unmeasured - main risk on 4vCPU/8GB
- **Install:** UNKNOWN - audit package scripts/deps, pin version + MSA checkpoint hash, isolated venv; never Unified/SAU/UAE weights for monetized work
- **Recommended for:** local Arabic TTS candidate trial (MSA specialized checkpoint only)
- **Avoid when:** monetized output from Unified/SAU/UAE CC-BY-NC-SA weights; cloning any voice without documented consent; replacing approved voice without human listening A/B
- **Known limitations:** GPL engine: external only, never embed closed app; per-voice dataset licenses vary
- **Alternatives:** primary=current approved Arabic voice (edge-tts Hamed / Gemini Charon free quota) · secondary=audar-tts (UNDER_REVIEW) · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not run locally yet; UNDER_REVIEW unscored · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
