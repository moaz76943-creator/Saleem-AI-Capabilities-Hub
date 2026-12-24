# YouTube Agent Skill (11 skills + 6 local Python tools) — rank #64 overall

- **ID:** `youtube-agent-skill` · **Type:** Skill pack · **Status:** TESTED · **Score:** 76
- **Domains:** audience-analytics, hooks, reels-critique-repair, top-discovery, marketing · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** MIT skill pack: hook formulas/scoring, title+thumbnail pairing lint, retention CSV reader (hook leak/cliffs/slide), outlier ranking vs own-channel median, dead-air EDL, chapters, comments/plan/seo/shorts/audit prompts. Local stdlib Python, no API key, does not publish.
- **Official source:** https://github.com/Jakeschincariol/youtube-agent-skill
- **License:** MIT (verified 2026-12-23; 11,188 stars; original, 1 commit a2feb21; forks maverickmaltin/pedrambuilds are later variants) · **Commercial rights:** MIT allows commercial use with notice · **Output rights:** Metadata you extract is factual; media belongs to its owners
- **License layers:** code=MIT code; no weights/data/audio/fonts/service · weights=MIT code; no weights/data/audio/fonts/service · data=MIT code; no weights/data/audio/fonts/service · audio=MIT code; no weights/data/audio/fonts/service · fonts=MIT code; no weights/data/audio/fonts/service · service=MIT code; no weights/data/audio/fonts/service
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CLI, no quotas; site rate limits/ToS apply - keep request rate human-like
- **Platforms:** Linux (Python/binary) · **Hardware:** Python only, negligible for metadata/captions
- **Install:** git clone pinned commit, run scripts in place; do not blind-install skills globally
- **Recommended for:** outlier-vs-own-median ranking for topic research all platforms; retention leak/cliff/slide diagnosis when Studio/platform CSV exists; title+first-frame text duplication check (English; Arabic manual); comment triage + one-fix audit + capacity plan method
- **Avoid when:** Arabic hook scoring; predicting virality or guaranteeing channel growth; blind global install
- **Known limitations:** hookscore English-only, heuristic not predictor (author: barely separates own hits/misses); no publishing, no data fetching - needs our yt-dlp/Studio exports; chapters/seo/long-form parts YouTube-long only; single-commit repo, maintenance unproven
- **Alternatives:** primary=our reverse-engineering-teacher + curiosity_short_video_production + yt-dlp (registered) · secondary=trafilatura (registered, articles) · offline=none
- **Fallback:** Fall back to browser search + page text; captions via site UI. · **Rollback:** Delete binary/venv; extracted JSON/text files remain.
- **Test results:** TESTED 2026-12-23 on our samples: swipe correctly ranked 400k vs 31k median =12.90x outlier and ignored same views on big channel; retention CSV found 36% hook leak + cliffs + slide; title lint caught title/thumbnail word duplication (76/100 EN); deadair found 1.05s gap in Arabic SRT. FAIL: hookscore Arabic hooks scored 9/100 (specificity/brevity 0) - English-only heuristic; title lint falsely calls Arabic opening filler. · **Security:** REVIEWED_LOCAL_ONLY · **Next review:** 2026-12-30
- **Last activity:** 2026-09-16 · **Example:** python3 skills/yt-viral/swipe.py collected.json --min 2.0 ; python3 skills/yt-retention/retention.py retention.csv

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
