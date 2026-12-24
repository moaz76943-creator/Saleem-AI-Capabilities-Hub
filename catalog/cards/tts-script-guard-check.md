# TTS Script Guard Checker (ours) — rank #40 overall

- **ID:** `tts-script-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** voice-generation, arabic-voice, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: حارس نص قبل توليد الصوت — أرقام/٪/لاتيني/روابط/إيموجي/تكرار/جملة بلا نَفَس قبل أي نموذج صوت
- **Official source:** templates/voice-generation
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python stdlib) · **Hardware:** very light CPU
- **Install:** none - stdlib script in repo
- **Recommended for:** فحص كل نص عربي قبل توليد الصوت
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** اصطناعي فقط؛ النطق والجمال سمع بشري أخير; يكمل tashkeel_gate ولا يغني عنه
- **Alternatives:** primary=tashkeel_gate.py (diacritics) · secondary=voice_guard.py (rendered WAV) · offline=manual script read-aloud
- **Fallback:** human frame scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-tts-script-guard.md: 300 clean 0 FP; 9 planted defect types 50/50 each · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/voice-generation/tts_script_guard.py script.txt -> JSON pass/defects/warnings (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
