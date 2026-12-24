# Voice Guard Checker (ours) — rank #37 overall

- **ID:** `voice-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** arabic-voice, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: حارس صوت عربي مُرندر قبل المزج — قصّ/ذروة، مستوى، صمت رأس/ذيل، وقفة داخلية، DC، وسرعة كلمات مقابل النص
- **Official source:** templates/arabic-voice
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python stdlib) · **Hardware:** very light CPU
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل صوت مُرندر قبل مزجه وجدولته
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** اصطناعي فقط؛ النطق والتشكيل حكم سمع بشري أخير; wav 16/8-bit فقط; RMS وكيل لا LUFS حقيقي
- **Alternatives:** primary=tashkeel_gate.py (script) + human ear · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-voice-guard.md: 300 good 3 FP (generator tail overshoot, documented); 8 planted defect types 50/50 each · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/arabic-voice/voice_guard.py voice.wav --script "النص" -> JSON pass/defects/metrics (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
