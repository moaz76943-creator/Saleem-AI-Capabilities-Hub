# moviepy (Python video editing) — rank #112 overall

- **ID:** `moviepy` · **Type:** Library · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** reels, video, animation, editing, transitions · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Python video compositing/editing over ffmpeg. 15,398 stars 2026-12-23. Heavier deps (opencv-headless, imageio-ffmpeg downloads its own ffmpeg binary = audit point).
- **Official source:** https://github.com/Zulko/moviepy
- **License:** MIT (LICENCE.txt + pyproject verified 2026-12-23) · **Commercial rights:** allowed (MIT); bundled ffmpeg binary license separate · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT (LICENCE.txt + pyproject verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** Python+numpy+opencv; CPU-only; unmeasured
- **Install:** UNKNOWN - pinned version isolated, system ffmpeg preferred over downloaded binary
- **Recommended for:** complex compositing prototypes
- **Avoid when:** simple cuts/trims where ffmpeg is faster and audited
- **Known limitations:** slower than raw ffmpeg for simple cuts; opencv dependency weight
- **Alternatives:** primary=ffmpeg filtergraphs (registered, current) · secondary=remotion/motion-canvas (registered) · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. Next: isolated render of 5s 1080x1920 synthetic vs ffmpeg baseline, time/RAM. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** programmatic compositing where ffmpeg filtergraphs get unwieldy

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
