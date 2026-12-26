# RESULTS 2026-12-26 — editing/transitions: black-segment gate

Candidates (live search): dissect 3.0 (MIT, 69 stars, Claude Code skill;
sfx_sync ±160ms + held_frame forensics) documented no-add — overlaps our
reverse-teacher V2 + seam/shot guards, cap reached; its QC lesson applied
independently below. editast/video-reverse-engineer (MIT) verdict stands
(rejected 2026-12-24 vs scdet). OmniShotCut v1.5 heavy (PyTorch+52.8M
params) documented. OpenCardboard/cutroom talking-head editors, wrong
domain (music beat-sync core). ffmpeg blackdetect/freezedetect QC practice
(framesfield/subnano) confirms the gap: precheck has freeze+silence,
shot_list has 1-frame flash, nothing deterministic catches a multi-frame
black gap, fade-from-black, or baked letterbox in the FINAL mp4.

Applied: system-gate/black_segment_guard.py — one 54x96 gray decode,
caption band excluded. Defects: black_run >=2 frames mean luma <14;
head/tail fade ramp (min<40, span>25, when no black_run); letterbox /
pillarbox bars (8% bands mean<10 while centre>40 in >80% frames).

Head-to-head planted (6s moving gradient base):
- 0.3s black gap mid: shot_list PASS blind (cuts 3.0/3.3 legal) +
  seam PASS blind -> new FAIL black_run@3.00-3.27s exact.
- fade-in from black 0.5s: new FAIL black_run@0.00-0.03s.
- letterbox pad 60px: new FAIL letterbox_bars topbot_mean0.0.
- good moving: PASS. Dark legal scene (min mean 24.1): PASS.
Real honey v2/v6/v7: PASS, min mean luma 38.6/45.9/45.9, 0 FP.
Registry unchanged. Limits: mean-luma only (a mostly-black frame with a
bright hero passes by design); partial fade not reaching <40 min is
legal; wiring into precheck/engine is Muse 4's factory call.
