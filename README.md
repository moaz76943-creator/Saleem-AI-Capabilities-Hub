# Saleem-AI-Capabilities-Hub

مكتبة عامة مركزية للقدرات المجربة: Agent Skills وأدوات وMCP وWorkflows وسكربتات وBenchmarks، لاستخدام اختياري من MUSE وGoogle Antigravity وClaude وGemini وChatGPT/Codex وأي وكيل متوافق.
A public, optional, shared library of tested AI capabilities. It is not a control system over any project; owner and project rules always come first. Never load the whole library into a conversation.

## Quick start / بدء سريع
1. Search, don't browse everything: `python3 scripts/search_capabilities.py --domain reels` (or `--query hook`, `--min-score 80`).
2. Read only the chosen entry in `registry/capabilities.json`, then its folder if hosted here.
3. Install one skill selectively: `python3 scripts/install_skill.py <id> --platform antigravity --dry-run` (paths per platform: `compatibility/PLATFORMS.md`).
4. Verify: `python3 scripts/validate_library.py && python3 -m unittest discover -s tests -v`

## Rules that matter
- Quality over count; stars are not approval; no final score without real tests (`quality_score: null` = unscored).
- Hard gates no score can offset: security, data safety, clear license + commercial rights, no unauthorized cost/watermark, privacy, platform policies.
- Free/open-source/local first; free-quota services are labeled separately from full independence.
- Every model may use, reject, adapt or improve any resource. Nothing here is mandatory.
- No private project data, secrets, accounts or internal plans in this public repository, ever.

## State (2026-12-23)
213 registered capabilities: 3 original skills APPROVED within tested scope (84–88/100, A/B evidence in `benchmarks/`), 50 TESTED with scores, 80 UNDER_REVIEW (WIP cap 80 enforced, resolve-before-add), 9 EXPERIMENTAL, 1 DISCOVERED and 2 SECURITY_REVIEWED unscored (no invented scores), 6 QUARANTINED, 27 REJECTED, 35 DEPRECATED/archived with documented resolutions. Arabic domain landing pages in `domains/*/README.md`; stale report `catalog/STALE_REPORT.md`. Daily discovery log in `daily-log/`.
Original content: MIT (see LICENSE). Referenced third-party resources keep their own licenses.
