# MCP Inspector (official) — rank #135 overall

- **ID:** `mcp-inspector` · **Type:** CLI Tool · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** mcp, engineering · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-22
- **What it solves:** Official deterministic testing/debugging tools for MCP servers (tools, resources, prompts).
- **Official source:** https://github.com/modelcontextprotocol/inspector
- **License:** MIT/Apache-2.0 transition (LICENSE verified 2026-12-22: new code Apache-2.0, docs CC-BY-4.0, some contributions MIT; 11,540 stars) · **Commercial rights:** allowed under MIT/Apache-2.0 per-file terms · **Output rights:** yours (packed/converted third-party content keeps its own copyright)
- **License layers:** code=MIT/Apache-2.0 transition (LICENSE verified 2026-12-22: new code Apache-2.0, docs CC-BY-4.0, some contributions MIT; 11,540 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** Node.js; CPU-only; unmeasured
- **Install:** UNKNOWN - pin audited release, verify checksum, never npx @latest blindly
- **Recommended for:** pre-adoption MCP server inspection; tool schema verification
- **Avoid when:** untrusted servers outside isolation; with real account credentials
- **Known limitations:** ينفذ الخادم المفحوص: عزل إلزامي; واجهة ويب localhost فقط; ثبّت إصداراً حديثاً >=2.20.0
- **Alternatives:** primary=manual JSON-RPC calls · secondary=MCPJam inspector (unreviewed) · offline=itself (local, for local servers)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Version verified 2026-12-23: npm latest 2.20.0 (CVE-2025-49596 affected <0.14.1 only). Not run here; pin >=2.20.0, localhost-only, sandbox server under test. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
