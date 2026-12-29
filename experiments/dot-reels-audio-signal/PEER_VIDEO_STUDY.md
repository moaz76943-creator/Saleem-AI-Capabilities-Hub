# تجربة تعلم من أعمال متعددة — متابعة 2026-12-22
No private media, identifiers, conversation excerpts, or account metadata included. Only aggregated measurements and original diagnostic code.

## What was observed
- 10 privately authorized exports decoded and sampled at 0.1, 1.2, 3.1, 8, 16, 24 seconds (clamped to actual runtime); 60 images inspected. 7 cultural/science videos 30–38.77s, 3 language videos of 10.5s.
- Coherent lighting, tangible material, close-ups and familiar objects are the strongest visual lessons. Start with an observable everyday phenomenon, switch to its internal mechanism, and finish with a practical takeaway. Avoid copying source media or treating lighting alone as story.
- Six openings looked very similar at 0.1/1.2/3.1s despite changing frame metrics. The old detector cannot rule out an almost-static subject, pan/zoom or caption-only movement. One had six low-change segments but still passed the original duration/2.5s rule. Neither a pass nor audio signal proves creative quality.
- The original duration rule falsely rejected three 10.5s LANGUAGE clips. The owner rules separate language >=10s from cultural >=25s. New optional analyzer keeps legacy cultural default and adds explicit profile flag and labels large frame changes as candidates, not verified cuts. All three real language clips now pass only the duration criterion. 3/3 new unit tests.
- A limited global translation/zoom residual detector was attempted. Synthetic fixtures passed: identical, translated globally, local foreground changed (3/3). Real test on one nearly-static opening returned 0 camera candidates over 59 pairs, a false-negative/insufficient evidence; real moving mechanism returned 4 over 54 pairs. Do NOT use as approval gate. Fine sub-pixel movement, text overlays, rotation and parallax need separate research. Status EXPERIMENTAL, 61/100 = 20/40 correct/useful within scope + 22/25 reproducible + 12/20 practicality + 7/15 diagnostic limitations. No claim of verified foreground semantics.
- Blender lighting/material comparison: first 432x768 Eevee still 50.77s including setup, droplets looked opaque and framing poor. Cycles CPU with 24 samples completed same dimensions in 6.24s after disabling unavailable OpenImageDenoise (build error). Transmission looked closer to water but visible noise and wide framing are unresolved; don't batch render a full clip before qualifying look/motion. Neither is an approved film. The measured first frame is not a steady-state per-frame speed comparison.
- No listening verdict, no audience metrics, no publishing. Different projects' audio and aspect rules must not be conflated; a passed signal test is never spoken voice approval.

## Reproduce
Run `python3 -m unittest discover -s experiments/dot-reels-audio-signal -v` (9/9 local).
Run `python3 experiments/dot-reels-audio-signal/analyze_reel_profile.py FILE.mp4 --profile language` or cultural (default).
Run `python3 experiments/dot-reels-audio-signal/motion_residual.py FILE.mp4` only for comparison/diagnosis, not approval.
All scripts run locally, no network, no uploads. Pillow+NumPy+FFmpeg. New profile and residual are separate experiments, no changes to existing analyzer or production workflows.

## Next test
Use a physically rendered material model + active object animation in a real environment, not repeated flat diagrams. Render first 2–3s and compare multiple hooks at phone size before spending resources on full output. Evaluate free CPU engine choices by timed render and perceptual result. Arabic audio remains a separate blocked gate; no Piper/Tiny Voca or unverified voice.