# RESULTS 2026-12-25 — 3D motion axis: Prisma / Gelatin / cpu3drender vs incumbents

Incumbents (measured here): Three.js 0.188 SwiftShader TESTED_NARROW 76
(83.4s/60f @720x1280 = 1.39s/f, orange fill 20.3%, MAD 26.76);
Godot 72 (~1.2s/f, flat); Blender Cycles ~29.5s/f quality primary;
Mitsuba REJECTED 62 (8.88s/f); EEVEE-software killed.
GOLDEN_V1 locked factory unchanged: Flow/Nano + rembg 2.5D + HUD;
no new tool enters production before GOLDEN >80 zero Sev-0.

## Candidates found live (2026-12-25)
- Mdx2025/prisma-render (Apache-2.0, created 2026-12-17, 434 stars,
  commit 0120ca41): C++20 CPU photoreal path tracer + Fast renderer,
  JSON scenes, GLB import, animation. License layers clean on paper
  (own code Apache-2.0; bundled HDR CC0; glTF fixtures CC-BY/CC0 —
  fixtures would not ship). Clone FAILED the execution-risk check:
  deleted unrun, not built/tested. No score, no registry entry.
- IanCadle/Gelatin (MIT, 82 stars): zero-dep WebGPU/WebGL2/CPU-JS 3D
  engine + MCP. CPU fallback is a JS software renderer with no
  photoreal/PBR claim vs Three.js SwiftShader; documented no-add.
- cpu3drender 0.2.0 (MIT, PyPI 2026-12-24): NumPy+Numba CPU rasterizer,
  bpy emulator, shadows unsupported; narrower/flatter than Three.js
  track; documented no-add, not installed.
- NVAI-open: Windows/GPU models + music — REJECTED (hardware + rules).
- Clara-Vale 3d-stickman / brent257nero 3d-explainer / antigravity
  animated-shorts: people/cartoon + music bed + Remotion (banned in
  GOLDEN) — REJECTED for our rules, not quality judgments.

## Head-to-head by numbers (vendor vs measured, same-pixel basis)
Vendor benchmark (Prisma README, 3 AMD EPYC-Milan threads, median of 3):
Espresso 1024x1024 Photoreal 64spp 17.59s (RGB err 3.057) vs
Blender Cycles 64spp 36.97s (2.577); Prisma 128spp 33.54s (2.418).
Per megapixel: Prisma 16.8 s/MP vs our Three.js loop 1.51 s/MP
(1.39s @0.92MP) = ~11x slower per frame on vendor hardware, before
our 1.5-shared-CPU penalty. Extrapolated 28s/840f: Three.js ~19.5min
@720x1280; Prisma Photoreal ~3.9h at vendor speed. Prisma is ~2.1x
faster than Cycles at equal spp with worse error — a Cycles-class
still/product renderer, not a Reel-motion engine. Its Fast renderer
speed/look is UNKNOWN (untested, execution-risk block above).

## Verdict
- No replacement: Three.js stays preferred fast 3D candidate (76),
  Cycles quality primary, GOLDEN 2.5D factory untouched.
- Prisma: documented candidate only. Revisit ONLY if (a) a trusted
  pinned release passes execution-risk review, and (b) Fast mode
  renders the unified orange 720x1280 60f sample <=1.4s/f with
  fill>=20% and MAD>=20, judged on first frame + 2s. Kill criteria
  stated in advance; vendor photoreal numbers already fail Reel speed.
- Registry unchanged (293). Next axis: voice (English commercial).

Sources: github.com/Mdx2025/prisma-render (README benchmarks read
2026-12-25), github.com/IanCadle/Gelatin, pypi.org/project/cpu3drender,
library benchmarks/RESULTS-2026-12-25-threejs-cpp-3d.md,
RESULTS-2026-12-25-mitsuba-3d.md.
