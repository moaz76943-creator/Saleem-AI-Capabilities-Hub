# MCP Python SDK (official) — rank #77 overall

- **ID:** `mcp-python-sdk` · **Type:** Library · **Status:** TESTED · **Score:** 76
- **Domains:** mcp, engineering · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Official Python SDK for MCP servers and clients (modelcontextprotocol). 25,227 stars 2026-12-23.
- **Official source:** https://github.com/modelcontextprotocol/python-sdk
- **License:** MIT (LICENSE verified 2026-12-23) · **Commercial rights:** allowed (MIT) · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT (LICENSE verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local; no account, no quotas
- **Platforms:** Linux · **Hardware:** Python 3.12 tested; isolated venv 59MB; CPU-only
- **Install:** pinned mcp==2.4.1 in isolated venv (tested); never global
- **Recommended for:** custom local MCP tools when a real need appears; reference implementation over third-party frameworks
- **Avoid when:** exposing private files/accounts without audit; network transport without auth review; unpinned installs
- **Known limitations:** v2 API breaks v1 FastMCP imports - migration required; dependency tree 59MB venv; server inherits our permission mistakes
- **Alternatives:** primary=fastmcp (registered, untested) · secondary=no custom server - use existing connectors · offline=itself (local stdio)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Retested 2026-12-24 isolated --target mcp==2.4.1 (44MB, deleted): stdio server+client listed [add], add(2,3)=5. First attempt used v1 memory helper name (ImportError) - misuse corrected to stdio before verdict. Prior 2026-12-23 test same result. · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** MCPServer tool decorator + stdio transport; ClientSession list_tools/call_tool

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
