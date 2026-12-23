# Agent Handoff & Resume — rank #4 overall

- **ID:** `agent-handoff-resume` · **Type:** Agent Skill · **Status:** APPROVED · **Score:** 86
- **Domains:** shared, productivity, engineering, backup-recovery · **Evidence:** TESTED · **Last verified:** 2026-12-22
- **What it solves:** Compact resume file + validator for handoff between models/accounts/chats.
- **Official source:** skills/shared/agent-handoff-resume
- **License:** MIT · **Commercial rights:** allowed (MIT) · **Output rights:** yours
- **License layers:** code=MIT · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, MUSE, Antigravity, Claude, Gemini, Codex · **Hardware:** UNKNOWN - assume CPU-only until verified
- **Install:** scripts/install_skill.py agent-handoff-resume --platform <p> --apply
- **Recommended for:** session end; model switch
- **Avoid when:** storing secrets
- **Known limitations:** token estimate approximate
- **Alternatives:** primary=plain notes · secondary=UNKNOWN · offline=template alone
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** benchmarks/RESULTS-2026-12-22.md · **Security:** SECURITY_REVIEWED (own code) · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** python3 skills/shared/agent-handoff-resume/scripts/handoff_check.py RESUME.md (مجرّب: اختبارات good/bad/secret في tests/test_skills.py)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
