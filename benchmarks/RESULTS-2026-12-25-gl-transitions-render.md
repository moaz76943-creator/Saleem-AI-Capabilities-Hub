# RESULTS 2026-12-25 — montage/transitions axis: gl-transitions render-measured vs xfade vs minterpolate morph

## Candidates found live (web/GitHub search 2026-12-25)
- gl-transitions 3.9.0 (MIT per-file, npm, 501 transitions) — already registered TESTED 76 but "render host/WebGL not yet measured"; this cycle closes that gap.
- rife-ncnn-vulkan (MIT) — documented no-add: latest Ubuntu release asset 431MB (20221029), no Vulkan ICD in this CPU env, binary from 2022; morph quality unproven here, cap 58/58 full.
- kdenlive-morphcut (GPL-3.0) — RIFE morph-cut inside Kdenlive/MLT7, needs cmake build + Vulkan; GUI-editor bound, not our agent pipeline. No-add.
- Framer (ICLR 2025, diffusion frame interpolation) / FILM (Apache-2.0, TensorFlow) — GPU/heavy stacks, violate CPU-light free pipeline. No-add.
- reelkit (MIT claimed) — already documented no-add earlier today (seek2mp4 cycle).

## Head-to-head (same sample: two moving-shape scenes 540x960 30fps, 0.4s transition, same machine/session)
Metric: per-frame mean-abs-diff (gray 135x240); spike = max MAD in transition window / median MAD outside; freeze = window frames MAD<0.3.
| method | spike | freeze | render | install | mid-frame visual |
|---|---|---|---|---|---|
| hard cut (baseline) | 60.7x | 1 | 1.1s | 0 | jump |
| ffmpeg xfade fade (incumbent) | 7.0x | 0 | 1.3s | 0 (ffmpeg 90) | clean crossfade, double-shape ghost |
| gl-transitions Morph (MIT) | 9.3x | 0 | 16.6s wall strip (1.0s CPU, SwiftShader+virtual-time) | 30MB npm | displacement fringing (colored edges) |
| ffmpeg minterpolate morph scd=none | 15.7x | 0 | 11.4s / 12 frames half-res | 0 | best shape blend circle->square, mild ghost |
| gl-transitions CrossZoom (MIT) | 36.6x | 0 | same host | 30MB | blurry zoom rush |

Traps measured: (1) minterpolate default scene-cut detection duplicates frames (freeze 10 + spike 32) — `scd=none` mandatory for morph use; 2-frame input yields 0 output, pad a duplicate end frame. (2) gl-transitions GLSL declares its own param uniforms — redeclaring them = compile error = white frames. (3) headless screenshot strip caps ~8192px height — 2-column grid used. Endpoints exact: progress 0/1 frame means match source A/B exactly.

## Verdict
- gl-transitions 76 -> 75 TESTED_NARROW: render now proven headless CPU (SwiftShader), endpoints exact, 501 MIT transitions — but Morph fringes, CrossZoom spikes 36.6x, host friction real; does NOT replace ffmpeg xfade (7.0x spike, 1.3s, zero install) for seamless scene joins. Use only for a deliberate stylized transition (≤0.4s, never as fake motion per owner ban), per-file license check.
- Seamless morph recipe recorded: minterpolate `mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none` + padded end frame; ~0.95s/frame at 540x960 — budget ~4x at 1080x1920 (unmeasured).
- Synthetic shapes only; real 3D-film scenes + peer «الصور» judgment still required before production use. Rollback: remove isolated /tmp install; pipeline unchanged.
