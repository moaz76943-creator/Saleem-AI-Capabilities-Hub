# shortform-qc (pre-publish short-form QC gate) — rank #65 overall

- **ID:** `shortform-qc` · **Type:** CLI · **Status:** TESTED · **Score:** 78
- **Domains:** reels, quality-gates, reels-critique-repair · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** Zero-dependency Node CLI over ffmpeg/ffprobe: -14 LUFS/true-peak, Rec.709 triple-tag+limited range, resolution/fps/duration/A-V sync, exact frame count, duplicated-frame ratio + freezes, SRT readability (42 chars/line, 2 lines, 17 cps), platform safe-zone + license helpers.
- **Official source:** https://www.npmjs.com/package/shortform-qc
- **License:** Apache-2.0 (LICENSE in npm tarball verified 2026-12-24; 48KB unpacked, zero dependencies, no install scripts) · **Commercial rights:** Apache-2.0, commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** light (CPU, mono 48kHz decode)
- **Install:** isolated: npm pack shortform-qc@0.1.1, run dist/cli.js directly; no global install
- **Recommended for:** final pre-schedule gate on the exact mp4 + SRT sidecar; encode with setparams bt709 filter so primaries/transfer tags survive
- **Avoid when:** as sole quality judgment - beauty/meaning/voice remain peer (alsuwar) gate
- **Known limitations:** complements, never replaces frame_guard/hook_check/splice_guard: no blur/block/contrast, hook onset, black-head, splice or meaning judgment; SRT only (our karaoke is ASS - export SRT sidecar for cps check); safe-zone helper not yet exercised; young 0.1.1 single-maintainer package; pin version, re-verify on update
- **Alternatives:** primary=our guard suite (frame/hook/splice/video guards) - wider on visual defects, blind to Rec.709 tags/frame-count/dup-ratio/SRT-cps · secondary=video-qc-mcp / vdi (documented 2026-12-24, untested, heavier MCP surface) · offline=manual ffprobe + loudnorm
- **Fallback:** manual waveform scrub at cut points. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-shortform-qc.md: defect sample 4/4 planted caught (loudness -51.75, freeze ratio 0.994/6s, SRT 62cps, missing color tags); good sample exposed real defect in our encode (color_primaries/transfer unknown despite output flags) fixed by setparams filter, then all PASS exit 0 · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** node dist/cli.js reel.mp4 --format 9:16 --duration 35 --srt reel.srt --platform tiktok,youtube,instagram (exit 1 on any FAIL)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
