# LosslessCut (lossless trim/merge) — rank #170 overall

- **ID:** `losslesscut` · **Type:** Application · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** editing, reels, video · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** FFmpeg GUI for extremely fast lossless cut/trim/merge/remux of video/audio/subtitle streams without re-encoding. Addresses Reels weakness: slow re-renders for simple trims; instant segment extraction/merge preserves quality and saves quota/time. External production tool only - GPL, never embedded in an app.
- **Official source:** https://losslesscut.app
- **License:** GPL-2.0-only (LICENSE verified 2026-12-23; ~47.4k stars, latest stable 3.70.2 2026-10-28) · **Commercial rights:** allowed for output (GPL tool); do NOT embed in closed app · **Output rights:** yours (edited media keeps its own rights; no music/assets bundled by us)
- **License layers:** code=GPL-2.0-only (LICENSE verified 2026-12-23; ~47.4k stars, latest stable 3.70.2 2026-10-28) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS · **Hardware:** light (stream copy, no re-encode); Electron RAM unmeasured here
- **Install:** UNKNOWN - pinned official GitHub release with checksum, isolated; never curl-pipe-shell
- **Recommended for:** instant trims/merges before final render; segment extraction for hooks
- **Avoid when:** frame-accurate cuts without re-encode; embedding in a shipped app (GPL)
- **Known limitations:** cuts snap to keyframes in lossless mode - frame accuracy limited; no effects/timeline compositing; Electron GUI footprint; headless/agent use unmeasured; GPL-2.0-only: external tool only, never shipped inside an app
- **Alternatives:** primary=ffmpeg stream copy (registered ffmpeg) · secondary=auto-editor (registered) · offline=itself (local)
- **Fallback:** Keep current ffmpeg/programmatic pipeline; library never auto-updates production. · **Rollback:** Uninstall isolated copy; existing pipeline untouched.
- **Test results:** EXPERIMENTAL unscored 2026-12-26: connector audit only, no code executed. HEAD 89a3d70 (2026-12-16) active; GPL-2.0-only external tool only, never embedded; Electron GUI, keyframe-snapped lossless cuts (frame accuracy limited), no compositing. Our ffmpeg stream-copy path stays primary for agent pipelines; GUI value unmeasured here. Reconsider only with isolated pinned-release test: keyframe cut accuracy + A/V sync vs ffmpeg. · **Security:** EXPERIMENTAL · **Next review:** 2026-12-30
- **Last activity:** 2026-12-16 · **Example:** Extract best 30-40s segment, merge scene clips, remux captions without quality loss

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
