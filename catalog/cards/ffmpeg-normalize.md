# ffmpeg-normalize (EBU R128 loudness normalization) — rank #55 overall

- **ID:** `ffmpeg-normalize` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** reels, video, audio, editing · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-23
- **What it solves:** Python wrapper around ffmpeg loudnorm for batch EBU R128 normalization. 1,554 stars 2026-12-23. Relevant to -14 LUFS Reels target.
- **Official source:** https://github.com/slhck/ffmpeg-normalize
- **License:** MIT (LICENSE.md verified 2026-12-23) · **Commercial rights:** allowed (MIT) · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT (LICENSE.md verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** Python + ffmpeg; CPU-only; venv 20MB shared with pysubs2 in test
- **Install:** pip install ffmpeg-normalize==1.36.0 in isolated venv (tested)
- **Recommended for:** batch -14 LUFS normalization of Reels voiceover
- **Avoid when:** as substitute for listening QA
- **Known limitations:** linear mode can fall back to dynamic on extreme inputs (observed warning); speech LUFS/true-peak still needs listening check
- **Alternatives:** primary=ffmpeg loudnorm two-pass manual (registered ffmpeg) · secondary=ffmpeg dynaudnorm · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** TESTED narrow 2026-12-23: isolated venv, synthetic quiet sine normalized to target -14, measured input_i=-14.05 LUFS via ffmpeg loudnorm analysis. No score (synthetic tone, not speech). · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-20 · **Example:** ffmpeg-normalize voice.wav -t -14 -o voice_norm.wav

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
