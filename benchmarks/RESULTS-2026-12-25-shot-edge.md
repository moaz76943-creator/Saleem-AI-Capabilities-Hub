# editing/transitions: shot-edge stillness guard + bg-continuity killed (2026-12-25)

## Live search (axis: editing/transitions)
- FilmLab lab_look_match (MCP, glama listing): colour-continuity vs a
  reference shot at ORB-matched scene points, thresholds 8 mired /
  L* 4 / dE 3; warns image-wide statistics measure framing, not grade
  (up to 5000K apart with no grade change). Documented no-add (cap
  full, MCP service, matched-point method needs same scene).
- Ultimate-Video-Editing-Skills scene-matching.md: exposure ->
  temperature -> saturation -> curves order, ffmpeg normalize for
  histogram matching. Documented no-add (advice file, no test).
- ffmpeg deflicker (dev.to measured 2026-12-13): jitter 6.8->0.85,
  bends intentional fades, no enable= timeline. Already in ffmpeg
  TESTED 90; repair only, our motion_guard owns flicker detection.
- ffmpeg-skill: already QUARANTINED (owner approval), not retested.

## Killed by measurement: background-colour continuity gate
Border-band median RGB per shot, CIE76 dE between consecutive shots,
on honey-golden-v1/v2 + honey-reference-en-v4: bg jumps 0.6-48.7 dE
on normal cuts (subject fills frame, dark HUD scene vs honey scene,
0.5s HUD pops). Exactly the FilmLab framing trap: a dE threshold
either false-fires on every real Reel or catches nothing. Killed;
whole-frame jumps no better (0.4-60.2). Cut-inside-word gate also
rejected by design: GOLDEN B-roll cuts mid-sentence routinely, only
audio splices mid-word are defects (splice_guard owns those).

## Gap: dead shot edges
A moving shot still in its first/last 0.4s (2.5D move ended early,
editor held; or move starts late after cut) passes scene_pulse
(2fps/4s gap), freezedetect (>=1.5s), motion_guard, shot_list.
Calibration (10fps 54x96 MAD): honey v1+v2 moving shots first04
>=1.30, last04 >=1.81, mid >=3.91; whole-static v2 shot 1.9-5.0s
mid 0.08 (noted, freeze/hook guards own it).

## Fix: shot_edge_guard.py (templates/editing + system-gate copy)
Cuts MAD>18 merged >=0.9s or --plan; shot >=1.2s defect when
mid MAD >=1.0 and edge04 MAD <0.6 and <20% of mid; last shot's
last edge exempt (loop hold); static shots noted not defected.

## Head-to-head, same planted sample (gen.py, goal hidden_files
## reels-tools-research/2026-12-25-2214-editing)
- Defect video (good / move-then-hold0.6 / hold0.6-then-move / good):
  OLD shot_list PASS, scene_pulse PASS (gap 2.0s), motion_guard PASS
  -> NEW FAIL both: shot2 dead_end last04 0.00 mid 1.12, shot3
  dead_start first04 0.00 mid 1.59.
- Good video: PASS. Real honey-golden-v1/v2: PASS, 0 defects,
  v2 static shot noted. Factory lock unchanged; pre-scheduling gate.
Next axis: clean SFX.
