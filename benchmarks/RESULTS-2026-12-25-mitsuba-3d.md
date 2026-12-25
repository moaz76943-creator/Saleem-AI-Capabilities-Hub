# RESULTS 2026-12-25 — 3D motion axis: Mitsuba 3 vs Three.js/Cycles

Unified sample: orange-on-water, 720x1280, first frame + 2s (60f @30fps),
bobbing, isolated venv, no account/payment/publishing. Incumbents:
Three.js 0.188 SwiftShader 83.4s/60f (1.39s/f) TESTED_NARROW 76,
Godot ~1.2s/f 72, Blender Cycles ~29.5s/f (quality primary, richer scene).

## Candidates found live (web/GitHub, 2026-12-25)
- Mitsuba 3.8.0 (EPFL, BSD-3-Clause + enhancements clause in LICENSE,
  GitHub NOASSERTION; 3,073 stars): pip wheel, Python scene dicts,
  llvm_ad_rgb CPU vectorized variant. TESTED below.
- Babylon.js (Apache-2.0): documented no-add — PBR quality comparable to
  Three.js in 2026 comparisons, heavier bundle (~455KB vs ~135KB gz
  minimal), same SwiftShader CPU bottleneck; no measured advantage to
  justify a second web engine.
- LuxCoreRender 2.11 (Apache-2.0): same offline path-tracer class as
  Cycles, no CPU speed evidence vs Cycles; documented no-add.
- appleseed: last tagged release 2019 beta — stale, rejected documented.
- Filament 1.80 (Apache-2.0, Google): embedded C++/WASM glTF renderer,
  authoring/integration heavy for procedural scenes; documented no-add.

## Head-to-head (same scene spec, this VM, 1.5 shared CPU)
| | Three.js (2026-12-25) | Mitsuba 3.8.0 llvm_ad_rgb spp32 | Cycles |
|---|---|---|---|
| 60f wall | 83.4s (1.39s/f) | 533.8s (median 8.88s/f, min 6.9 max 11.9) | ~29.5s/f richer scene |
| Look | filled frame, peel bump, rippled water, foam, gradient sky | water INVISIBLE (dielectric plane reflects sky = same blue, no horizon/ripple), orange washed yellow, visible grain at 32-64spp, empty frame | film look, defects known |
| Install | 22MB npm + local Chrome | 305MB venv (mitsuba+drjit+numpy+pillow) | local Blender |
| License/cost | MIT free | BSD-3 free, commercial allowed | Apache/GPL free |

Timing trap (applied lesson): Dr.Jit is lazy — naive timing around
mi.render() alone reported 0.02-0.44s/frame; true cost appears only at
dr.eval()/write_bitmap. Gate: any Dr.Jit/Mitsuba timing must include
eval+write, and 60f in one process (JIT amortized) is the Reel metric.
Scalar variant: 180x320 spp16 2.11s (llvm small 1.44s first/JIT).

## Verdict
- mitsuba-3: REJECTED for the Reel motion track, measured 62 — 6.4x
  slower than Three.js fast track with a worse frame (invisible water,
  grain, washed color, no procedural noise/bump/foam in scene dicts);
  3.3x faster than Cycles only on a trivial scene at grainy spp, not a
  quality replacement. Keep Three.js fast + Cycles quality. Revisit only
  if a denoiser + procedural-texture route is proven on same frame.
- Registry 291, validate + indexes regenerated (see ROTATION.md).
- venv + 58/60 frames deleted after test (rollback = pip install
  mitsuba==3.8.0); first/last frames kept as evidence.

Evidence: goals/goal/hidden_files/reels-tools-research/2026-12-25-0544-3d-motion/
(render_mitsuba.py, render_loop.py, full-llvm16/64/256.png, frame-first/last.png).
Sources: github.com/mitsuba-renderer/mitsuba3 (+/blob/master/LICENSE),
pypi.org/project/mitsuba/3.8.0, voyager.so/blog/best-open-source-3d-rendering-engines,
appscale.blog Babylon vs Three 2026 comparison.
