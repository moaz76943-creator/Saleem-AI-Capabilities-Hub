# FastMCP (Python MCP framework) — rank #100 overall

- **ID:** `fastmcp` · **Type:** Library · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** mcp, engineering · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-22
- **What it solves:** Pythonic framework to build MCP servers and clients (Prefect).
- **Official source:** https://github.com/PrefectHQ/fastmcp
- **License:** Apache-2.0 (LICENSE verified 2026-12-22; 29,085 stars) · **Commercial rights:** allowed (Apache-2.0) · **Output rights:** yours (packed/converted third-party content keeps its own copyright)
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-22; 29,085 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (Prefect cloud optional, excluded)
- **Platforms:** Linux · **Hardware:** Python; CPU-only; unmeasured
- **Install:** UNKNOWN - pin audited version in isolated venv
- **Recommended for:** future custom local MCP tools if a real need appears
- **Avoid when:** exposing private files/accounts without audit; network transport without auth review
- **Known limitations:** server we build inherits our permission mistakes; dependency tree unmeasured
- **Alternatives:** primary=official MCP Python SDK (unregistered) · secondary=no custom server - use existing connectors · offline=itself (local stdio)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not tested this cycle. Next: build synthetic read-only MCP server (one tool over public sample data), inspect with mcp-inspector, measure install size/startup. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
