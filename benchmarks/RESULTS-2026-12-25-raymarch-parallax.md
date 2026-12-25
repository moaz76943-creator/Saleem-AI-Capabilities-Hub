# 3D motion: occlusion-aware ray-march parallax vs naive depth offset (2026-12-25)

## Gap
Depth parallax (TESTED_NARROW 74) uses naive offset `p=s-amp*(depth-focus)`:
at depth edges it tears/ghosts (edge-sliver defect capped amp <=18px@1080).
Live search found SceneShift (MIT, GLSL heightfield ray march, vendor
+4-4.6dB on synthetic), parallax-studio (MIT, feathered depth), and
banana3-25d-parallax (MIT skill, Nano Banana RGBA layers + filled
background). None added: registry cap full, SceneShift is a Next.js/WebGPU
app, banana3 needs Antigravity/Nano generation per layer (documented
idea only: filled-background layers kill the sliver at source).

## Head-to-head — independent numpy implementation, same inputs
Synthetic ground truth (textured bg dep 0.2, fg ellipse dep 0.9, analytic
true shifted view), PSNR vs truth:
- amp10: naive 26.43 vs ray-march 29.49 (+3.06dB)
- amp20: naive 23.41 vs ray-march 25.50 (+2.09dB)
- amp30: naive 21.62 vs ray-march 23.18 (+1.56dB)
Frame strip: naive shows a torn double-edge line; ray-march near truth.

Real GOLDEN honey still + saved Depth-Anything depth, 540x960:
- amp18/30: MAD naive-vs-ray 1.82/3.22; strip shows naive ghosting the
  honey stream's left edge, ray-march cleaner with a soft halo only.
- Cost kills CPU adoption: ray-march 14.6-16.6s/frame numpy vs naive
  0.17-0.50s. Edge-band hybrid = 11.5% (amp18) / 18.8% (amp30) of pixels,
  still ~1.7s/frame estimated. GLSL (three-js track) is the viable route.

## Verdict
Algorithm ADOPTED as spec for the post-GOLDEN three-js/depth experiment
branch (ray-march + matte dilate/soften), NOT in locked GOLDEN factory,
no registry entry (cap full, no new tool). Naive offset remains the
CPU method with amp <=18px@1080 until a shader render is measured.
Artifacts: goal hidden_files/reels-tools-research/2026-12-25-2014-3d-motion/
(test_raymarch.py, metrics.json, synth-strip.jpg, honey-strip.jpg).
