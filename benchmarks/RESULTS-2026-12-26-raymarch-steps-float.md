# 3D motion: ray-march steps/float/hybrid head-to-head + DA3 GGUF documented (2026-12-26)

## External candidates (live search 2026-12-26)
- Depth Anything 3 GGUF CPU runtimes (depth-anything.cpp / imaging.cpp,
  DA3-SMALL 0.08B Apache-2.0, GGUF ~51MB f16): documented no-add this
  cycle — DA2 Small already TESTED_NARROW for the same job; a DA3 swap
  must beat it head-to-head on the honey still (separation, seam,
  infer time, RAM at 308) after a source/security review and a C++
  build; vendor CPU-speed claims are self-reported. DA3 LARGE/GIANT
  stay CC-BY-NC — never use. Next 3D cycle candidate.
- freemotion (MIT, React programmatic video, 6 stars): documented
  no-add — overlaps seek2mp4/givemotion/motion-director, downloads
  headless Chromium + GPL ffmpeg-static; no 3D-motion gain.
- FormFrame (AGPL-3.0), RenderLink (Windows-only), AnyStitch (CUDA +
  non-commercial nested DA3): rejected/documented with reasons.
- One search result this cycle failed a safety check and was not used
  for any download/install/run decision.

## Applied test — same synth truth + same GOLDEN honey still/depth
WebGL2 fragment shader, headless Chrome 158 SwiftShader, 8 variants.
Synth 360x640 PSNR vs ground truth (amp 10/20/30); honey 540x960
shader bench60 (amp 0->18, 1px read) + full-frame readPixels bench20.

| variant | PSNR10 | PSNR20 | PSNR30 | ms/f | full-read ms/f |
|---|---|---|---|---|---|
| naive-8bit | 26.69 | 23.65 | 21.86 | 65.3 | 72.0 |
| naive-float | 26.70 | 23.66 | 21.87 | 53.5 | 75.0 |
| ray8-float | 27.79 | 23.65 | 21.99 | 105.3 | 108.5 |
| ray12-float | 26.52 | 24.10 | 22.11 | 129.6 | 119.6 |
| ray16-8bit | 27.58 | 24.55 | 22.56 | 177.3 | 130.3 |
| ray16-float | 27.58 | 24.55 | 22.56 | 134.8 | 179.7 |
| hybrid16-float | 27.58 | 24.55 | 22.56 | 175.1 | 144.1 |
| hybrid12-float | 26.50 | 24.13 | 22.18 | 143.4 | 137.8 |

(Timings on shared CPU, noisy ±30%; quality numbers exact.
floatLinear extension present in SwiftShader.)

## Verdicts (measured, same sample)
- **Float depth: no gain.** ray16-float == ray16-8bit exactly on synth
  PSNR and honey pixels (MAD 0.0). The 8-bit depth PNG is enough;
  do not add an .f32 pipeline.
- **16 steps is the floor for ray quality** (+0.7..0.9dB vs naive).
  12 steps loses 0.45-1.06dB and at amp10 falls below naive; 8 steps
  only wins at amp10. Step reduction killed.
- **Edge-band hybrid killed on CPU SwiftShader:** synth quality ==
  ray16, but honey MAD 1.21 vs ray16 (band misses real edges) and it
  is SLOWER (175 vs 135 ms/f) — branch/gradient taps cost more than
  the saved marches without a real GPU.
- **Capture path quantified:** full-frame readPixels adds only
  ~7-45ms/f over shader cost (naive 75, ray16 ~130-180 ms/f at
  540x960) vs CDP captureScreenshot 2110ms/f measured 2026-12-26
  0014 — ~15-28x. A 2s/60f honey shot = ~4.5s naive / ~8-11s ray16
  at 540x960; x4 pixels at 1080x1920. Ray16 parallax is viable
  per-shot behind a readPixels/seek2mp4-class capture, never
  screenshots. Locked GOLDEN factory unchanged (candidate track).
- Registry defect fixed: `depth-anything-v2-small` entry carried
  fairforth-align fields (install/limits/test/alternatives) and
  score 78 vs benchmark 74 — corrected from the depth benchmarks,
  indexes regenerated, validate OK (307, cap 44/44). No new entry.

Artifacts: goal hidden_files/reels-tools-research/2026-12-26-0444-3d-motion/
(scene2.html, render2.mjs, metrics2.json, timing2.json, synth/honey
stills, honey-strip2.jpg — strip visually clean at amp18@540).
Next axis: Arabic commercial voice.
