# Kdenlive (non-linear video editor) — rank #128 overall

- **ID:** `kdenlive` · **Type:** Application · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** editing, reels, video, transitions · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** KDE non-linear editor (MLT/Qt): multitrack timeline, proxy editing, subtitle/title tools, automatic project backups. Addresses Reels weakness: manual assembly/caption timing is slow and error-prone; a real timeline with proxies speeds hook/pacing fixes. External production tool only - GPL, never embedded in an app.
- **Official source:** https://kdenlive.org
- **License:** GPL-3.0 (parts GPL-2.0-or-later; verified 2026-12-23 via project/Wikipedia/Flathub listings) · **Commercial rights:** allowed for output (GPL tool; output not copyleft); do NOT embed in closed app · **Output rights:** yours (edited media keeps its own rights; no music/assets bundled by us)
- **License layers:** code=GPL-3.0 (parts GPL-2.0-or-later; verified 2026-12-23 via project/Wikipedia/Flathub listings) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS · **Hardware:** GUI editor, heavier than CLI; proxy mode for 1080x1920 on CPU-only 4vCPU/8GB - unmeasured here
- **Install:** UNKNOWN - pinned official AppImage/Flatpak with checksum, isolated; never curl-pipe-shell
- **Recommended for:** human/agent-assisted Reel assembly and pacing repair; subtitle track editing
- **Avoid when:** embedding in a shipped app (GPL); fully headless mass production before testing
- **Known limitations:** GUI-first: weak for fully automated agent pipelines; Arabic RTL caption shaping unverified; heavier install than CLI tools
- **Alternatives:** primary=shotcut (registered) · secondary=ffmpeg + auto-editor (registered) · offline=itself (local)
- **Fallback:** Keep current ffmpeg/programmatic pipeline; library never auto-updates production. · **Rollback:** Uninstall isolated copy; existing pipeline untouched.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. Next: headless/GUI feasibility on 4vCPU/8GB, Arabic RTL subtitle shaping test, 1080x1920 export time vs ffmpeg pipeline. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-13 · **Example:** Assemble Reel scenes on timeline, fix pacing/hook first 2s, subtitle track, proxy render

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
