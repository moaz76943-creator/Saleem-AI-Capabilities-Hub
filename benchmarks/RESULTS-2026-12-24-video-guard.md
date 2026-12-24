# Video guard simulation — 2026-12-24 (cycle 13:26, video-generation)
Capability 2+4: hook frame already moving, scene meaning changes every ~2s; a generated clip must not enter a Reel static, frozen or black-headed.
- 40 good synthetic clips (540x960, 30fps, 4s, moving subject + hue scene change at 2s, varied colors/speeds): 0 false positives.
- 10 planted defect types caught each: landscape aspect, low width 270, static, freeze after 1s (9/11 sampled steps still), 1s black head, 1s too short, 8fps, blown white, near-black, unreadable file.
- Speed: ~2.8s/clip after downscaling freeze/black detection to 270px wide (verdicts re-checked on good/freeze/black-head samples).
- Limit: synthetic only; beauty, meaning, anatomy, safety and music-in-audio are human/peer gates (audio track is flagged, not judged). Open video models stay GPU-bound and untested on CPU; this guard checks output from any source.
- agnix v0.66.2 resolved same cycle: musl binary sha256 verified against release file; synthetic broken SKILL.md = 2 errors + 1 info, clean skill = 0 issues, our own capabilities skill = true positive (missing YAML frontmatter), 0.09s/run. TESTED 76 narrow; never --fix-unsafe, telemetry is opt-in.
