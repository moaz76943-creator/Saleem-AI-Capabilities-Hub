# MCP Registry (official community registry) — rank #116 overall

- **ID:** `mcp-registry` · **Type:** Service · **Status:** TESTED · **Score:** 64
- **Domains:** mcp, research · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** Community-driven registry service for MCP servers (modelcontextprotocol). 7,596 stars 2026-12-23. Discovery source, not approval.
- **Official source:** https://github.com/modelcontextprotocol/registry
- **License:** Apache-2.0 new code / MIT legacy contributions / docs CC-BY-4.0 (LICENSE transition notice verified 2026-12-23) · **Commercial rights:** allowed for code; listed servers keep own licenses - verify each · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=Apache-2.0 new code / MIT legacy contributions / docs CC-BY-4.0 (LICENSE transition notice verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** hosted service terms/rate limits UNKNOWN - verify before automation
- **Platforms:** Linux · **Hardware:** hosted API read; self-host Go service unmeasured
- **Install:** read-only API/web queries; NOT self-hosted
- **Recommended for:** candidate discovery for MCP servers with full gate checks after
- **Avoid when:** installing listed servers on registry trust alone; publishing without owner approval
- **Known limitations:** نتائج بحث مدفوعة x402 ونسخ deprecated تظهر بلا فلتر; مصدر اكتشاف فقط، لا اعتماد ولا درجة لخوادم منه
- **Alternatives:** primary=GitHub search (current) · secondary=awesome lists as leads only · offline=GitHub search / local registry
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** TESTED_NARROW 2026-12-24: official registry API GET /v0/servers?limit=5&search=video returned 5 with cursor; all 5 paid x402 remote MCPs, incl deprecated/non-latest duplicates. Works as discovery source only with active+isLatest+free/local filter; github_stars remains primary. benchmarks/RESULTS-2026-12-24-step-guard.md cycle note · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** GET https://registry.modelcontextprotocol.io/v0/servers?limit=5&search=video (filter _meta status=active, isLatest, reject paid remotes)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
