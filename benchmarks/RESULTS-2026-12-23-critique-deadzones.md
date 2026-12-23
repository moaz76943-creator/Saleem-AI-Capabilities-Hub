# Critique dead zones + hook motion — 2026-12-23 19:26 cycle (reels-critique-repair)

Capability served: 5 (retention measurement / exit point) + 4 (meaning change ~2s) + 2 (hook first 2s).
Gap: reels_critique.py counted semantic changes but never localized WHERE a viewer
would exit, and semantic events lag by the 2s comparison window so a static hook
was invisible until 4s.

Change (scripts/reels_critique.py, ffmpeg+stdlib only):
- hook_motion_0_2s: aHash+mean distance frame0 vs 1s/2s; <6 = static-hook defect + repair.
- dead_zones_s: gaps >3.5s between semantic changes (incl. start/end) with
  midpoint repair suggestion. Zone bounds approximate (2s event lag).
- freeze+scene merged into one decode (split filter); output verified identical
  to the two-pass version on the same proxy (scene>0.35 still misses later cuts,
  aHash covers them — known blindness, unchanged).

Simulation A/B, unified proxies 540x960 12s, flat colours + 220Hz tone:
- good (scene every 2s): sem [2,3.5,5,6.5,8,9.5], hook 22, dead [] — no new defect.
- dead middle (static 2-10s): dead zone 3.5-10.0s gap 6.5 localized, repair at 6.8s.
- static hook (static 0-4s): hook 0 caught + dead zone 0-4s, repair at 2.0s.
- Flat-colour proxies trip freezedetect and loudness by construction; not scored as quality.
- Critique wall time 12s proxy: 19.2s/20.1s before merge -> 17.1s/9.9s after (variance high).
No retention/virality claim: zones are predicted exit points to compare with real platform data.

Pending resolved before any addition: moviepy TESTED 72 (isolated venv 269MB,
moviepy 2.1.2; 12s 540x960 6-scene render 5.5s RSS 111MB; output passed critique
sem [2,3.5,5,6.5,8,9.5] hook 22 dead []; Arabic TextClip shaping unverified;
ffmpeg stays primary). Pending 80 -> 79 = new ceiling.
Blocked this cycle: tesseract-ocr (no apt package lists, no ffmpeg OCR filter),
reelbench-skills clone timed out 90s — both stay candidates, no removal.
Discovery: github_stars reels-critique-repair returned only already-registered
rea-video/PySceneDetect/reelbench + documented VideoPipe/claude-real-video/
claude-video-vision; no weaker addition. DAILY_TOP 2026-12-23 already current.
