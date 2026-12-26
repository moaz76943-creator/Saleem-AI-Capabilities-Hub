# RESULTS 2026-12-26 — editing/transitions: micro-hitch gate

Candidates (live search 2026-12-26): ffmpeg `mpdecimate` documented
no-add — already inside ffmpeg TESTED 90, and measured on the planted
set below its dropped-frame count cannot separate a defect from
intentional stillness (hitch 8 dropped vs static shot 59, on-twos 90,
loop tail-hold 11, good/slow-pan 0) and reports no location/duration
verdict; it is a destructive decimator, not a QC gate. vid-fp
(duplicate-video finder, keyframe fingerprints) wrong domain — finds
duplicate files/clips, not in-file frame stalls. media-os ffmpeg-detect
skill = freezedetect wrapper, same >=1.5s blind spot. YouTube metadata
(8 videos) gaming-stutter noise, nothing above current stack.

Gap proven: a single 0.3s identical-frame run at 3.0s inside a moving
scene (render hitch / duplicate burst / AI-clip stall, CFR timestamps
correct) passed frame_timing PASS, shot_edge PASS, seam PASS.
freezedetect needs >=1.5s; stepped_animation needs >=8 cycles/40%
coverage; shot_edge watches edges only.

Built system-gate/hitch_guard.py (independent, MIT, ours): decode
54x96 gray at native fps (resampling invents duplicates at 24fps),
caption band y62-82% excluded, per-frame MAD. Held = MAD <=0.05
(planted held <=0.002, slowest legal pan min 0.53, moving min 1.17).
Defect = held run >=0.16s with motion median >=0.5 over 0.5s on both
sides and no cut touching the run; cut-bounded runs noted as static
shots, head/tail runs noted as edge holds (loop tail exempt, a
1-frame after-window false-fired the first version — fixed by
requiring >=60% window evidence each side). Fail-closed on unreadable.

Head-to-head planted (270x480 30fps): good PASS, hitch 0.30s FAIL
exact 3.00-3.30s, hitch 0.13s PASS (below threshold by design),
static shot PASS noted cut-bounded, slow pan PASS, on-twos PASS,
tail-hold PASS noted file-edge, missing file FAIL closed.
Old guards on hitch 0.30s: frame_timing/shot_edge/seam all PASS blind.
Real honey v1/v2/v6/v7: PASS 0 defects (v2 static-shot runs noted,
motion medians ~0.01 correctly not defected).
Limits: hitches <0.16s, or inside near-static scenes (motion median
<0.5), pass by design — freeze/shot_edge own those. Registry
unchanged at 309 (gate, not a candidate add); validate OK.
