# Frame-quality guard (blur/block/caption-contrast) — 2026-12-24 (measurement/critique axis, 18:14)

Gap found in library first: no blur/sharpness, blockiness or caption-band
contrast measurement anywhere (search: blur/sharpness/contrast/readability
= 0 of 257). video_guard used width<540 as the only sharpness proxy;
caption_guard checks the ASS file, never burned pixels vs scene;
hook_check checks top-band std on frame 1 only. A soft/upscaled/
over-compressed Reel, or white captions over a bright scene, passed all.

Live search candidates, head-to-head:
- pyiqa / IQA-PyTorch (BRISQUE/NIQE/MUSIQ): REJECTED — PolyForm
  Noncommercial + CC BY-NC-SA 4.0 weights (verified on PyPI/repo README),
  torch-heavy. Fails commercial gate regardless of quality.
- Netflix CAMBI/libvmaf (BSD+Patent): banding only, not in our ffmpeg
  9.1 build (only vmafmotion), C build for one artifact. DEFERRED.
- VQTools (2025-08, young): wraps the same NC/heavy models. REJECTED.
- ffmpeg blurdetect/blockdetect (in FFmpeg >=5.1, already in our TESTED
  ffmpeg 90, unused): no-reference, zero install. ADOPTED as gate core.
- Laplacian variance (classic OpenCV blur test, stdlib here): REJECTED
  by measurement below.
- WCAG worst-cell caption contrast (4.5:1 normal / 3:1 large bold,
  worst cell not frame average): ADOPTED, stdlib.

Unified sample (1080x1920, same edge-rich scene + variants; grain/crf45/
upscale/flat re-encoded veryfast/ultrafast after default-preset timeout):
  sharp        blur 4.43 block 10.46 lapvar 1654.9 caption-worst 3.62
  diagram      blur 5.03 block 26.11 lapvar  213.9 caption-worst 4.58
  spheres(3D)  blur 4.77 block  2.04 lapvar   19.1 caption-worst 1.88
  blur sigma2  blur 8.67 block  5.45 lapvar  257.6
  blur sigma5  blur 12.95 block 3.86 lapvar   33.4
  upscale270   blur 8.47 block  4.96 lapvar  209.4
  crf45        blur 6.65 block 51.69 lapvar  918.6
  grain        blur 3.07 block  1.34 lapvar 2347.9  <- noise masks blur
  flat pale    blur NaN  block  NaN  lapvar    0.0  caption-worst 1.30
  bright band  blur 4.41 caption-worst 1.10
Laplacian kills itself: sharp smooth spheres 19.1 < blurred detail 33.4.
blurdetect separates cleanly: sharp 4.4-5.0 vs soft >=8.5 (defect >7,
warn >6, or >30% sampled frames >7). blockdetect: crf45 51.7 vs sharp
<=26.1 flat diagram (defect >40, warn >32). Scale-dependent score:
measure at native resolution, never downscaled.

Built templates/quality-gates/frame_guard.py (stdlib+ffmpeg, fps=2 sample):
blur + block + caption-band (y68-80%, 6x2 cells) worst-cell WCAG, outline
credited per-cell (text or outline edge). Verified: sharp/diagram PASS;
spheres caption DEFECT 1.88 -> PASS with --outline 000000 (surround
4.97); blur2/blur5/upscale DEFECT soft; crf45 DEFECT block; flatpale
DEFECT NaN+contrast; brightband DEFECT 1.10. Real files PASS: symbolic-3d
sample blur 4.41, libass-karaoke sample blur 3.93. Exit codes verified.
Limit: grain passes (blur 3.07) — documented, human/peer eye still gates.
Registered frame-guard-check TESTED 80. Rule: every rendered Reel runs
frame_guard with its caption text/outline colours before peer judging.
