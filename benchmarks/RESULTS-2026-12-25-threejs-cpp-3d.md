# RESULTS 2026-12-25 — 3D motion axis: Three.js SwiftShader vs Godot vs standalone C++ CPU

Unified sample: orange-on-water, 720x1280, first frame + 2s (60f @30fps),
bobbing/rotation/camera push-in, isolated local installs, no account/payment/
publishing. Incumbents: Blender Cycles ~29.5s/frame (quality primary),
Godot 4.3 Movie Maker ~1.2s/frame TESTED_NARROW 72 (flat water, small subject,
orange fill 6.9%, MAD f0-f59 4.67), EEVEE-software killed >391s/frame.

## Candidates found live (web/YouTube/GitHub, 2026-12-25)
- vork (Voyager, source-available Preview License): REJECTED documented —
  local render needs Apple Silicon or NVIDIA/AMD Vulkan ray queries; no-GPU
  route is paid cloud workspace ($19/mo+ GPU per second); later versions may
  become paid. Fails truly-free + CPU-only gates on this VM. Not installed.
- petergpt/cpp-3d-styles (MIT, 630 C++ style recipes, created 2026-12-11):
  external controlled test (plori.ai 2026-12-12) measured standalone C++ CPU
  at 44-56% of Three.js+SwiftShader CPU seconds. Route tested below with
  original scene code; repo itself not adopted (UNDER_REVIEW cap 59/59 full,
  documented here instead of a new pending entry).
- three-ws-render: glTF avatar rasterizer, narrower than our procedural
  phenomenon scenes. Documented no-add.

## Head-to-head (same scene spec, this VM, 1.5 shared CPU)
| | Godot 4.3 (2026-12-24) | Three.js 0.188 + Chrome 158 SwiftShader | C++20 CPU analytic (ours) |
|---|---|---|---|
| 60f wall | 71-77s (~1.2s/f) | 83.4s capture loop (1.39s/f), 89.6s total | SS2: 100.9s (1.68s/f); SS1: 34.9s (0.58s/f) |
| Orange fill f0 | 6.9% | 20.3% | 19.1% |
| MAD f0-f59 | 4.67 | 26.76 | 23.12 |
| Look (visual check) | flat water, dark void sky, small subject | filled frame, peel bump, rippled water, foam ring, gradient sky | real water reflection but lemon-yellow fruit, pale sky, blotchy reflection, floating leaf |
| License/cost | MIT | MIT, 22MB npm, reuses local Chrome | g++ only, zero deps |
| Defects | game look | leaf saucer-like, pale sky top, checker ripple, stylized not film | color science washed, leaf/stem weak, SS1 aliasing risk |

Notes: Three.js module scripts are CORS-blocked from file:// — serve the scene
over 127.0.0.1 HTTP inside the render script (root fix, black frames before).
Capture loop includes CDP PNG screenshot per frame; raw render is faster.
C++ SS1 is the fastest route measured (2.4x Three.js loop) but its look
failed this scene; external 2x claim is plausible only with optimized
shading — our 4x vnoise peel bump dominates. Kill criteria for C++ route:
fix color (ambient/sun wash), leaf/stem geometry, AA at SS1 (e.g. render
1080x1920 SS1 downscale) and re-judge same frame vs Three.js.

## Verdict
- three-js: TESTED_NARROW 76 (was DOCUMENTED 84 — inflated, corrected by
  measurement). Replaces Godot as preferred fast 3D-motion candidate track
  (similar speed, far fuller/better frame); Godot demoted to secondary.
  Still stylized, below animated-film bar; Cycles stays quality primary.
  35s Reel extrapolated ~24min at 720x1280; 1080x1920 untested.
- cpp-3d-styles route: EXPERIMENTAL evidence only, not adopted; recipe
  library remains a documented candidate when the pending cap frees.
- vork: REJECTED (GPU/paid-cloud + preview license), registered.
- Next gate for fast track: leaf/sky/water-ripple fix + 1080x1920 timing +
  caption/voice mux, then first-frame+2s judged before any full Reel.

Evidence: goals/goal/hidden_files/reels-tools-research/2026-12-25-0114-3d-motion/
(scene.html, render.mjs, orange.cpp, three-frames/, cpp-frames/,
contact-cpp-three-godot.png, contact-cpp-v2.png).
Sources: voyager.so/blog/headless-3d-rendering, voyager.so/blog/what-is-vork,
github.com/petergpt/cpp-3d-styles, plori.ai/blog/threejs-vs-cpp-3d-agent-video,
YouTube metadata 7ZG7ZXlUXxo, ECFNtec2wPc.
