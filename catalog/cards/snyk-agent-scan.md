# Snyk Agent Scan (MCP/skill security scanner) — rank #180 overall

- **ID:** `snyk-agent-scan` · **Type:** CLI Tool · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** mcp, engineering, shared, quality-gates, agent-skills · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Scanner for MCP servers and agent skills; analysis runs against Snyk cloud API.
- **Official source:** https://github.com/snyk/agent-scan
- **License:** Apache-2.0 code (LICENSE verified 2026-12-22; 3,376 stars) · **Commercial rights:** code Apache-2.0; hosted analysis under Snyk terms · **Output rights:** yours (packed/converted third-party content keeps its own copyright)
- **License layers:** code=Apache-2.0 code (LICENSE verified 2026-12-22; 3,376 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_LIMITED · **Limits:** NOT approved for our use: requires Snyk account + SNYK_TOKEN, free-tier daily scan limit, configs sent to Snyk analysis API (cloud). Documented only as comparator.
- **Platforms:** Linux · **Hardware:** uvx or standalone binary; CPU-only; unmeasured
- **Install:** DO NOT INSTALL for production use under owner rules (account + cloud analysis). Documented for comparison only.
- **Recommended for:** none until local no-account mode exists
- **Avoid when:** any private config/skill content; as adoption gate
- **Known limitations:** cloud analysis of local configs; daily free-tier limit; vendor account required; Resolved 2026-12-23: cloud analysis + account/token, FREE_LIMITED; local SkillSpector preferred.
- **Alternatives:** primary=nvidia-skillspector · secondary=manual source audit checklist · offline=nvidia-skillspector (static stage)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not tested: fails owner free-local gate (account, token, daily limit, cloud analysis). Revisit only if a fully local no-account mode ships. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN - not run (cloud/account gate)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
