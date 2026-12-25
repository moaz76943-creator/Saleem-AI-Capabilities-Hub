# takecheck 0.1.0 — measurement/critique axis, 2026-12-25 08:44

Candidate: `takecheck` 0.1.0 (PyPI, MIT LICENSE in wheel read, 35KB wheel,
deps numpy+PyYAML only, source audit: subprocess = ffmpeg/ffprobe only, no
network/eval). Spec-driven take QC: frozen / duplicate-replay / blank /
flicker / motion / subtitle-residue / audio. Gap it targets: non-consecutive
duplicate-frame replay and luma flicker — neither measured by frame_guard,
hook_check, shortform-qc or video-qa-mcp.

## Planted sample (540x960, 30fps, 4s, same base clip)
Variants: good, flicker_mild (±18 luma = 14% swing), flicker_strong (47%),
dup_replay (frames 60-74 = copy of 0-14), frozen (1s hold), black_flash
(3 black frames), subtitle_bar (white bar bottom band).

| spec | good | flicker_mild | flicker_strong | dup | frozen | black | subtitle |
|---|---|---|---|---|---|---|---|
| default (flicker 0.35, frozen 200ms) | FAIL frozen (false) | FAIL frozen only — flicker MISSED | FAIL both | FAIL dup exact 14/106 first 2.00s | FAIL 1033ms | FAIL blank exact 1.93-2.03s | FAIL subtitle 100% |
| calibrated (flicker 0.08, frozen 500ms, subtitles allowed) | **PASS** | FAIL flicker 14.1% | FAIL 46.0% | FAIL | FAIL | FAIL | n/a (captions burned = allowed) |

Default thresholds are unusable for Reels: 35% flicker limit misses a visible
14% swing; 200ms frozen false-fires on slow subject over static background
(pHash on 32x32 thumbnail, circle moves 3px/frame at 540w).

## Real Reel (metal-cold-en-v1, 1080x1920, 29.77s, 893f, 20.7s runtime)
FAIL frozen (19 stretches, longest 3.9s), duplicate 3/112 = 2.7% first 14.30s,
flicker 10.3% at 19.33s; blank/motion/audio PASS (audio -14.2 LUFS matches
our gate). Ground-truth frame diffs: during "frozen 0.00-3.43s" frames change
MAD 6.0, 10.6% pixels >10 — frozen is a FALSE POSITIVE on our style (slow
subject, static background, coarse pHash). Flicker window at 19.33s coincides
with a scene change (luma 63.6->88.2, MAD 40.7) — cut-unaware, false positive.

## Verdict: TESTED_NARROW 74, complementary only
- Adopt signal: **duplicate-replay** (exact on planted, new vs all our guards)
  and blank/audio summary. Run with calibrated spec; treat frozen/flicker as
  advisory only until reimplemented cut-aware with changed-pixel ratio
  (hook_check method) — do not gate scheduling on them.
- Subtitle-residue check only for clean masters before caption burn-in;
  final Reels must set `subtitles: allowed`.
- v0.1.0, single maintainer — pin version, isolated run, no global install.
- Head-to-head: vs video-qa-mcp 79 (wider, no false frozen on good sample)
  and shortform-qc 78 — takecheck narrower and noisier, but only source of
  duplicate-replay measurement. Not a replacement for either.

Test artifacts: goals/goal/hidden_files/reels-tools-research/2026-12-25-0844-measure/
(test_takecheck.py, spec_reels.yml, per-variant JSON).
