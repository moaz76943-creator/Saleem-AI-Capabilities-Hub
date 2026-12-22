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

## أدوات الفيديو على المعالج
ابحث بالأمر `python3 scripts/recommend.py "ترجمة عربية" --cpu-only` أو افتح [فهرس المعالج](catalog/BEST_FOR_CPU_ONLY.md).
راجع [التجربة والدرجات](benchmarks/VIDEO_CPU.md) و[الفهرس المختصر](catalog/TINY_INDEX.md) لمعرفة حالة كل مورد.
تعني TESTED نجاح تجربة محددة. لا تفترض التوافق مع كل منصة.

Original content: MIT (see LICENSE). Referenced third-party resources keep their own licenses.
