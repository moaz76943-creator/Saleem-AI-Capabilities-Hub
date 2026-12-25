# 3D motion: GLSL ray-march parallax measured + headless-kiln no-add (2026-12-26)

## External candidates (live search 2026-12-26)
- nsgo-dev/headless-kiln: headless 3D modeling/render/animation for agents,
  CPU bit-exact, MCP. NOT added: created 2026-12-03, 5 stars, 0 releases
  (own issue: "No release has shipped yet"), GitHub license NOASSERTION
  (Apache-2.0 claimed) with an open issue that parts of its .blend reader
  were written from Blender GPL-2.0-or-later source and must be replaced
  before first release; needs Go 1.27.5 (not on this VM); bundles paid
  generation routes (Tripo/Hunyuan). Revisit only after a pinned release
  with the GPL-derived code replaced. Not run.
- prisma-render / banana3-25d-parallax / DepthFlow: already evaluated or
  documented in earlier cycles (prisma photoreal stills ~11x slower/frame
  than Three.js; banana3 needs Antigravity layer generation; DepthFlow
  AGPL + GPU-oriented). No change.

## Applied test — GLSL ray-march (spec adopted 2026-12-25, now measured)
WebGL2 fragment shader, headless Chrome 158 SwiftShader, same synthetic
ground truth + same GOLDEN honey still/depth as the numpy test.
- Quality (PSNR vs truth, 360x640): amp10 naive 26.54 vs ray 28.10;
  amp20 23.50 vs 25.02; amp30 21.71 vs 22.93. Gain +1.2..+1.6dB
  (numpy float depth gave +1.56..+3.06dB; 8-bit depth texture + LINEAR
  filtering costs part of the gain — use float depth texture next).
- Honey MAD naive-vs-ray: 1.74 @amp18, 3.07 @amp30 (numpy: 1.82/3.22) —
  shader reproduces the numpy result.
- Shader cost in-page (60 frames amp 0->18, 540x960, gl.finish+readPixels):
  naive 73ms/frame, ray-40step 702ms/frame. Ray is ~24x faster than the
  numpy implementation (16.6s/frame) but ~10x naive.
- Capture is the real bottleneck: CDP captureScreenshot 2110ms/frame
  (naive 60f) and 4634ms/frame (ray stills) at 540x960 — screenshot route
  kills both. A 16-step+break variant measured 480ms/frame under heavier
  machine load (naive simultaneously 73->205ms), so step reduction is
  promising but not cleanly quantified here.

## Verdict
GLSL ray-march parallax is viable ONLY behind a fast capture path
(seek2mp4/givemotion-class, not CDP screenshots) and preferably with
float depth + <=16 steps or edge-band hybrid. Naive offset amp<=18px@1080
remains the CPU method; locked GOLDEN factory unchanged; no registry
entry (no new tool adopted, cap discipline). Next 3D test if reopened:
float-depth texture + 16 steps inside seek2mp4 capture, same sample.
Artifacts: goal hidden_files/reels-tools-research/2026-12-26-0014-3d-motion/
(prep.py, scene.html/scene40.html, render*.mjs, metrics.json, timing.json,
synth/honey stills, honey-strip.jpg).
