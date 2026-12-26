# 3D motion: depth-edge feathering measured + 3 candidates no-add (2026-12-26)

## External candidates (live GitHub search 2026-12-26)
- longweekendlabs/parallax-studio: MIT, 7 stars, created/pushed Dec 2026,
  desktop GUI (Win/Linux/macOS binaries) turning a still into a looping 2.5D
  parallax MP4 via Depth Anything V2. NOT added: same depth model we already
  hold TESTED_NARROW (depth-anything-v2-small 74), GUI binary not a headless
  pipeline step, 7-star maturity. Its one transferable claim was extracted
  and tested instead (below): feathered depth edges stop tearing/folding
  under displacement.
- Bingeljell/image-to-3dlab (AssetFurnace): Apache-2.0, 1,539 stars, pushed
  2026-12-26. NOT added: image→rigged animated game character on Apple
  Silicon/NVIDIA GPU; wrong scope (characters banned in Reels, no GPU here),
  heavy pipeline. Revisit only if a CPU object-only route appears.
- ricardopaternina/depth-parallax: MIT, 1 star, Windows PowerShell installer,
  Depth Anything V2 Small ONNX on CPU. NOT added: same model, narrower than
  our naive-offset + ray-march measurements; documented only.
- DepthFlow (AGPL, GPU) already documented in earlier cycles; no change.

## Applied test — feathered depth vs raw depth, same honey still/depth
Same 540x960 GOLDEN honey still + depth as the 2026-12-26 ray-march cycle.
Backward warp x + amp*(depth-0.5); feather = Gaussian blur of the depth map
only (image untouched). Metrics: fold severity = mean clipped negative
Jacobian (1+amp*dDepth/dx), stretch = % texels stretched >3x, PSNR vs the
ray-march amp30 render as pseudo-reference.

amp30: raw fold-severity 0.01758, stretch>3x 0.357%, PSNR 17.45.
feather2: 0.01241, 0.450%, 17.46. feather4: 0.00685, 0.188%, 17.49.
feather8: 0.00077 (23x lower), 0.000%, 17.61. feather12: 0.00000, PSNR 17.58.
amp18 feather8: fold 0.39%->0.00%, stretch 0.264%->0.000%.
Note: fold pixel-count alone misleads (blur spreads the gradient so more
pixels cross zero gently); severity + stretch + PSNR all agree feather8
(~16px at 1080 wide) is the sweet spot on this sample; feather12 starts
losing PSNR (depth contrast washed out).

## Verdict
Adopt as technique, not a tool: Gaussian-feather the depth map (~1.5% of
frame width) before any naive-offset parallax displacement in the engine;
cost is one blur, CPU-trivial, no license surface. Registry unchanged (309,
cap discipline, no new tool). Limit: one real still + analytic metrics;
visual confirmation belongs to the next engine render judged by Gemini
batch gate, not claimed here. Artifacts: goal hidden_files/
reels-tools-research/2026-12-26-1914-3d-motion/ (test_feather.py,
metrics.json, honey-amp30-raw/feather4.png).
