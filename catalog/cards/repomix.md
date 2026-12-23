# Repomix (repo-to-AI-file packer) — rank #132 overall

- **ID:** `repomix` · **Type:** CLI Tool · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** productivity, research, quota-tokens · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-22
- **What it solves:** Packs a repository into a single AI-friendly file with token counting, gitignore awareness, secretlint checks and optional tree-sitter compression.
- **Official source:** https://github.com/yamadashy/repomix
- **License:** MIT (LICENSE file verified 2026-12-22; 30,072 stars; npm latest 1.19.0) · **Commercial rights:** allowed (MIT); packed code copyright separate · **Output rights:** yours (packed/converted third-party content keeps its own copyright)
- **License layers:** code=MIT (LICENSE file verified 2026-12-22; 30,072 stars; npm latest 1.19.0) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** Node.js; CPU-only; unmeasured
- **Install:** UNKNOWN - audit package/scripts first, pin exact version (1.19.0 seen 2026-12-22) + hash, isolated install, never npx @latest on private repos
- **Recommended for:** handing a bounded codebase snapshot to a consultant/model with reviewed exclusions; token budgeting before long-context work
- **Avoid when:** private repos/secrets without exclusion audit; replacing targeted reading with whole-repo dumps by default
- **Known limitations:** packed output can leak secrets/private code if exclusions fail - human review mandatory before sending anywhere; token counts are estimates per tokenizer; 2026-12-23 resolved vs bots/motion/skills additions: duplicate/low reels value, reversible
- **Alternatives:** primary=code2prompt (Rust CLI, same job) · secondary=manual targeted file selection (current method) · offline=itself (fully local packing)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not tested this cycle: isolated test fixture was stopped by an execution-risk check before install, so no run is claimed. Next: synthetic public repo only, verify .env/gitignored exclusion, secretlint behavior, token count and compression ratio vs raw files. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
