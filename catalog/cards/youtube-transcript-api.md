# youtube-transcript-api (captions fetcher) — rank #55 overall

- **ID:** `youtube-transcript-api` · **Type:** Tool · **Status:** TESTED · **Score:** 80
- **Domains:** video-reverse-engineering, research, hooks · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** Fetches YouTube manual/auto captions with timestamps, no API key; hook/structure analysis excerpts only.
- **Official source:** https://github.com/jdepoix/youtube-transcript-api
- **License:** MIT (verified 2026-12-23; ~8.7k stars) · **Commercial rights:** Permissive license for code; analyzed media/captions keep owners rights, research only, never republish. · **Output rights:** Metadata you extract is factual; media belongs to its owners
- **License layers:** code=MIT (verified 2026-12-23; ~8.7k stars) · weights=UNKNOWN - verify before in-app/commercial use · data=UNKNOWN - verify before in-app/commercial use · audio=UNKNOWN - verify before in-app/commercial use · fonts=UNKNOWN - verify before in-app/commercial use · service=UNKNOWN - verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CLI, no quotas; site rate limits/ToS apply - keep request rate human-like
- **Platforms:** Linux (Python/binary) · **Hardware:** Python only, negligible for metadata/captions
- **Install:** pip install in isolated env, pinned version
- **Recommended for:** YouTube/Facebook tools research: titles, descriptions, captions excerpts token-cheap; competitor/trend metadata scans
- **Avoid when:** republishing downloaded media; bulk scraping against site ToS/rate limits; cookie extraction from user browser without explicit order
- **Known limitations:** YouTube may IP-block cloud hosts; only videos with caption tracks; undocumented endpoint; platform ToS applies
- **Alternatives:** primary=browser search/open (current for pages) · secondary=trafilatura (registered, articles) · offline=none
- **Fallback:** Fall back to browser search + page text; captions via site UI. · **Rollback:** Delete binary/venv; extracted JSON/text files remain.
- **Test results:** TESTED 2026-12-23 isolated: fetched 90 caption segments with timestamps from a TED-Ed video; excerpts only, no republication. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-03 · **Example:** yt-dlp --flat-playlist --dump-json "ytsearch8:<topic>"

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
