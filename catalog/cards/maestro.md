# Maestro — rank #114 overall

- **ID:** `maestro` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** applications, android, automation, quality-gates · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-22
- **What it solves:** Open-source UI/E2E testing for Android/iOS/web: readable YAML flows via accessibility layer, CLI + bundled MCP server for coding agents.
- **Official source:** https://github.com/mobile-dev-inc/Maestro
- **License:** Apache-2.0 (GitHub repo license field + README verified 2026-12-22; 16,811 stars) · **Commercial rights:** allowed (Apache-2.0) for CLI/MCP; Maestro Studio free but closed-source; Maestro Cloud paid/trial - NOT approved, never use · **Output rights:** yours
- **License layers:** code=Apache-2.0 (GitHub repo license field + README verified 2026-12-22; 16,811 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CLI/MCP unlimited; Cloud is paid - excluded
- **Platforms:** Linux, Android emulator, physical Android, iOS simulator, web · **Hardware:** Java 17+; Android emulator or physical Android device for flows
- **Install:** UNKNOWN - do not curl|bash unaudited; pin a release and verify checksum first
- **Recommended for:** repeatable smoke/E2E flows for Android apps (e.g. language/focus apps) once tested
- **Avoid when:** personal phone with real accounts; Maestro Cloud/trial; unaudited curl|bash install
- **Known limitations:** flat YAML limited for branching/complex data; physical iOS not supported; Studio closed-source (free), Cloud paid - both excluded from approval
- **Alternatives:** primary=mobile-mcp (agent-driven, no repeatable YAML flows) · secondary=UNKNOWN · offline=UNKNOWN
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** Not tested here: no Java/device test in this cycle. Next: isolated install audit, then one YAML smoke flow against a test APK on emulator. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
