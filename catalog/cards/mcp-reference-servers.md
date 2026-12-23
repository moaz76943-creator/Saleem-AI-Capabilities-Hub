# MCP Reference Servers (official) — rank #117 overall

- **ID:** `mcp-reference-servers` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** mcp, engineering · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Official reference MCP server implementations (filesystem, fetch, git, memory, etc.). 93,103 stars 2026-12-23.
- **Official source:** https://github.com/modelcontextprotocol/servers
- **License:** Apache-2.0 new code / MIT legacy contributions / docs CC-BY-4.0 (LICENSE transition notice verified 2026-12-23); each server verify separately · **Commercial rights:** allowed (Apache-2.0/MIT) per server · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=Apache-2.0 new code / MIT legacy contributions / docs CC-BY-4.0 (LICENSE transition notice verified 2026-12-23); each server verify separately · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local; fetch server network egress = audit
- **Platforms:** Linux · **Hardware:** Node/Python per server; CPU-only; unmeasured
- **Install:** UNKNOWN - pin audited version per server, isolated; never npx @latest unreviewed
- **Recommended for:** learning MCP patterns; sandboxed read-only experiments
- **Avoid when:** pointing filesystem/git at private dirs; unpinned npx installs; archived servers
- **Known limitations:** reference quality, not hardened production; filesystem server mis-scoping exposes private files
- **Alternatives:** primary=existing connectors (current) · secondary=custom server via mcp-python-sdk · offline=local servers themselves (fetch excluded)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. Archived servers repo exists - never use archived ones. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
