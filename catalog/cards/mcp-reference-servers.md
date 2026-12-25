# MCP Reference Servers (official) — rank #84 overall

- **ID:** `mcp-reference-servers` · **Type:** Tool · **Status:** TESTED · **Score:** 74
- **Domains:** mcp, engineering · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** Official reference MCP server implementations (filesystem, fetch, git, memory, etc.). 93,103 stars 2026-12-23.
- **Official source:** https://github.com/modelcontextprotocol/servers
- **License:** Apache-2.0 new code / MIT legacy contributions / docs CC-BY-4.0 (LICENSE transition notice verified 2026-12-23); each server verify separately · **Commercial rights:** allowed (Apache-2.0/MIT) per server · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=Apache-2.0 new code / MIT legacy contributions / docs CC-BY-4.0 (LICENSE transition notice verified 2026-12-23); each server verify separately · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local; fetch server network egress = audit
- **Platforms:** Linux · **Hardware:** Node; CPU-only; ~40MB npm cache measured for memory server
- **Install:** isolated: npx -y @modelcontextprotocol/server-memory with MEMORY_FILE_PATH in sandbox dir (pin exact version before any production use; never @latest unreviewed)
- **Recommended for:** learning MCP patterns; sandboxed read-only experiments
- **Avoid when:** pointing filesystem/git at private dirs; unpinned npx installs; archived servers
- **Known limitations:** reference quality, not hardened production; filesystem server mis-scoping exposes private files; only memory server tested; score does not cover filesystem/git/fetch servers; memory graph overlaps our own memory system - conditional, not primary
- **Alternatives:** primary=existing connectors (current) · secondary=custom server via mcp-python-sdk · offline=local servers themselves (fetch excluded)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-24-beat-cadence.md: memory server only, Arabic entity create+search exact, local JSON file, no network after install; filesystem/git/fetch servers NOT tested (scope risk) · **Security:** SECURITY_REVIEWED narrow: memory server local JSON only in sandbox; filesystem/git/fetch remain HIGH RISK untested, scope to one sandbox dir read-only first · **Next review:** 2026-12-31
- **Last activity:** 2026-12-23 · **Example:** MCP stdio JSON-RPC: initialize -> tools/list (9 tools) -> create_entities/search_nodes Arabic entity roundtrip verified 2026-12-24

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
