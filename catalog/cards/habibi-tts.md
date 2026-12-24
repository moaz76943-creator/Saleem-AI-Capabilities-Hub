# Habibi-TTS (Arabic dialectal TTS, MSA specialized model) — rank #112 overall

- **ID:** `habibi-tts` · **Type:** Model · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** audio, reels, language-learning, voice-generation, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** F5-TTS-based Arabic speech synthesis with dialect IDs (MSA/EGY/LEV etc.) and reference-prompt voice conditioning; candidate local Arabic voice when cloud TTS fails.
- **Official source:** https://github.com/SWivid/Habibi-TTS
- **License:** MIT code (LICENSE verified 2026-12-23; 404 stars); specialized ALG/EGY/IRQ/MAR/MSA model weights Apache-2.0 per official README/PyPI; Unified/SAU/UAE weights CC-BY-NC-SA-4.0 (non-commercial, excluded) · **Commercial rights:** MSA specialized weights Apache-2.0 per official README - re-verify exact checkpoint card + hash before any commercial/monetized use; Unified model NOT commercial · **Output rights:** yours (transcribed audio keeps its own rights)
- **License layers:** code=MIT code (LICENSE verified 2026-12-23; 404 stars); specialized ALG/EGY/IRQ/MAR/MSA model weights Apache-2.0 per official README/PyPI; Unified/SAU/UAE weights CC-BY-NC-SA-4.0 (non-commercial, excluded) · weights=Apache-2.0 specialized MSA/EGY/ALG/IRQ/MAR only; Unified/SAU/UAE CC-BY-NC-SA excluded · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=reference voice must be own/consented/licensed · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (model downloads from Hugging Face)
- **Platforms:** Linux · **Hardware:** PyTorch/F5 DiT ~336M params, checkpoint ~1.3GB class; CPU-only speed/RAM unmeasured - main risk on 4vCPU/8GB
- **Install:** UNKNOWN - audit package scripts/deps, pin version + MSA checkpoint hash, isolated venv; never Unified/SAU/UAE weights for monetized work
- **Recommended for:** local Arabic TTS candidate trial (MSA specialized checkpoint only)
- **Avoid when:** monetized output from Unified/SAU/UAE CC-BY-NC-SA weights; cloning any voice without documented consent; replacing approved voice without human listening A/B
- **Known limitations:** zero-shot reference conditioning = voice-cloning risk: only own/consented/licensed reference voices, never clone others; CPU-only latency unknown; dialect/MSA pronunciation and diacritic accuracy unproven locally; license split per checkpoint - wrong checkpoint breaks commercial gate
- **Alternatives:** primary=current approved Arabic voice (edge-tts Hamed / Gemini Charon free quota) · secondary=audar-tts (UNDER_REVIEW) · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not tested this cycle (heavy torch stack, no unaudited install). Next: isolated MSA-specialized run on one diacritized Arabic sentence vs current voice, CPU time/RAM, human pronunciation/tashkeel judgment before any score. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
