# video-qa-mcp (motion/facts critique gate) — rank #53 overall

- **ID:** `video-qa-mcp` · **Type:** CLI · **Status:** TESTED · **Score:** 79
- **Domains:** reels, quality-gates, reels-critique-repair · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** Zero-dependency Node CLI+MCP over ffmpeg/ffprobe: static-span/sparse-windows, uniform-drift (frame-diff CV), crowded moving blocks, mid-film black, silent/quiet audio vs -14 LUFS, platform safe-zone edge intrusion, hook/attention/cover probes, facts unverified-number check, blind-review pack.
- **Official source:** https://www.npmjs.com/package/@suan-11/video-qa-mcp
- **License:** MIT (LICENSE in npm tarball verified 2026-12-25; 430KB unpacked, zero dependencies, no install scripts, no network in source) · **Commercial rights:** MIT, commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas; ~15-45s/file frame sampling
- **Platforms:** Linux (Node+ffmpeg) · **Hardware:** light CPU (ffmpeg sampling)
- **Install:** isolated: npm pack @suan-11/video-qa-mcp@0.5.0, run bin/video-qa-mcp.mjs directly; no global install
- **Recommended for:** final critique gate on exact mp4 (uniform-drift/crowded/sparse/safe-zone); facts check of every number in captions/script before render
- **Avoid when:** as sole quality judgment or scheduling score
- **Known limitations:** complements, never replaces frame_guard/hook_check/splice_guard/shortform-qc/caption_guard: no blur/block/contrast, hook onset/loop, splice, color-tag or caption-text rules; crowded/uniform thresholds are heuristics (finish/reflex tiers, waivers); peer alsuwar score remains scheduling gate; slow ~15-45s/file: final gate only, not per-render loop; young 0.5.0 single-maintainer; pin version, re-verify on update
- **Alternatives:** primary=our guard suite + shortform-qc (wider on visual/audio defects, blind to uniform-drift/crowded-blocks/facts-numbers) · secondary=motioneyes (MIT pacing/flicker, heavier OpenCV+SciPy, untested); SteadyFrame rejected AWS/Bedrock-bound · offline=manual frame-diff CV script
- **Fallback:** Drop it; guard suite unchanged. · **Rollback:** Delete unpacked tarball folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-25-video-qa-mcp.md: static+silent 3/3, black-mid exact 3.00-3.53s, good sample exit 0 no false defect, facts caught hallucinated 87 (verified 1/2), real bubble-sphere Reel flagged uniform_drift CV0.28 + crowded_blocks 16 · **Security:** REVIEWED: source audit no network URLs, spawns ffmpeg/ffprobe shell:false · **Next review:** 2026-12-31
- **Last activity:** 2026-12-25 · **Example:** node bin/video-qa-mcp.mjs check reel.mp4 --platform reels --strict --json; node bin/video-qa-mcp.mjs facts FACTS.md captions.srt --strict

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
