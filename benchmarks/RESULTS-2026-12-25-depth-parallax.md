# 3D motion: Depth Anything V2 Small TESTED_NARROW 74 — continuous depth parallax vs rembg 2-layer (2026-12-25)

## Gap
GOLDEN 2.5D motion = rembg u2netp binary cutout layers: subject moves
rigidly, hard alpha seam, background flat. No depth tool in registry
(300 entries checked). Question: does continuous monocular depth give
measurably more film-like camera motion from one Nano Banana still?

## Candidate gates
- Depth Anything V2 **Small** (24.8M): Apache-2.0 code AND weights;
  Base/Large/Giant are CC-BY-NC-4.0 — never use (license trap, same
  pattern as Phonon 31m/40m). Commercial layer clean for Small only.
- onnx-community fp32 ONNX 99,060,839 B, sha256 afb6a5c2..df10c,
  isolated /tmp venv (onnxruntime 1.32.0), no account/key, truly free.
- MiDaS MIT but archived 2024, older quality — documented no-add.
  DA3 Small/Base Apache-2.0 noted for a later cycle (bigger, untested).

## Head-to-head — same GOLDEN honey still (1530x2720), 2s/60f parallax
Input capped short-side 308 (308x546): infer 5.5-6.2s CPU warm.
**518 short side OOM-killed twice on this VM** (ViT attention) — hard
operating limit, recorded in registry usage_limits.
- Depth separation: nearest-30% subject mean 0.918 vs background 0.455;
  depth map visually clean (stream+mound near, smooth gradient, no holes).
- Intra-subject displacement std: depth **0.63px** vs rembg-2-layer
  **0.00px** vs flat pan 0.00px (360x640, amp 14px). Real but small:
  subject depth saturates, most gain is background gradient + soft seam.
- Seam harshness: max |d(shift)/dx| depth 11.5 vs 2-layer 19.6;
  stretch>1 px 1.33% vs 0.82% (depth spreads stretch over more px).
- MAD f0->f59: depth 22.39, 2-layer 19.56, flat pan 25.38;
  frozen frames 0/59 all. Frame strip checked: parallax readable;
  defect at amp 14px@360 (=42px@1080): thin edge-sliver stretch on
  honey stream — keep amp <=6px@360 (<=18px@1080).

## Verdict
TESTED_NARROW 74, registered `depth-anything-v2-small` (registry 301,
validate OK, cap 52/52). Complementary candidate for post-GOLDEN
experiment branch: depth parallax for background/soft-seam shots,
rembg stays for hero cutout. Does NOT enter locked 5-tool factory;
adoption is a production decision after GOLDEN >80. Rollback: delete
/tmp venv+model (done); production untouched.
Artifacts: goal hidden_files/reels-tools-research/2026-12-25-1444-3d-motion/
(test_depth.py, depth-map.png, parallax-strip.jpg, metrics.json).
