# RESULTS 2026-12-25 — templates/skills/MCP axis: Mosio incremental scene cache

## Candidates found live (GitHub/web/YouTube/Facebook, 2026-12-25)
- **Mosio 0.1.5** (usemosio/mosio, created 2026-12-21, 16 stars, MIT OR
  Apache-2.0, preview `0.1.0-next`) — HTML scenes + `mosio.json`, deterministic
  MP4, content-addressed per-scene cache, JSON CLI + MCP + skills, revisions/
  rollback, `plan`/`inspect`/`check`. Not in registry before this cycle.
- yuv-studio (AGPL-3.0, GUI editor + 51-99 MCP tools) and vedit/
  editorvideo-ai (MIT, timeline editor + 83 MCP tools) documented no-add:
  talking-head/timeline editing overlaps our tested ffmpeg guards; neither is
  a template renderer and neither beats givemotion/seek2mp4 on our job.
- HyperFrames/ffmpeg-mcp/kinocut/Concat already registered or documented in
  earlier cycles; Facebook search returned promo only for known tools,
  YouTube metadata search for Mosio returned nothing. No interaction.

## Gates before running
- npm tarball inspected first: `@usemosio/cli@0.1.5`, 9 files, no install
  scripts, no dependencies; platform package `@usemosio/cli-linux-x64`
  70MB unpacked. Installed isolated with `--ignore-scripts`.
- **Telemetry trap:** release binaries report crashes/errors to Sentry by
  default (docs/TELEMETRY.md in the tarball). Test ran with
  `MOSIO_TELEMETRY=off DO_NOT_TRACK=1` and isolated `MOSIO_HOME`/XDG dirs.
  Any future use must set both, fail-closed.
- `mosio setup` downloads a pinned toolchain: 213.7MB (Chromium 132MB,
  ffmpeg 58.7MB, fonts 11.6MB, libraries 11.4MB), 115s, 464MB on disk;
  total footprint ~535MB vs givemotion 2.7MB and seek2mp4 293MB.
- Cloud/voice/music/posting features excluded by our rules; local CLI only.
  `init` also writes third-party AGENTS.md/CLAUDE.md into the project —
  treated as untrusted text, not followed.

## Head-to-head (same job as givemotion/seek2mp4 cycles: 2s English hook,
1080x1920 30fps, here 2 scenes x 30 frames, CSS-animated, frame-checked)
| | givemotion 0.1.9 | seek2mp4 0.2.10 | Mosio 0.1.5 |
|---|---|---|---|
| Install footprint | 2.7MB | 293MB | ~535MB |
| Full 2s render | 27.2s rerun | 9.5s | 20.8s |
| Edit 1 of 2 scenes, re-render | full re-render | full re-render | **7.2s, 30/60 frames** |
| Unchanged re-render | full re-render | full re-render | **0.38s, 0 frames, byte-identical sha256** |
| Authoring | blocks/captions/check | manual seek(t) | HTML per scene + plan/inspect/check JSON |
| Peak RSS | unmeasured | unmeasured | 847MB |

- `plan` before the edit render correctly showed `body:main hit`,
  `body:second miss`, 30 cached / 30 to render. Determinism canary exact;
  unchanged re-render produced identical sha256
  `2d895555110d346923bdd56dd71deaf661576f9f0e7b1627c33390036231ff16`.
- Fail-closed tmp gate: first render refused (`E_TMP_SPACE`, /tmp 487MB free
  < ~512MB needed) until `TMPDIR` pointed at workspace — matches our
  TMPDIR rule. Default capture is lossy jpeg:95 (`--capture png` is the
  lossless reference, untested). Chromium runs `--no-sandbox` as root
  (W_NO_SANDBOX) — render only our own HTML.
- Frames 0/29/30/59 visually verified: exact text, visible motion, clean
  scene cut. Audio mux, captions, transitions, three.js scene, full Reel
  all untested. Flat HTML look, not 3D-film quality.

## Verdict
- Mosio **TESTED_NARROW 75**: the per-scene cache is a real, measured
  iteration win no incumbent has (fixing 1 shot of a 12-shot HTML/HUD Reel
  should re-render ~1/12 of frames instead of all; extrapolation, measure
  before production). It does **not** replace givemotion 76 (authoring
  blocks/captions, 200x smaller) or seek2mp4 74 (fastest full render).
- **Not added to the locked GOLDEN factory** (five tools only until
  GOLDEN_V1 >80 zero Sev-0). Candidate for post-lock HUD/template iteration.
- Rollback: isolated install + toolchain deleted after the test; pipeline
  unchanged. Evidence kept in
  `hidden_files/reels-tools-research/2026-12-25-1414-templates/iso/`
  (hook-v1/v2.mp4, contact.png, render JSONs).
