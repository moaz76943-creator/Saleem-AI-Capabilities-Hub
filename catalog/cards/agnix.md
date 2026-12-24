# agnix (agent config linter) — rank #121 overall

- **ID:** `agnix` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** mcp, engineering, quality-gates · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Rust linter/LSP validating CLAUDE.md, AGENTS.md, SKILL.md, hooks and MCP configs (788 rules claimed). 529 stars 2026-12-23. Audit helper candidate.
- **Official source:** https://github.com/agent-sh/agnix
- **License:** MIT OR Apache-2.0 (workspace Cargo.toml verified 2026-12-23) · **Commercial rights:** allowed (MIT/Apache-2.0) · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT OR Apache-2.0 (workspace Cargo.toml verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** single Rust binary; CPU-only; unmeasured
- **Install:** UNKNOWN - pinned release binary with checksum, isolated; npm wrapper @avifen/agnix unaudited
- **Recommended for:** pre-adoption lint of third-party skills/MCP configs; CI gate for our own skills
- **Avoid when:** blind autofix; trusting lint pass as security approval
- **Known limitations:** young project (created 2026-01-30), fast rule churn; autofix can corrupt configs if unreviewed
- **Alternatives:** primary=manual SKILL.md review (current) · secondary=snyk-agent-scan (registered) · offline=itself (local binary)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. Next: pinned binary on synthetic broken SKILL.md + our own skill, measure false positives. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** lint SKILL.md/MCP configs in CI before adopting third-party skills

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
