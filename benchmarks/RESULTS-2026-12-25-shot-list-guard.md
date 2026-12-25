# Editing cycle 2026-12-25 12:14 — shot-list guard; modcluster scenecut REJECTED head-to-head

Axis: editing/transitions. Gap: cut_guard checks the PLAN; nothing verified the
RENDERED file's actual cuts vs plan, shot durations vs GOLDEN band (1.8-2.5s),
or 1-frame flash frames.

## Live candidates (searched 2026-12-25, none in registry before)
- **modcluster-video-suite scenecut.int8.onnx** (HF davolu, Apache-2.0 LICENSE read,
  1.35MB, sha256 f549e63a…408; runtime vsuite.py read before running: numpy+onnxruntime+ffmpeg,
  no network) — TESTED head-to-head, REJECTED below.
- snipcut (PyPI) / nouclip / clipcut: silence jump-cut editors, duplicate of
  auto-editor TESTED 84 + ffmpeg silencedetect; GUI/talking-head oriented. Documented no-add.
- OmniShotCut (MIT, 52.8M params v1.5): heavy transformer for a signal scdet
  already gives exactly on our files. Documented no-add.
- TransVLM/PERSIST: paper-stage, weights unreleased/research. Documented no-add.

## Head-to-head, same planted sample (12s 540x960@30, numpy-generated)
Truth: hard@2.0, subtle hard@4.0, dissolve 6.0-6.5, flash frame@8.0 (negative),
hard@8.5 (pan start), pan 8.5-10 (negative inside), hard@10.0.
- ffmpeg scdet thr=5: [2.0, 4.0, 8.5, 10.0] exact + flash@8.0 as false cut. Dissolve missed.
- ffmpeg scdet thr=10: only [8.0, 8.5] — misses subtle/real cuts. thr=5 governs.
- modcluster (thr 0.5, min_gap 0.5s): 10 events — gradual halos ±0.6s around
  every hard cut, flash split into 2, pan fired. Hard class alone: exact cuts
  (each with -0.07s pre-echo) + flash 8.13/8.33 + pan 8.8 false. Gradual class:
  31 runs on planted, 66 runs on honey-golden-v2 (in-shot 2.5D motion) — unusable
  as dissolve gate on our style. 1.25s/360f planted, 10.6s/774f honey (2 threads).
- Dissolve MAD ~1.1 vs honey in-shot motion MAD 1.7-6.7: no mid-band threshold
  separates them. Gradual detection excluded by measurement, not by omission.
Verdict: modcluster REJECTED (equal hard cuts, worse false alarms, gradual noise;
upstream data licence chain ClipShots/AutoShot/Pexels also unclear for weights).
scdet thr=5 stays primary; PySceneDetect TESTED 82 unchanged for offline analysis.

## Applied: shot_list_guard.py (ours, templates/editing + system-gate copy)
Rendered-file gate, fail-closed exit 1: scdet thr=5 cuts vs optional plan JSON
(±0.15s, extra/missing cut defects), shot durations vs band (default GOLDEN
1.8-2.5s; first/last exempt from min), flash frames (luma spike >40 returning
<10 next frame) reported as defect and removed from cut list.
- Planted + correct plan: cuts exact, flash@8.0 caught, dissolve-spanning shot
  correctly long. Wrong plan: missing@6.0 + extra@8.5 both caught.
- Real honey-golden-v2: 11 cuts = 12 shots (matches plan count), no flash;
  durations expose 4 shots >2.5s (3.07/3.27/3.53/2.77) + 3 internal <1.8s —
  outside GOLDEN band, a real defect no prior guard reported.
Registered shot-list-guard-check TESTED 80. Rollback: delete file, no state.
