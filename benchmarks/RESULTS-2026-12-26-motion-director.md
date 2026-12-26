# Templates/skills/MCP/bots — 2026-12-26 04:14 Asia/Amman

## Candidates (live search)
- **LEVYJOHAN/motion-director** (MIT, created 2026-12-13): agent skill, film as
  pure function of time (HTML + motion-kit.js), zero npm dependencies, CDP
  capture + ffmpeg, stills/contact-sheet + preflight audit + motion-energy
  graph. **Tested below.**
- **pouyashahrdami/mimic-mcp** (MIT, 35 stars): clones a reference reel's style
  onto footage via Remotion. Documented no-add: Remotion license layer,
  style-copying + "music vibe" workflow conflicts with zero-music/originality,
  talking-head/footage scope not our faceless science Reel.
- **aituberapp/ai-video-mcp**: hosted cloud MCP (mcp.aituber.app) — paid/remote
  service, token/account custody. Rejected at free/local gate.
- **Nexa-Rupa/Chithram**: Windows-only unsigned installer, music/styles scope.
  Documented no-add.
- **Melvynx/video-agent-skills**: talking-head paper-style, calm music bed by
  design. Rejected (music + faces).
- **AZR-Software-Solutions/html-animation-to-mp4** (MIT): deterministic
  Playwright capture, one script. Documented no-add: Playwright dependency and
  no preflight/energy/audit — narrower than motion-director on every axis
  except size (200KB repo).

## Test (isolated /tmp, own 2s vertical hook film 1080x1920@30)
- Security read first: MIT LICENSE; render/doctor/audio scripts spawn only
  ffmpeg/ffprobe/which/Chromium; no fetch/telemetry/analytics strings.
- doctor.mjs: all green (Node 24, ffmpeg 9.1, Playwright-cache Chromium).
- stills (3 frames + contact sheet): 8.6s. Preflight flagged headline
  "outside-safe-area" (box y200) — a real layout warning our caption_guard
  does not give for non-caption text.
- video: 60 frames in 16.0s, 1080x1920 h264 yuv420p bt709-tagged, 2.000s.
  Re-render byte-identical (sha256 762152b5... both) — deterministic proven.
- energy graph: buckets 0.0 active / 0.5-1.0 calm / 1.5 "hold", but frame MAD
  1.5->1.9s = 0.495 (slow continuous drift) — energy overstates stillness;
  advisory only, never a gate.

## Head-to-head (same 2s 1080x1920 hook class, recorded numbers)
- seek2mp4 9.5s render (293MB Electron) — still fastest.
- motion-director 16.0s, zero npm deps, + preflight/energy/determinism proof.
- givemotion 27.2-39.7s (2.7MB, caption blocks/checks) — stays preferred
  template track; motion-director has no caption blocks.
- mosio 20.8s full / 7.2s cached edit (535MB, telemetry off mandatory).
Verdict: complementary audit/iteration skill, does NOT replace givemotion or
seek2mp4, NOT in locked Muse-4 factory. Flat HTML look remains banned as a
full-Reel style. Registered motion-director TESTED_NARROW 75.
Registry 307. Next axis: 3D motion/animation.
