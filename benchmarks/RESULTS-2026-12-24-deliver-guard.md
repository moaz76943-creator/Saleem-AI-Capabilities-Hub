# Deliver guard + reelbench — 2026-12-24 22:26 editing cycle

Capability served: 5 (retention measurement is worthless if the platform
crushes/rotates/rejects the file first) + 4 (measured shot table).

## deliver_guard.py (ours, MIT, stdlib+ffprobe)
Gap: pixel guards never inspect the container. Simulation (ffmpeg
synthetic, ultrafast): 16 clean variants (24/30fps x 4/8Mbps x
44.1/48kHz x mono/stereo, faststart) -> 0 false positives. Planted
defects all caught: yuv444p, mpeg4 codec, starved 0.46Mbps at
1080x1920, HDR bt2020/smpte2084 tags (planted via setparams; plain
-color_* flags did not stick and were re-planted before judging),
rotation metadata -90deg (tkhd matrix patch; ffmpeg 9.1 ignores
-metadata rotate on write), 22050Hz audio, opus-in-mp4, VFR concat
(avg 17.81 vs nominal 30fps). No-faststart = warning only, by design.
Note: mpeg4 plant also tripped starved-bitrate (encoder undershoot
1.30Mbps) — true positive, documented. First sim run at full
1080x1920x16 was too slow on shared CPU and was killed/rebuilt at
540x960 + full-size where the bitrate rule needs width>=1000.
Limit: delivery spec only; thresholds are production rules, not
platform measurement.

## reelbench-skills resolved TESTED_NARROW 76
Apache-2.0. git clone hung >6min (network); codeload tarball 77MB
(demo media). Scripts audited before running: no network, no env,
execFileSync ffmpeg/ffprobe only, rmSync own temp file. Isolated
video-shots seed on synthetic 3-scene 540x960 (cuts planted 2s/4s):
seedCuts exactly [2,4], motion 0 / 0.1 / 2.0 correctly ranking
static red < gradients < testsrc2, 2.5s. Narrow: seed only;
semantic fields are LLM-filled, validate/render untested, zh UI.
Install by copying the skill folder only; never run install.sh
blind; demo media rights not ours. Wider than cut_guard (plan) for
reverse-engineering measured shot tables; does not replace guards.
