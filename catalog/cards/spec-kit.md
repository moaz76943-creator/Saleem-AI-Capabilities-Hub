# GitHub Spec Kit — rank #66 overall

- **ID:** `spec-kit` · **Type:** Tool · **Status:** TESTED · **Score:** 78
- **Domains:** engineering, agent-skills, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** GitHub toolkit for spec-driven development: specify CLI scaffolds constitution/spec/plan/tasks templates and agent skills (Claude/Codex/Copilot etc).
- **Official source:** https://github.com/github/spec-kit
- **License:** MIT (LICENSE verified in clone 2026-12-24) · **Commercial rights:** allowed (MIT); coding agent/model costs separate · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=none; agent/model separate
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** Python 3.11+; venv 89MB measured; CPU only
- **Install:** pip install from pinned source in isolated venv (tested 2026-12-24) or uv tool install specify-cli pinned
- **Recommended for:** large features needing constitution/spec/plan/tasks gates; multi-agent consistent process
- **Avoid when:** small fixes (ceremony exceeds blast radius); unaudited community extensions
- **Known limitations:** heavy ceremony + higher token cost per feature; scaffolding measured, output code quality NOT measured; agent/model itself paid/quota separate; community extensions/presets unaudited
- **Alternatives:** primary=agent-handoff-resume skill (ours, narrower) · secondary=manual spec/plan markdown (current) · offline=itself after install (templates bundled)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-24-october-candidates.md (isolated clone+venv+init measured 2026-12-24) · **Security:** REVIEWED narrow: MIT source, local scaffolding, no network in init; community catalog unaudited - excluded · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** specify init demo --integration claude --ignore-agent-tools --non-interactive (tested: 11.5s, 30 files, 9 speckit skills, offline templates)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
