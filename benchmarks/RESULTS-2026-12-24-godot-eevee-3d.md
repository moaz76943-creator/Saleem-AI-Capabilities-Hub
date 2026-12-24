# Godot Movie Maker vs Blender EEVEE-software vs Cycles — 2026-12-24 (3D motion axis)

Unified sample: orange-on-water 3D scene, 720x1280, first frame + 2s (60f @30fps),
isolated local installs, no account/payment/publishing. Incumbent measured
2026-12-24 comparative test: Blender 4.2.9 Cycles CPU 2 samples = ~29.5s/frame
(35s Reel ≈ 8.6h CPU), best film-like look; Python-3D killed (flat game look).

## Blender EEVEE_NEXT via extracted libEGL + Mesa llvmpipe — KILLED on this VM
- Missing piece was only libEGL.so.1 (system already has Mesa DRI incl.
  swrast_dri.so). Wired extracted debs in ~/workspace/tools/egl/root via
  LD_LIBRARY_PATH + __EGL_VENDOR_LIBRARY_DIRS + LIBGL_DRIVERS_PATH, no sudo.
- Same orange_a.blend, frame 1, 720x1280: no output after 391s, killed
  (>13x slower than Cycles 29.5s/frame and still unfinished).
- Matches external measurement: software EEVEE ~40x slower than Cycles CPU
  (github.com/xolopup/factorio-avatar-baker issue 93, 2026-12-20).
- Verdict: EEVEE route closed until a real GPU exists. Do not retry llvmpipe.

## Godot 4.3-stable Movie Maker (MIT, new to registry) — TESTED_NARROW 72
- Binary already local (~/workspace/tools/godot, 155MB). Compatibility
  (OpenGL) renderer under Xvfb + Mesa llvmpipe; --headless alone records
  nothing (dummy renderer, confirmed in docs/research).
- Procedural scene in GDScript (orange sphere+leaf, water plane, sun+shadow,
  bobbing/rotation/camera push-in): 60 frames 720x1280 in 71-77s wall under
  parallel load = ~1.2s/frame wall, GPU-llvmpipe 427-469ms/frame.
  Full 35s Reel extrapolated ≈ 21min wall vs Cycles ≈ 8.6h (~24x faster).
- Motion verified: orange fill 5.7%->7.0%, mean-abs-diff f0-last 3.62,
  zero errors after look_at fix, deterministic fixed-fps frames + wav.
- Visual defects (honest): flat water (no waves/reflection detail), plain
  gradient-less background, large voids, stylized/game look — below Cycles
  film quality and below Saleem's animated-film bar as-is. Needs shader
  water, environment, composition fill before any production Reel.
- License: MIT engine, commercial output allowed, no account/telemetry
  in local run. Free truly.

## Verdict vs current stack
Cycles stays quality primary for hero scenes. Godot adopted as CANDIDATE
fast 3D-motion track (previews, simple-shape physics scenes, iteration)
only; next gate = shader-water + filled composition 2s prototype judged
against Cycles frame head-to-head before any full Reel. EEVEE-software
killed with numbers, not "duplicate".

Sources: godotengine.org docs creating_movies (4.3), voyager.so/blog/
headless-3d-rendering (2026-12), lucianonery.dev agentic-animation-study,
github.com/xolopup/factorio-avatar-baker#93. Local evidence:
goals/goal/hidden_files/reels-tools-research/2026-12-24-2044-3d-motion/
(godot-proto/, godot_contact.png).
