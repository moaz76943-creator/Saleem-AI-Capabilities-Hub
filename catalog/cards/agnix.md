# agnix (agent config linter) — rank #73 overall

- **ID:** `agnix` · **Type:** Tool · **Status:** TESTED · **Score:** 76
- **Domains:** mcp, engineering, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Rust linter/LSP validating CLAUDE.md, AGENTS.md, SKILL.md, hooks and MCP configs (788 rules claimed). 529 stars 2026-12-23. Audit helper candidate.
- **Official source:** https://github.com/agent-sh/agnix
- **License:** MIT OR Apache-2.0 (workspace Cargo.toml verified 2026-12-23) · **Commercial rights:** allowed (MIT/Apache-2.0) · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT OR Apache-2.0 (workspace Cargo.toml verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** single Rust binary; CPU-only; unmeasured
- **Install:** Download pinned release binary from GitHub releases, verify .sha256, run in place; no install, telemetry opt-in only
- **Recommended for:** pre-adoption lint of third-party skills/MCP configs; CI gate for our own skills
- **Avoid when:** blind autofix; trusting lint pass as security approval
- **Known limitations:** young project (created 2026-01-30), fast rule churn; autofix can corrupt configs if unreviewed
- **Alternatives:** primary=manual SKILL.md review (current) · secondary=snyk-agent-scan (registered) · offline=itself (local binary)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Isolated 2026-12-24: musl binary sha256 verified vs release; broken SKILL.md 2 errors+1 info; clean skill 0 issues; our capabilities skill true positive (missing frontmatter); 0.09s/run. benchmarks/RESULTS-2026-12-24-video-guard.md · **Security:** REVIEWED (checksum-verified binary, local files only, telemetry opt-in; autofix off unless requested) · **Next review:** 2026-12-31
- **Last activity:** 2026-12-18 · **Example:** agnix path/to/SKILL.md (pinned v0.66.2 musl binary, sha256-checked; never --fix-unsafe)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
