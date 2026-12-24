# TransNetV2 (neural shot boundary detection) — rank #149 overall

- **ID:** `transnetv2` · **Type:** Tool · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** video-reverse-engineering, video, editing · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Deep shot-transition detection; F1 77.9 ClipShots / 96.2 BBC Planet Earth per original repo.
- **Official source:** https://github.com/soCzech/TransNetV2
- **License:** MIT (verified 2026-12-23; 1,099 stars; last commit 2021) · **Commercial rights:** Permissive license for code; analyzed media/captions keep owners rights, research only, never republish. · **Output rights:** Metadata you extract is factual; media belongs to its owners
- **License layers:** code=MIT (verified 2026-12-23; 1,099 stars; last commit 2021) · weights=UNKNOWN - verify before in-app/commercial use · data=UNKNOWN - verify before in-app/commercial use · audio=UNKNOWN - verify before in-app/commercial use · fonts=UNKNOWN - verify before in-app/commercial use · service=UNKNOWN - verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CLI, no quotas; site rate limits/ToS apply - keep request rate human-like
- **Platforms:** Linux (Python/binary) · **Hardware:** Python only, negligible for metadata/captions
- **Install:** pip install in isolated env, pinned version
- **Recommended for:** YouTube/Facebook tools research: titles, descriptions, captions excerpts token-cheap; competitor/trend metadata scans
- **Avoid when:** republishing downloaded media; bulk scraping against site ToS/rate limits; cookie extraction from user browser without explicit order
- **Known limitations:** stale since 2021; TensorFlow heavy on CPU; weights license verify exact file; STALE: last GitHub push 2023-12-04 (>12mo, verified API 2026-12-23), torch-heavy, untested; PySceneDetect preferred.
- **Alternatives:** primary=browser search/open (current for pages) · secondary=trafilatura (registered, articles) · offline=none
- **Fallback:** Fall back to browser search + page text; captions via site UI. · **Rollback:** Delete binary/venv; extracted JSON/text files remain.
- **Test results:** Not tested locally yet; original repo metrics documented. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2023-12-04 ⏳خاملة (لا تحديث >12 شهراً) · **Example:** yt-dlp --flat-playlist --dump-json "ytsearch8:<topic>"

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
