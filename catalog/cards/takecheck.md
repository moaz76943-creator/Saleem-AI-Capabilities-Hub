# takecheck (duplicate-replay/blank take QC) — rank #102 overall

- **ID:** `takecheck` · **Type:** CLI · **Status:** TESTED · **Score:** 74
- **Domains:** reels, quality-gates, reels-critique-repair · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** Spec-driven (takes.yml) mechanical QC over ffmpeg: duplicate-frame replay (non-consecutive), blank/black frames, frozen, luma flicker, motion, subtitle residue, audio LUFS/peak. Duplicate-replay is a signal none of our other guards measure; frozen/flicker false-fire on slow-subject/static-background Reels and are advisory only.
- **Official source:** https://pypi.org/project/takecheck/
- **License:** MIT (LICENSE in 0.1.0 wheel read 2026-12-25; 35KB wheel, deps numpy+PyYAML, source audit subprocess=ffmpeg/ffprobe only, no network) · **Commercial rights:** MIT, commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas; 20.7s on 29.77s 1080x1920 Reel measured
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** light CPU (ffmpeg sampling)
- **Install:** isolated: pip download takecheck==0.1.0 --no-deps, unzip wheel, PYTHONPATH run; no global install
- **Recommended for:** final critique gate on exact mp4 (uniform-drift/crowded/sparse/safe-zone); facts check of every number in captions/script before render
- **Avoid when:** gating scheduling on frozen/flicker (false positives on our style); default thresholds (35% flicker, 200ms frozen); as sole quality judgment
- **Known limitations:** complements, never replaces frame_guard/hook_check/splice_guard/shortform-qc/caption_guard: no blur/block/contrast, hook onset/loop, splice, color-tag or caption-text rules; crowded/uniform thresholds are heuristics (finish/reflex tiers, waivers); peer alsuwar score remains scheduling gate; slow ~15-45s/file: final gate only, not per-render loop; young 0.5.0 single-maintainer; pin version, re-verify on update
- **Alternatives:** primary=our guard suite + shortform-qc (wider on visual/audio defects, blind to uniform-drift/crowded-blocks/facts-numbers) · secondary=motioneyes (MIT pacing/flicker, heavier OpenCV+SciPy, untested); SteadyFrame rejected AWS/Bedrock-bound · offline=manual frame-diff CV script
- **Fallback:** Drop it; guard suite unchanged. · **Rollback:** Delete unpacked tarball folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-25-takecheck.md: planted 7 variants, calibrated spec good PASS + 5/5 defects FAIL (duplicate exact 14/106 first 2.00s, blank exact); default spec misses 14% flicker and false-fires frozen; real metal-cold-en Reel frozen/flicker false positives verified by frame diff (MAD 6.0 during 'frozen'), duplicate 2.7% new signal · **Security:** REVIEWED: source audit no network/eval, spawns ffmpeg/ffprobe only · **Next review:** 2027-01-01
- **Last activity:** 2026-12-25 · **Example:** python3 -m takecheck check reel.mp4 --spec spec_reels.yml --json out.json  # flicker_max 0.08, frozen_max_ms 500, subtitles allowed

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
