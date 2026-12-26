# moviepy (Python video editing) — rank #113 overall

- **ID:** `moviepy` · **Type:** Library · **Status:** TESTED · **Score:** 72
- **Domains:** reels, video, animation, editing, transitions, reels-critique-repair · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** Python video compositing/editing over ffmpeg. 15,398 stars 2026-12-23. Heavier deps (opencv-headless, imageio-ffmpeg downloads its own ffmpeg binary = audit point).
- **Official source:** https://github.com/Zulko/moviepy
- **License:** MIT (LICENCE.txt + pyproject verified 2026-12-23) · **Commercial rights:** allowed (MIT); bundled ffmpeg binary license separate · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT (LICENCE.txt + pyproject verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** Python+numpy+opencv; CPU-only; unmeasured
- **Install:** UNKNOWN - pinned version isolated, system ffmpeg preferred over downloaded binary
- **Recommended for:** complex compositing prototypes
- **Avoid when:** simple cuts/trims where ffmpeg is faster and audited
- **Known limitations:** slower/heavier than raw ffmpeg for simple cuts (269MB venv measured 2026-12-23); Arabic TextClip shaping/RTL unverified - do not use for captions until visually checked; imageio-ffmpeg downloads its own ffmpeg binary - audit/pin before production use
- **Alternatives:** primary=ffmpeg filtergraphs (registered, current) · secondary=remotion/motion-canvas (registered) · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** TESTED 2026-12-23 isolated /tmp venv 269MB (moviepy 2.1.2, numpy 2.5.5, pillow 11.3.0, imageio-ffmpeg bundled binary): 12s 540x960 6-scene concat render 5.5s, RSS 111MB, output passed reels_critique semantic changes [2,3.5,5,6.5,8,9.5] hook 22 no dead zones. Arabic TextClip object created but shaping/RTL NOT visually verified. ffmpeg stays primary (faster, no 269MB venv); moviepy only where filtergraphs get unwieldy. Benchmark benchmarks/RESULTS-2026-12-23-critique-deadzones.md · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** python: ColorClip/concatenate_videoclips render (tested 2026-12-23, 12s 540x960 in 5.5s); programmatic compositing where ffmpeg filtergraphs get unwieldy

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
