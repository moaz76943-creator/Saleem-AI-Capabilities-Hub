# Phoneme guard (Kokoro/espeak heteronym gate) — rank #38 overall

- **ID:** `phoneme-guard-check` · **Type:** Tool · **Status:** TESTED · **Score:** 80
- **Domains:** voice-generation, reels, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-25
- **What it solves:** بوابتنا: فحص فونيمات Kokoro قبل التوليد — كلمات heteronym بلا فونيمات مقصودة معلنة = عيب، وتصحيح الفونيمات الخاطئة لـ is_phonemes؛ رموز عملة ووحدات مختصرة عيب. ASR لا يمسك heteronym (نفس الإملاء).
- **Official source:** https://github.com/moaz76943-creator/Saleem-AI-Capabilities-Hub
- **License:** MIT (ours) · **Commercial rights:** MIT, commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python) · **Hardware:** CPU trivial
- **Install:** none - stdlib script in repo
- **Recommended for:** before every Kokoro synthesis in reel_factory: phonemize, gate, synthesize corrected phonemes
- **Avoid when:** as pronunciation proof for unlisted words; human listening still decisive
- **Known limitations:** 21 heteronyms listed; unlisted heteronyms/OOV science terms still pass silently - misaki unk-reporting remains the wider fix (wheel failed execution-risk check 2026-12-25, deleted unrun); correction replaces first wrong variant only; same heteronym twice with two meanings needs rewrite; espeak-ng GPL phonemizer is external tool only, never shipped in app
- **Alternatives:** primary=misaki Apache-2.0 G2P (documented no-add: wheel failed execution-risk check, deleted unrun) · secondary=manual phoneme proofreading (rejected: ASR-blind defect class) · offline=rewrite script avoiding heteronyms
- **Fallback:** rewrite the sentence without the heteronym/unit/currency token. · **Rollback:** Delete phoneme_guard.py; no state.
- **Test results:** benchmarks/RESULTS-2026-12-25-phoneme-guard.md: planted 8/8 caught vs old pipeline 0/8 (read/lead/close/bass/minute wrong variants, $5, kg, undeclared), clean honey script 6/6 PASS, corrected lead synthesizes 1.45s vs wrong 1.56s · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-25 · **Example:** check(text, phonemes, overrides={'lead':'lˈɛd'}) -> (defects, corrected_phonemes)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
