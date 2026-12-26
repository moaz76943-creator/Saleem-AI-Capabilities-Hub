# 3D motion: DA3-Small ONNX head-to-head vs DA2-Small — DA2 stays (2026-12-26)

## Candidate (promised last 3D cycle)
Depth Anything 3 Small: Apache-2.0 weights (Base too; Large/Giant CC-BY-NC
trap). Tested route: mlboydaisuke/Depth-Anything-3-Small-OpenVINO
`da3_small_gpu_fp16.onnx` 104,425,500 B, sha256 8e678f8b..a8e (matches card),
fixed input [1,3,896,504] — native 9:16. GGUF routes (mudler
depth-anything.cpp, MaTriXy/depth-anywhere Apache-2.0) documented no-add:
same weights, compile cost, quality ceiling identical to this test.

## Head-to-head — same GOLDEN honey still, same 360x640 amp14 protocol
Preprocessing resolved empirically: [-1,1] (mean=std=0.5) corr -0.9903 vs
DA2 depth (DA3 output = distance, invert; raw 0.62..1.83), vs 0-1 -0.9816,
ImageNet -0.9581. Depth map visually clean, subject saturated.
- Separation near30-bg: DA3 **0.365** vs DA2 **0.471** (-22% parallax range)
- Intra-subject shift std: 0.616 vs 0.652px (equal)
- Seam max |dshift/dx|: 8.95 vs 11.47 (DA3 smoother, only win)
- Mean depth gradient: 0.00464 vs 0.00561 (DA3 less detail)
- Wall time CPU: DA3 13.5s warm @504x896 fixed vs DA2 5.5-6.2s @308x546
  capped (per-pixel similar, but DA3 cannot shrink input; 2.3x per still)
- Peak RSS 947MB, no OOM at fixed size.

## Verdict
REJECTED as replacement by numbers: weaker separation + fixed large input
cost outweigh smoother seam. DA2-Small TESTED_NARROW 74 stays the depth
route; DA3 noted only if a dynamic-shape/q8 export appears. Registry
unchanged (307, cap full), model deleted after test, factory lock untouched.
Artifacts: goal hidden_files/reels-tools-research/2026-12-26-0914-3d-motion/
(test_da3.py, metrics.json, da3-depth-map.png).
