# Mobile MCP (mobile-next) — rank #110 overall

- **ID:** `mobile-mcp` · **Type:** MCP Server · **Status:** TESTED · **Score:** 72
- **Domains:** applications, android, mcp, automation · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** MCP server letting AI agents drive iOS/Android apps on simulators, emulators and real devices via accessibility tree + screenshots; npm @mobilenext/mobile-mcp.
- **Official source:** https://github.com/mobile-next/mobile-mcp
- **License:** Apache-2.0 (GitHub repo license field verified 2026-12-22; ~11.5k stars; registry v1.0.23, 2026-12-17) · **Commercial rights:** allowed (Apache-2.0) for local server; Mobile Next Cloud devices paid/sign-in - NOT approved, never use; companion Mobile CLI is FSL (separate product) - excluded · **Output rights:** yours
- **License layers:** code=Apache-2.0 (GitHub repo license field verified 2026-12-22; ~11.5k stars; registry v1.0.23, 2026-12-17) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local devices unlimited, no account; cloud devices paid - excluded
- **Platforms:** Linux, Android emulator, physical Android via ADB, iOS simulator (macOS) · **Hardware:** Node.js + adb; Android emulator or USB device with debugging
- **Install:** npm install --ignore-scripts @mobilenext/mobile-mcp@1.0.23 in isolated dir (tested 2026-12-24); emulator/test device only, never owner phone
- **Recommended for:** agent inspection/control of a test Android app on emulator once audited+tested
- **Avoid when:** personal phone with real accounts; Mobile Next Cloud; unpinned @latest installs
- **Known limitations:** agent actions are not repeatable tests by themselves (pair with Maestro YAML flows); no device/emulator action tested yet - handshake/tools-list only, score capped; 105MB install footprint for 131 packages (measured 2026-12-24); cloud/remote-device tools (mobile_login_to_cloud_provider etc.) excluded: local emulator only
- **Alternatives:** primary=maestro (repeatable YAML flows + bundled MCP) · secondary=UNKNOWN · offline=UNKNOWN
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** benchmarks/RESULTS-2026-12-24-hook-check.md (isolated handshake; 105MB node_modules; cloud-login tools present and excluded) · **Security:** TESTED_NARROW: package Apache-2.0, no postinstall in own package.json, installed --ignore-scripts; exposes cloud login/remote-device tools - never use, emulator only, least privilege · **Next review:** 2026-12-29
- **Last activity:** 2026-12-17 · **Example:** node node_modules/@mobilenext/mobile-mcp/lib/index.js (stdio MCP: initialize + tools/list = 37 tools, مجرّب معزول 2026-12-24, no device connected)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
