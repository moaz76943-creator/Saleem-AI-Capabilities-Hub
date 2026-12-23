# Language Data Audit — rank #3 overall

- **ID:** `language-data-audit` · **Type:** Agent Skill · **Status:** APPROVED · **Score:** 88
- **Domains:** language-learning, applications, images, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-22
- **What it solves:** Read-only audit of language datasets and image/translation links, hash-proven unchanged.
- **Official source:** skills/language-learning/language-data-audit
- **License:** MIT · **Commercial rights:** allowed (MIT) · **Output rights:** yours
- **License layers:** code=MIT · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, MUSE, Antigravity, Claude, Gemini, Codex · **Hardware:** UNKNOWN - assume CPU-only until verified
- **Install:** scripts/install_skill.py language-data-audit --platform <p> --apply
- **Recommended for:** pre-import/merge checks
- **Avoid when:** auto-fixing data
- **Known limitations:** does not judge translation meaning
- **Alternatives:** primary=manual sampling · secondary=UNKNOWN · offline=itself (fully offline)
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** benchmarks/RESULTS-2026-12-22.md · **Security:** SECURITY_REVIEWED (own code, read-only) · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** python3 skills/language-learning/language-data-audit/scripts/audit_language_data.py data.json --images-dir images (مجرّب: اختبارات seeded-errors في tests/test_skills.py)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
