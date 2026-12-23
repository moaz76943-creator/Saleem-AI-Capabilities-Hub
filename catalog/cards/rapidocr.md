# RapidOCR (light OCR, ONNX) — rank #125 overall

- **ID:** `rapidocr` · **Type:** Tool · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** video-reverse-engineering, reels, quality-gates · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** PaddleOCR models via ONNX Runtime without PaddlePaddle; burned-caption/hook text extraction, Arabic model available.
- **Official source:** https://github.com/RapidAI/RapidOCR
- **License:** Apache-2.0 code and derived PaddleOCR weights (verified 2026-12-23) · **Commercial rights:** Permissive license for code; analyzed media/captions keep owners rights, research only, never republish. · **Output rights:** Metadata you extract is factual; media belongs to its owners
- **License layers:** code=Apache-2.0 code and derived PaddleOCR weights (verified 2026-12-23) · weights=UNKNOWN - verify before in-app/commercial use · data=UNKNOWN - verify before in-app/commercial use · audio=UNKNOWN - verify before in-app/commercial use · fonts=UNKNOWN - verify before in-app/commercial use · service=UNKNOWN - verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CLI, no quotas; site rate limits/ToS apply - keep request rate human-like
- **Platforms:** Linux (Python/binary) · **Hardware:** Python only, negligible for metadata/captions
- **Install:** pip install in isolated env, pinned version
- **Recommended for:** YouTube/Facebook tools research: titles, descriptions, captions excerpts token-cheap; competitor/trend metadata scans
- **Avoid when:** republishing downloaded media; bulk scraping against site ToS/rate limits; cookie extraction from user browser without explicit order
- **Known limitations:** Arabic needs extra model, RTL extra; default Chinese/English
- **Alternatives:** primary=browser search/open (current for pages) · secondary=trafilatura (registered, articles) · offline=none
- **Fallback:** Fall back to browser search + page text; captions via site UI. · **Rollback:** Delete binary/venv; extracted JSON/text files remain.
- **Test results:** TESTED 2026-12-23 rapidocr-onnxruntime 1.4.4 default model: Arabic hook text garbled (unreadable), English/digits partial; 11.3s incl load, RSS 628MB. Default model NOT usable for Arabic burned captions; Arabic model variant untested. Stays EXPERIMENTAL, demoted. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** yt-dlp --flat-playlist --dump-json "ytsearch8:<topic>"

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
