# librosa (audio analysis) — rank #51 overall

- **ID:** `librosa` · **Type:** Tool · **Status:** TESTED · **Score:** 74
- **Domains:** video-reverse-engineering, audio, reels · **Evidence:** VERIFIED · **Last verified:** 2026-12-23
- **What it solves:** Audio/speech analysis: onsets, tempo, RMS, spectrogram, pitch; speech rhythm of successful reels.
- **Official source:** https://github.com/librosa/librosa
- **License:** ISC (verified 2026-12-23; ~8.6k stars) · **Commercial rights:** Permissive license for code; analyzed media/captions keep owners rights, research only, never republish. · **Output rights:** Metadata you extract is factual; media belongs to its owners
- **License layers:** code=ISC (verified 2026-12-23; ~8.6k stars) · weights=UNKNOWN - verify before in-app/commercial use · data=UNKNOWN - verify before in-app/commercial use · audio=UNKNOWN - verify before in-app/commercial use · fonts=UNKNOWN - verify before in-app/commercial use · service=UNKNOWN - verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CLI, no quotas; site rate limits/ToS apply - keep request rate human-like
- **Platforms:** Linux (Python/binary) · **Hardware:** Python only, negligible for metadata/captions
- **Install:** pip install in isolated env, pinned version
- **Recommended for:** YouTube/Facebook tools research: titles, descriptions, captions excerpts token-cheap; competitor/trend metadata scans
- **Avoid when:** republishing downloaded media; bulk scraping against site ToS/rate limits; cookie extraction from user browser without explicit order
- **Known limitations:** none recorded
- **Alternatives:** primary=browser search/open (current for pages) · secondary=trafilatura (registered, articles) · offline=none
- **Fallback:** Fall back to browser search + page text; captions via site UI. · **Rollback:** Delete binary/venv; extracted JSON/text files remain.
- **Test results:** TESTED 2026-12-23 librosa 1.0.1 isolated: load+RMS+tempo on 5.5s wav 13.0s incl heavy import, RSS 262MB, rms_max 0.089. API break: librosa.beat.tempo moved to librosa.feature.tempo in 1.0. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** python3 -c "import librosa; y,sr=librosa.load(wav,sr=16000); librosa.feature.rms(y=y)"

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
