# WhisperX (word-level ASR timestamps) — rank #157 overall

- **ID:** `whisperx` · **Type:** Library · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** audio, reels, language, video-reverse-engineering, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Whisper ASR with forced-alignment word-level timestamps and optional diarization; candidate for Arabic caption sync QA.
- **Official source:** https://github.com/m-bain/whisperX
- **License:** BSD-2-Clause code (LICENSE verified 2026-12-22; 27,063 stars); Whisper/alignment model weights have separate licenses per model · **Commercial rights:** code allowed (BSD-2); verify each model weight license before commercial use · **Output rights:** yours (transcribed audio keeps its own rights)
- **License layers:** code=BSD-2-Clause code (LICENSE verified 2026-12-22; 27,063 stars); Whisper/alignment model weights have separate licenses per model · weights=Whisper/alignment weights per-model separate · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (model downloads from Hugging Face)
- **Platforms:** Linux · **Hardware:** PyTorch heavy; CPU-only speed/RAM unmeasured - main risk
- **Install:** UNKNOWN - pin audited version + model hashes in isolated venv; never run before weight-license check
- **Recommended for:** caption sync QA if Arabic alignment proves accurate
- **Avoid when:** replacing known-good caption timing without A/B
- **Known limitations:** torch dependency weight; Arabic forced-alignment quality unknown; model weight licenses separate; Resolved 2026-12-23: heavy torch duplicate of tested faster-whisper 72 + whisper-cpp; reversible if Arabic alignment A/B proves superiority
- **Alternatives:** primary=current edge-tts WordBoundary captions · secondary=stable-ts (unregistered) · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not tested this cycle (heavy torch stack). Next: small Arabic clip alignment A/B vs current WordBoundary captions, CPU time/RAM, Arabic alignment model license check. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** 2026-11-21 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
