# RESULTS 2026-12-26 mid-shot seam gate (editing/transitions axis)

Live search: video-seam-checker (github.com/Rhodri-hc/video-seam-checker,
MIT, created 2026-12-17) is new and not in the registry — it inspects the
six frames around a cut/AI extension and reports luma YDIF ratio vs the
median of the other five (demo: 24px extra displacement = 13.00x vs 1.00x
clean). Not adopted as a tool (Go binary, single-cut manual inspection,
no plan/caption awareness; WIP cap 46/46 full) — documented no-add.
faceless-shorts (MIT, 17 ffmpeg transitions) rejected: Ken Burns
zoom-on-still core is banned format, Edge-TTS/Pollinations routes, and its
"verified to boost retention" claim carries no data. ffmpeg-mcp verdict
stands (documented 2026-12-25). video-agent's J/L split-edit lesson does
not transfer: our voice is continuous and B-roll cuts mid-sentence by
design; its uniform-shot-length warning is factory-locked (1.8-2.5s).

Gap the seam idea exposed in ours: shot_list_guard sees hard cuts (scdet
thr=5) vs plan, shot_edge_guard sees held edges, shot_variety_guard sees
fake/reused shots — none sees a subject teleporting INSIDE one shot
(AI-clip extension, spliced render, loop seam) on a textured photo
background, where scdet stays silent.

Applied independently in system-gate/seam_guard.py: caption-band-excluded
(y62-82%) frame MAD at 135x240; defect = single-frame spike MAD>=8 and
>=3x local median (+-0.5s, spike neighbourhood excluded), MAD<25 (above =
hard cut, shot_list domain; planned cuts excluded +-0.1s), next-frame MAD
< half the spike (sustained = real fast action). Calibration on real
honey v2/v6/v7: in-shot MAD median 2.0-2.9, p95 4.4-10.5, cuts 31-68.

Head-to-head (same planted files, seam_guard vs scdet/shot_list):
- Textured background, hero 110px@270w teleport 30/45/60px: seam FAIL
  exact t=1.5s (MAD 9.7/14.1/17.0, local ~0.5-0.7) — scdet [] missed all.
- Flat background teleport 60px: seam FAIL; scdet caught it only as
  extra_cut when a plan was supplied.
- Legal cases PASS both: smooth motion, small HUD badge pop-in, hard cut
  to new scene, sustained fast action (8px/f).
- Real honey-golden v1/v2/v6/v7: seam PASS, 0 false positives.
Limits (honest): 15px hero jump and 40px jump of a small 60px subject
pass undetected (MAD below floor 8); loop-reset with MAD>=25 is left to
scdet extra_cut. Threshold calibrated on one real family (honey) +
planted cases; re-check on first non-honey GOLDEN render.
Registry 305 unchanged, validate OK, golden 9 pass. Factory lock unchanged.
