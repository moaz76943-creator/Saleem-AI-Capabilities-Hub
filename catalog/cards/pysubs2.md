# pysubs2 (subtitle file editing, ASS karaoke) — rank #50 overall

- **ID:** `pysubs2` · **Type:** Library · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** reels, video, editing · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-23
- **What it solves:** Python library editing ASS/SRT/WebVTT/TTML subtitles incl. karaoke tags. 472 stars 2026-12-23. Relevant to RTL karaoke captions with libass.
- **Official source:** https://github.com/tkarabela/pysubs2
- **License:** MIT (LICENSE.txt verified 2026-12-23) · **Commercial rights:** allowed (MIT) · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT (LICENSE.txt verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** pure Python; negligible CPU
- **Install:** pip install pysubs2==1.8.1 in isolated venv (tested)
- **Recommended for:** programmatic ASS karaoke caption generation
- **Avoid when:** expecting rendering or shaping from it
- **Known limitations:** does not render - libass/ffmpeg still required; RTL shaping depends on renderer/font, not this library
- **Alternatives:** primary=hand-written ASS generation (current) · secondary=ffmpeg subtitles filter · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** TESTED narrow 2026-12-23: isolated venv, ASS with Arabic diacritized karaoke tags round-tripped exactly (2 events, timings and text preserved). No score (narrow scope). · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** build .ass with {\k} karaoke timing per word, render via libass/ffmpeg

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
