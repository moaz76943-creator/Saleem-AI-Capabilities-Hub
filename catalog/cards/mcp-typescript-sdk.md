# MCP TypeScript SDK (official) — rank #77 overall

- **ID:** `mcp-typescript-sdk` · **Type:** Library · **Status:** TESTED · **Score:** 76
- **Domains:** mcp, engineering · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** Official TypeScript SDK for MCP servers and clients. 13,963 stars 2026-12-23.
- **Official source:** https://github.com/modelcontextprotocol/typescript-sdk
- **License:** Apache-2.0 new code / MIT legacy contributions / docs CC-BY-4.0 (LICENSE transition notice verified 2026-12-23) · **Commercial rights:** allowed (Apache-2.0/MIT) · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=Apache-2.0 new code / MIT legacy contributions / docs CC-BY-4.0 (LICENSE transition notice verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** Node.js; CPU-only; unmeasured
- **Install:** UNKNOWN - pin audited npm version in isolated project
- **Recommended for:** MCP servers inside existing Node/TypeScript projects
- **Avoid when:** adding Node stack only for MCP when Python SDK suffices; network transport without auth review
- **Known limitations:** 786 open issues 2026-12-23; license transition mixed MIT/Apache - check per-file if redistributing
- **Alternatives:** primary=mcp-python-sdk (tested narrow) · secondary=fastmcp (registered) · offline=itself (local stdio)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** TESTED 2026-12-24 isolated npm @modelcontextprotocol/sdk 1.32.3 (MIT in package.json, 27MB node_modules, deleted after): in-memory server+client listed [add], add(2,3)=5. Narrow scope, pin version. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** npm i @modelcontextprotocol/sdk@1.32.3; in-memory server+client registerTool add (مجرّب 2026-12-24: listTools=[add], add(2,3)=5)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
