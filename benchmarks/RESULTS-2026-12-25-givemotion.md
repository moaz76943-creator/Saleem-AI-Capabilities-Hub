# RESULTS 2026-12-25 — templates/skills/MCP axis: givemotion vs vawe

## Candidates found live (GitHub search 2026-12-25)
- givemotion 0.1.9 (MIT, npm) — HTML-in MP4 engine for agents, zero npm deps, blocks/captions/check/review/analyze built in.
- LeClap @leclap/cli 0.13.0 (MIT) — JSON template → FFmpeg + MCP. Isolated install ran, but its scaffold output failed the execution-risk check; stopped, content not opened/executed further, NOT adopted.
- Clipframe (MIT claimed) — not on npm (404); git-only install, no pinned release. Rejected this cycle: no verifiable pinned artifact.

## Head-to-head (same job: 2s vertical hook, first-frame + 2s prototype)
| | vawe 2.0.1 (incumbent, 2026-12-24) | givemotion 0.1.9 (2026-12-25) |
|---|---|---|
| Install size | 62MB + ~413MB Chrome cache | 2.7MB, zero deps (reuses existing Chrome via GIVEMOTION_CHROME) |
| Render | 75s → 540×960 draft (ship gated by critique+owner approval) | 39.7s → full 1080×1920 30fps, 2.000s h264, no gate |
| Pixel throughput | ~0.52 Mpx/s | ~3.1 Mpx/s (~6x) |
| Frame check | Arabic RTL correct (draft) | English hook correct, word-rise motion visible frame 5→45, no clipping |
| Extras | measured advice checks | check/snapshot/review/analyze/captions/words/blocks (22 blocks) — untested beyond render |
| License | Apache-2.0 | MIT, commercial allowed |

## Verdict
- givemotion TESTED_NARROW 76: replaces vawe as the preferred HTML-template track (faster, full-size ungated, far smaller). vawe demoted to secondary (Arabic RTL draft evidence only; English-only production now).
- NOT a 3D-film engine: flat HTML/CSS look — template/hook/caption track only, never a substitute for the 3d-animated-film track.
- Untested: audio mux, karaoke captions block, 30–40s full Reel render time (~10 min extrapolated at 1.5fps — measure before production use), three.js/WebGL scenes.
- Rollback: remove isolated install; pipeline unchanged.
