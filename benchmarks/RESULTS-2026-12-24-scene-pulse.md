# Scene pulse checker — simulation 2026-12-24 (cycle 07:26, motion-graphics)

Capability 4 (scene meaning changes ~every 2.5s). Tool: `templates/motion-graphics/scene_pulse.py` (stdlib+ffmpeg, MIT ours). Samples 2fps 54x96 gray, pulse = mean abs frame diff >= 6, dead zone = longest gap without a pulse (reject > 4s), slideshow risk flag.

Synthetic rendered videos (ffmpeg lavfi-style raw frames, 30s):
- good (scene flip every 2.5s + moving box): PASS, 39 pulses, longest gap 2.5s
- planted dead zone frozen 10-18s: FAIL, gap 8.0s window [10.0, 18.0] exact
- full slideshow (static): FAIL, 0 pulses, gap 30s
- slow zoom (bright square grows slowly): FAIL, 0 pulses, mean diff 1.07 — zoom-on-still correctly rejected
- random noise every frame: PASS (59 pulses) — documented limit: pixel change is not meaning; busy background can pulse without comprehension. Human/peer + retention-exit analyzer remain gates.

Unit simulation on diff series: 300 good series 0 false positives; 300 planted 9s dead zones detected 300/300.

Verdict: TESTED 80 narrow (rendered-file dead-zone/slideshow/zoom gate). Next: run on a real Reel before scheduling and tie its dead window to the retention exit point.
