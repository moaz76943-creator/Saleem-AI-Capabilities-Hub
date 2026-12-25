# Reels Visual Critic — rank #13 overall

- **ID:** `reels-visual-critic` · **Type:** Agent Skill · **Status:** APPROVED · **Score:** 84
- **Domains:** reels, video, shared, quality-gates, video-reverse-engineering, hooks, simulation, reels-critique-repair · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** Measured + viewer-perspective Reel critique: hook, static/fake motion, pacing.
- **Official source:** skills/reels/reels-visual-critic
- **License:** MIT · **Commercial rights:** allowed (MIT) · **Output rights:** yours
- **License layers:** code=MIT · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, MUSE, Antigravity, Claude, Gemini, Codex · **Hardware:** UNKNOWN - assume CPU-only until verified
- **Install:** scripts/install_skill.py reels-visual-critic --platform <p> --apply
- **Recommended for:** pre-approval Reel review
- **Avoid when:** guaranteeing views
- **Known limitations:** no music/beauty/pronunciation detection; synthetic-video test only so far; cut offset -0.5s fixed and retested 2026-12-23: known cut at 2.0s reported exactly 2.0 (benchmarks/RESULTS-2026-12-23-visual-critic-retest.md)
- **Alternatives:** primary=manual viewing checklist · secondary=UNKNOWN · offline=checklist in SKILL.md
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** benchmarks/RESULTS-2026-12-22.md; benchmarks/RESULTS-2026-12-25-segment-loudness.md: segment loudness jump gate (2 consecutive 2s windows beyond +-5dB vs median) planted -9dB/6s segment passes integrated -14.64 LUFS + TP -1.09 old-blind -> new FAIL 4 pairs -10.38..-7.43dB, 6 real Reels 0 false pairs · **Security:** SECURITY_REVIEWED (own code, read-only analyzer) · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** python3 skills/reels/reels-visual-critic/scripts/analyze_reel.py reel.mp4 (مجرّب: اختبار static-vs-moving في tests/test_skills.py)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
