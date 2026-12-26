# Frame-timing guard — 2026-12-26 07:44 axis measurement/critique

External candidates: eko/qc, shorts-qc, video-qc-mcp, Choky59/media-qc all
previously documented (verdicts stand, cap full); VideoMetricsLab (MIT,
reference-metric GPU desktop Win/Mac) documented no-add — needs a reference
encode + GPU, wrong scope for pre-publish Reel QC on this VM.

Gap applied independently (media-qc lesson: frame rate from real packet
timestamps, not container average): precheck.py + schedule_gate.py only
check `avg_frame_rate ~= 30`. A VFR encode with dropped frames compensated
by bunched/duplicated frames averages exactly 30 and passed every gate,
then judders on platform re-encode and drifts caption/visual beats.

Built `goals/goal/hidden_files/system-gate/frame_timing_guard.py`:
ffprobe video packet pts (no decode), median interval = nominal; defects
gap >1.5x median (dropped, est. missing count), delta <0.5x median
(bunched), duplicate pts, |first_pts| >0.10s; fail-closed on unreadable.

Head-to-head same sample:
- Planted VFR (90 frames/3.0s, avg_frame_rate=30/1 exactly — old fps_30
  gate PASS blind): new FAIL — dropped_frames@0.967s gap=0.100s (~2
  missing) + duplicate_pts@2.067s x2 (burst frames collapsed by encoder).
- Planted late start (-output_ts_offset 0.3): new FAIL first_pts_offset
  0.300s, sole defect.
- Good CFR 30fps: PASS. Unreadable file: FAIL closed.
- Real honey v2/v6/v7: PASS, 0 false positives, median exactly 30.0fps.

Registry unchanged (internal guard, no new entry; cap full).
Next axis: scheduling/distribution.
