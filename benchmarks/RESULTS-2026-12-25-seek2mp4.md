# RESULTS 2026-12-25 — templates/skills/MCP axis: seek2mp4 vs givemotion

## Candidates found live (web/GitHub search 2026-12-25)
- seek2mp4 0.2.10 (Apache-2.0, npm) — HTML animation to MP4 via deterministic `window.seek(t)`, Electron capture, motion blur (subframes), CPU/SwiftShader backend on Linux.
- reelkit (MIT claimed) — full sentence-to-Reel MCP (Kokoro+Whisper+SVG kit), Mac/Windows MCPB, ~300MB first download. Documented no-add: overlaps tested Kokoro + givemotion, Linux path unproven, cap.
- purffle-shorts (MIT) — stock-footage faceless generator + auto-upload. Rejected: stock look vs 3D-film track, auto-upload conflicts no-auto-publish gate.
- buckclips (MIT) — long-video clipping, not our production. content-factory — Apple-silicon Mac only. short-video-agent-kit — paid providers (Sora/Veo), violates 100% free.

## Head-to-head (same job: 2s English hook "Why does ice float?", 1080x1920 30fps, first-frame+2s prototype, same machine/session)
| | givemotion 0.1.9 (incumbent) | seek2mp4 0.2.10 |
|---|---|---|
| Install | 2.7MB zero deps (+ reused Chrome cache) | 293MB incl. Electron 45 runtime (~160MB download) |
| Render 2s | 27.2s rerun (39.7s first run), 2.000s h264 | 9.5s render / 12.5s wall, 60 frames, 2.000s h264 |
| Motion blur | none | --subframes 4: 18.9s, still faster than givemotion plain |
| Authoring | declarative data-enter/stagger/camera | manual `window.seek(t)` JS per element |
| Extras | 22 blocks, captions, check/review/analyze, skill | none (renderer only); skill text via CLI |
| Frame check | correct, word-rise visible | visually equivalent frames 5/30/59, no clipping |
| License | MIT | Apache-2.0, commercial allowed |

## Verdict
- seek2mp4 TESTED_NARROW 74: ~2.2-2.9x faster renderer, real motion blur, deterministic seek suits three.js/WebGL scenes (SwiftShader) — complementary fast-render backend, does NOT replace givemotion (authoring burden, 100x install size, no captions/blocks/check).
- Extrapolated 35s Reel: seek2mp4 ~3min vs givemotion ~8-12min (unmeasured, measure before production).
- Setup wrote state file under ~/.local/state/seek2mp4 (disclosed); rollback: remove isolated install + that state file; pipeline unchanged.
