# PixiJS (WebGL/WebGPU 2D engine) — rank #220 overall

- **ID:** `pixijs` · **Type:** Library · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** animation, reels, video, design · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** HTML5 2D creation engine (WebGPU/WebGL): sprites, particles, filters for games and interactive content.
- **Official source:** https://github.com/pixijs/pixijs
- **License:** MIT (LICENSE verified 2026-12-22; 49,260 stars) · **Commercial rights:** allowed (MIT) · **Output rights:** yours (assets keep their own rights)
- **License layers:** code=MIT (LICENSE verified 2026-12-22; 49,260 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** headless WebGL on CPU-only VM unmeasured - main risk
- **Install:** UNKNOWN - pin audited version in isolated project
- **Recommended for:** particle-heavy 2D scenes if headless render proves fast
- **Avoid when:** simple vector animation (anime-js/GSAP lighter)
- **Known limitations:** headless WebGL performance on CPU-only unknown; overlaps Konva/Three.js already registered
- **Alternatives:** primary=konva · secondary=three-js · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not tested this cycle. Next: headless render of a particle scene to PNG sequence on CPU-only, measure fps/size vs Konva/Three.js. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
