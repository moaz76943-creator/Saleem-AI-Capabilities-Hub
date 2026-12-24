# vawe vs Revideo head-to-head — 2026-12-24 (templates/skills/MCP axis)

Unified sample: 2s vertical hook, moving circle + Arabic text «لماذا يطفو الثلج؟»,
isolated installs, pinned versions, no account/payment/publishing.

## Revideo 0.11.0 (MIT, was UNDER_REVIEW) — REJECTED by measurement
- Install: 387MB node_modules (2m24 + fixes) + 413MB puppeteer Chrome cache.
- Packaging defects: renderer requires 3 undeclared deps
  (@revideo/vite-plugin, @revideo/telemetry, @revideo/ui) — added manually.
- System Chrome unusable standalone (Hatch WebGL policy); puppeteer Chrome used.
- Render crashed after 33s: "The thread is not available in the current
  context" — no output file.
- Repo stale: last commit 2026-07-15, team moved to Midrender.
- Telemetry: PostHog render counting unless DISABLE_TELEMETRY=1.
- Registry entry also had copy-paste HyperFrames fields — corrected.

## vawe @vawe/cli 2.0.1 (Apache-2.0, new) — TESTED_NARROW 74
- Install: 62MB, 38s. Reused puppeteer Chrome cache. No account/API key.
- `vawe dev` draft: 75s for 2s at 540x960 30fps h264 (includes checks) — slow.
- Arabic RTL shaping correct, visually verified on extracted frame (؟ placement).
- Built-in measured advice: readable-text-size (cap height 3.5% vs 6% rule),
  named-eases, type-setting tracking — critique gates align with our QC.
- NOT tested: ship full-size 1080x1920 (gated by fresh critique + owner
  approval), audio mixing, karaoke captions, determinism re-render.
- Young: public since 2026-09-16, single-maintainer org. Scaffold font
  (Manrope) license to verify before shipping anything with it.

## Verdict vs current stack
Manim (TESTED 85) + ffmpeg (90) stay primary. vawe is a wider HTML/CSS/
three.js template candidate than HyperFrames (70, render never measured) —
adopt as CANDIDATE track only; next gate = full-size ship + audio + caption
sample before any production Reel. Revideo killed; retest only if upstream
fixes render crash.

Sources: github.com/vawe-hq/vawe, vawe.dev/remotion-alternatives,
github.com/midrender/revideo, npm metadata 2026-12-24. Facebook read-only:
rea-video/OpenMontage promos only (OpenMontage already registered), no
interaction. YouTube metadata: HyperFrames/Remotion comparisons, nothing
above vawe for this axis.
