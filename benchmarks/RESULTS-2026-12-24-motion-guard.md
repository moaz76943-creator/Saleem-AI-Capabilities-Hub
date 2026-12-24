# Motion guard (strobe/stutter) + Qdrant — 2026-12-24 (motion-graphics cycle 19:26)

Capability served: 4 (scene meaning changes ~every 2.5s, real motion not
broken motion). Gap: scene_pulse/beat_cadence prove change exists, not
that motion is clean — strobe flicker and freeze-burst render stutter
passed every gate.

## Implemented (ours, MIT, stdlib+ffmpeg)
`templates/motion-graphics/motion_guard.py`: 10 fps 54x96 gray samples.
Defects: >3 sign-reversing luminance flashes/sec (|delta|>=15);
>=4 freeze-burst cycles (diff<1.0 for >=0.3s then diff>=20).

## Simulation (synthetic — not viewer evidence)
- 300 clean series (smooth drift + 8-14 persistent scene cuts):
  1 false positive (random opposite cuts clustered <1s = genuinely
  flash-like montage, documented).
- Planted strobe (10 flashes/s) and stutter (20 cycles): both caught.
  Single cut and two cuts in 1s: pass.
- First generator made cuts single-frame spikes (140/300 flagged) —
  that is a flash by definition; generator fixed to persistent cuts
  before judging, thresholds unchanged.
- Real ffmpeg clips: moving gradients PASS (0 flashes); 10 Hz
  black/white strobe FAIL (28 flashes, worst 10/s).
Limit: global luminance only — a small flashing element can hide;
thresholds are production rules, not a medical photosafety verdict.

## Pending resolved before adding: qdrant TESTED_NARROW 72
Official v1.21.0 musl binary isolated in /tmp (gnu build needs
glibc 2.43, absent here — documented; musl sha256
3d31e85e54cf6e461680dafdbe7d45ac6e16635ba6e7fa721e1b65c707d03e69,
telemetry disabled, localhost only, deleted after): collection
dim4 cosine, 3 points with Arabic payloads, search ranked exact
(1.0 / 0.994, Arabic payload intact), delete OK, graceful exit.
Startup to ready ~31s under CPU throttle. Wider than ripgrep/
sqlite keyword search for semantic dedupe, but needs a separate
embedding model (own license gate) and a running server — keyword
stays primary until a semantic gap is measured. audar-tts stays
human-listening gated; edge-tts retest blocked (TLS to Microsoft
service fails here, venv deleted, stays UNDER_REVIEW, no removal);
tesseract-ocr apt packages unavailable in this env, stays pending.
Pending 64->63, cap 65->64.

## Live search
github_stars motion-graphics: hyperframes/manim/anime registered;
motiondivision/motion (MIT, React) duplicates anime-js for our
render path — waitlist, no addition (cap only decreases).
daily_top_tools already updated today.
