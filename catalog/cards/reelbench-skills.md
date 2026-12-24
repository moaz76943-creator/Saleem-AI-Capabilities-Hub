# reelbench-skills (video-shots/video-sync/video-scrub) — rank #137 overall

- **ID:** `reelbench-skills` · **Type:** Agent Skill · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** simulation, reels-critique-repair, video-reverse-engineering, quality-gates · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Shot-by-shot breakdown skills: ffmpeg-measured cuts/durations, shot size/camera/rhythm role, 15 quality gates, frame-difference motion curve (track.json), offline HTML report. No API keys; paid Reelbench Studio sponsor product excluded.
- **Official source:** https://github.com/eternityspring/reelbench-skills
- **License:** Apache-2.0 (GitHub LICENSE verified 2026-12-23; 1,299 stars signal only) · **Commercial rights:** allowed (BSD-2-Clause) incl. shipping in app with notice · **Output rights:** yours
- **License layers:** code=Apache-2.0 · weights=none (no model weights; session model judges) · data=UNKNOWN - demo media not reused · audio=none · fonts=UNKNOWN · service=local; paid studio excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU trivial: 5 synthetic 540x960 frames hashed in 203ms (2026-12-23 isolated venv)
- **Install:** git clone; read scripts/install.sh before running (symlinks into ~/.claude/skills or ~/.codex/skills); or copy skills/video-shots. Requires node>=18 + ffmpeg/ffprobe, no npm deps, no API keys (README 2026-12-23). NOT installed yet.
- **Recommended for:** قياس إيقاع اللقطات ومنحنى الحركة لمعايرة عتبة تغيّر المعنى كل ثانيتين
- **Avoid when:** نسخ محتوى محمي أو تجاوز حماية; اعتماد بلا محاكاة A/B مقابل أدواتنا
- **Known limitations:** مهارات Claude/Codex: الحكم البصري من جلسة النموذج، القياس ffmpeg فقط; منتج Reelbench Studio المدفوع للراعي مستبعد تماماً; عربية/RTL وكابشن غير مختبرة عندنا؛ مشروع صغير (21 commit)
- **Alternatives:** primary=reels-visual-critic · secondary=pyscenedetect · offline=scripts/reels_critique.py
- **Fallback:** Keep reels_critique.py + aHash semantic detector; candidate is optional. · **Rollback:** Remove symlinks/copied skill folder; production pipeline unchanged.
- **Test results:** Discovered 2026-12-23 via fixed github_stars simulation topics (video-analysis/shot-analysis/scene-detection). Source verified: Apache-2.0, no API keys, demo report 53 shots/3.83s avg/15 gates on author sample (their claim, not our test). Simulation A/B vs reels_critique/aHash on unified proxy before any score. · **Security:** Source/license documented 2026-12-23; audit install.sh and skill scripts before running (symlink install). · **Next review:** 2026-12-30
- **Last activity:** 2026-11-09 · **Example:** UNKNOWN - not tested yet

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
