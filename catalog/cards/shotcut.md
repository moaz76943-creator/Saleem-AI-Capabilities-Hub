# Shotcut (non-linear video editor) — rank #163 overall

- **ID:** `shotcut` · **Type:** Application · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** editing, reels, video, transitions · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** MLT/FFmpeg cross-platform editor, no watermark/account/paid tier, wide format support, audio meters/ducking. Addresses Reels weakness: fast timeline repair of pacing, loudness (-14 LUFS checks) and caption placement without paid tools. External production tool only - GPL, never embedded in an app. Bundled Elements assets: verify each asset license before commercial use; we use no music.
- **Official source:** https://shotcut.org
- **License:** GPL-3.0-or-later (COPYING; verified 2026-12-23, ~16k stars, last commit 2026-12-22) · **Commercial rights:** allowed for output (GPL tool); bundled asset licenses separate - verify per asset; do NOT embed in closed app · **Output rights:** yours (edited media keeps its own rights; no music/assets bundled by us)
- **License layers:** code=GPL-3.0-or-later (COPYING; verified 2026-12-23, ~16k stars, last commit 2026-12-22) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS · **Hardware:** GUI editor; Linux AppImage ~206MB documented; CPU-only feasibility unmeasured here
- **Install:** UNKNOWN - pinned official build with checksum, isolated; never curl-pipe-shell
- **Recommended for:** fast Reel timeline repair; audio loudness/ducking checks
- **Avoid when:** embedding in a shipped app (GPL); using bundled assets/music without per-asset license check
- **Known limitations:** GUI-first automation limits; bundled Elements asset licenses must be checked per asset; Arabic RTL shaping unverified
- **Alternatives:** primary=kdenlive (registered) · secondary=ffmpeg + auto-editor (registered) · offline=itself (local)
- **Fallback:** Keep current ffmpeg/programmatic pipeline; library never auto-updates production. · **Rollback:** Uninstall isolated copy; existing pipeline untouched.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. Next: Arabic caption shaping, export time 1080x1920, loudness workflow vs ffmpeg-normalize. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** Trim/reorder Reel scenes, audio level repair, caption burn-in check, vertical export

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
