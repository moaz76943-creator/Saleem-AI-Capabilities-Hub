# Three.js — rank #85 overall

- **ID:** `three-js` · **Type:** Programming Library · **Status:** TESTED · **Score:** 76
- **Domains:** animation, video, design, applications · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** WebGL/WebGPU 3D in the browser; procedural scenes and motion.
- **Official source:** https://threejs.org
- **License:** MIT · **Commercial rights:** MIT commercial allowed, no paid tier · **Output rights:** yours
- **License layers:** code=MIT · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local render; headless needs Chrome SwiftShader flags + HTTP serve (file:// module CORS blocked)
- **Platforms:** Web, Linux, Windows · **Hardware:** CPU-only OK via SwiftShader (measured); Chrome 158 local binary reused
- **Install:** npm i three@0.188.0 isolated; serve scene via 127.0.0.1 HTTP; chrome --headless=new --use-angle=swiftshader --enable-unsafe-swiftshader; CDP seek(t)+captureScreenshot
- **Recommended for:** fast 3D-motion candidate track: previews, simple-shape phenomenon scenes, iteration
- **Avoid when:** hero/film-quality scenes (Cycles); claiming film quality without judged prototype
- **Known limitations:** stylized look, below animated-film bar as-is; 1080x1920 timing untested; CDP PNG capture inflates per-frame cost; file:// module CORS: must HTTP-serve scene
- **Alternatives:** primary=Blender Cycles (quality primary) · secondary=Godot Movie Maker (demoted 2026-12-25) · offline=UNKNOWN
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** TESTED_NARROW 2026-12-25 orange-on-water 720x1280 60f: 83.4s capture loop (1.39s/f) vs Godot ~1.2s/f flat/small (fill 6.9% MAD 4.67) vs C++ CPU SS1 0.58s/f worse look; three fill 20.3% MAD 26.76, peel bump+rippled water+foam+gradient sky, leaf saucer/pale sky defects. Replaces Godot as preferred fast 3D candidate; Cycles quality primary. benchmarks/RESULTS-2026-12-25-threejs-cpp-3d.md · **Security:** MIT source (mrdoob/three.js); isolated npm install, local render only, no account/telemetry · **Next review:** 2026-12-31
- **Last activity:** UNKNOWN · **Example:** window.seek(t) deterministic; render.mjs CDP loop 60f (evidence dir in benchmark)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
