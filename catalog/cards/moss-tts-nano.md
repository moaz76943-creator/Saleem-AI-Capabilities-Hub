# MOSS-TTS-Nano (OpenMOSS) — rank #162 overall

- **ID:** `moss-tts-nano` · **Type:** AI Model · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** arabic-voice, voice-generation, ai-models, reels · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** صوت متعدد اللغات صغير 0.1B (عربي/إنجليزي/ألماني ضمن 20 لغة) Apache-2.0 كوداً وأوزاناً، نسخة ONNX تعمل CPU بلا PyTorch؛ مرشح صوت عربي تجاري محلي بعد اختبار معزول وسماع بشري.
- **Official source:** https://github.com/OpenMOSS/MOSS-TTS-Nano
- **License:** Apache-2.0 code (LICENSE file read 2026-12-24) + Apache-2.0 weights (HF model card OpenMOSS-Team/MOSS-TTS-Nano-100M) · **Commercial rights:** allowed (Apache-2.0 code+weights); reference-voice rights separate: own/consented/synthetic only · **Output rights:** yours under Apache-2.0; cloned voice personality rights separate
- **License layers:** code=Apache-2.0 (LICENSE read 2026-12-24) · weights=Apache-2.0 (HF card) · data=UNKNOWN - training data rights undocumented; verify before in-app shipping · audio=reference voice rights separate · fonts=n/a · service=none local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, CPU ONNX · **Hardware:** CPU only claimed (4-core streaming; ONNX single-core M4 claimed); checkpoint 0.24GB; unmeasured here
- **Install:** NOT installed: isolated clone failed execution-risk check 2026-12-24 and was deleted unrun; test only in sandbox/approved route
- **Recommended for:** isolated Arabic sample test vs Audar/Habibi on same diacritized hook after sandbox approval
- **Avoid when:** production Reel before isolated test + human listening; cloning any real person without consent
- **Known limitations:** voice-cloning-centric workflow: built-in/default male voice unproven; only own/consented/synthetic reference; Arabic MSA pronunciation/tashkeel quality unmeasured; upstream publishes no listening/WER benchmark; pyproject pulls torch==2.7.0 for non-ONNX path - use ONNX path only; human listening verdict pending, no production use before it
- **Alternatives:** primary=audar-tts UNDER_REVIEW (Arabic-first, custom license) · secondary=habibi-tts UNDER_REVIEW (MSA checkpoint Apache-2.0) · offline=itself after download (ONNX)
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** benchmarks/RESULTS-2026-12-24-arabic-voice-moss.md (model_guard PASS on declared card 2026-12-24; synthesis NOT run - execution-risk block; no score, listening gate remains) · **Security:** UNDER_REVIEW: clone flagged by execution-risk check, deleted unrun; no code executed · **Next review:** 2026-12-31
- **Last activity:** UNKNOWN · **Example:** UNKNOWN until isolated test; upstream infer_onnx.py / moss-tts-nano CLI --backend onnx (documented)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
