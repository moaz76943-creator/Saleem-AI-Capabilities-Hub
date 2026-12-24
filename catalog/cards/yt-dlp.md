# yt-dlp (video/audio metadata + captions downloader) — rank #56 overall

- **ID:** `yt-dlp` · **Type:** Tool · **Status:** TESTED · **Score:** 78
- **Domains:** research, video-reverse-engineering, video, hooks, simulation, top-discovery · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** Feature-rich CLI downloader/extractor for YouTube and 1000+ sites: metadata JSON, subtitles/captions, thumbnails, formats - the token-cheap research pipeline base (metadata/captions excerpts, no full downloads).
- **Official source:** https://github.com/yt-dlp/yt-dlp
- **License:** Unlicense / public domain (LICENSE verified 2026-12-23; 217,626 stars; updated 2026-12-23) · **Commercial rights:** Public domain code; downloaded media/captions keep their own copyright - research/fair-use only, never republish others content · **Output rights:** Metadata you extract is factual; media belongs to its owners
- **License layers:** code=Unlicense / public domain (LICENSE verified 2026-12-23; 217,626 stars; updated 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CLI, no quotas; site rate limits/ToS apply - keep request rate human-like
- **Platforms:** Linux (Python/binary) · **Hardware:** Python only, negligible for metadata/captions
- **Install:** pinned release binary or pip install yt-dlp==<version> in isolated env; update deliberately (extractors break as sites change)
- **Recommended for:** YouTube/Facebook tools research: titles, descriptions, captions excerpts token-cheap; competitor/trend metadata scans
- **Avoid when:** republishing downloaded media; bulk scraping against site ToS/rate limits; cookie extraction from user browser without explicit order
- **Known limitations:** extractor breakage as sites change; needs regular updates; downloading may violate site ToS - metadata/captions research use only; copyrighted media never republished
- **Alternatives:** primary=browser search/open (current for pages) · secondary=trafilatura (registered, articles) · offline=none
- **Fallback:** Fall back to browser search + page text; captions via site UI. · **Rollback:** Delete binary/venv; extracted JSON/text files remain.
- **Test results:** TESTED 2026-12-23: ytsearch8 Arabic topic metadata 8/8 with view_count+duration in 20.1s; top-view result off-topic = relevance filter mandatory. Metadata research only. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** yt-dlp --flat-playlist --dump-json "ytsearch8:<topic>"

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
