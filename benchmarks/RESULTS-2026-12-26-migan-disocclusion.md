# 3D motion: disocclusion fill MI-GAN vs LaMa vs Telea vs blur (2026-12-26)

## Gap
Depth parallax (ray-march spec, DA2) leaves a revealed band beside the hero;
soft halo/ghosting was the recorded defect. No inpainting route was tested.
Live candidates: MI-GAN pipeline ONNX (Picsart, MIT, 28,079,181 B,
sha256 6f1f3530..c40b, dynamic uint8 HxW, mask 255=KEEP — polarity inverted
vs convention, found by planted test) and OpenCV LaMa ONNX (Apache-2.0,
92,591,623 B, sha256 7df918ac..df2 matches card, fixed 512x512 float,
tiled paste-back). DepthScape/single-image-3d-photography/2.5D-pipeline
repos documented no-add: same LaMa/DA2 components, no new capability.

## Head-to-head — 2 GOLDEN honey stills @540x960, 2 masks
band36 = 36px disocclusion strip (the real use case); hero_blob = full
300x440 hero ellipse (background-plate case). Metrics on masked region:
seam = mean |diff| across mask border (truth seam given), grad_ratio =
texture energy vs truth (1.0 = alive), PSNR vs original.
- band mound: seam MI-GAN **5.19** / LaMa 5.63 / Telea12 6.06 / blur 15.09
  (truth 5.96); grad 0.62 / 0.87 / 0.17 / 0.03; time 2.4s / 22.8s
- band bread: seam MI-GAN **4.67** / Telea 5.30 / LaMa 7.08 / blur 12.74
  (truth 5.55); grad 0.72 / 0.19 / 0.98 / 0.04; time 1.3s / 19.5s
- hero_blob both: ALL fail to erase the dominant hero (visual: outline +
  invented texture remain; PSNR 11.8-14.4, blur-fill highest 18.0-18.3).
  A same-image full background plate is not viable with any tested route.
- MI-GAN touches unmasked pixels (maxdiff <=11): composite masked-only.
- PSNR-to-original favours blur on bands because truth behind the band is
  hero pixels; seam+grad are the deciding metrics for a background fill.

## Verdict
MI-GAN TESTED_NARROW for disocclusion bands only (<=~40px @540w, scale with
amplitude): best seam, living texture, MIT commercial, 28MB, ~1.3-2.4s CPU
per still. LaMa rejected for this use: 10-15x slower, 3.3x size, fixed-512
tiling, worse seam on bread. Spec for Muse 4 engine branch (factory lock
unchanged, Muse 3 does not render): rembg hero + MI-GAN band fill +
masked-only composite; never promise a full hero-erased plate — cap
amplitude or generate the background instead. Registry unchanged (308,
cap full), models+venv deleted after test.
Artifacts: goal hidden_files/reels-tools-research/2026-12-26-1344-3d-motion/
(test_migan.py, test_lama.py, metrics.json, metrics2.json, *_migan/lama.png).
