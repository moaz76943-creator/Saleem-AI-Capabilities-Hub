# توافق المنصات (موثّق، تحقق 2026-12-22)

| المنصة | مسار المشروع | مسار المستخدم | ملاحظة |
|---|---|---|---|
| Agent Skills (المعيار) | — | — | SKILL.md بـ YAML: name (يطابق المجلد، ≤64) + description (≤1024) إلزاميان؛ license/compatibility/metadata اختيارية. كشف تدريجي: الاسم+الوصف أولاً (~100 توكن)، الجسم عند التفعيل (<5000 توكن موصى به). المصدر: agentskills.io/specification |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | لا تزامن تلقائي مع claude.ai/API |
| Codex | `.agents/skills/` | `~/.agents/skills/` | استدعاء `$name`؛ agents/openai.yaml اختياري خاص بـ Codex |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` | description إلزامي، name اختياري؛ مستوى واحد فقط |
| Gemini CLI | `.gemini/skills/` أو `.agents/skills/` | `~/.gemini/skills/` | name+description إلزاميان |
| MUSE | `~/workspace/custom-skills/` | — | لكل حساب نسخته؛ لا وصول متبادل مفترض |

وجود مهارة على GitHub لا يجعل أي نموذج يستخدمها تلقائياً؛ التثبيت الانتقائي خطوة واعية لكل منصة. درجات: المسارات DOCUMENTED من وثائق/أدلة المنصات أعلاه، ولم تُختبر داخل كل منصة بعد (UNKNOWN عملياً حتى تجربة حقيقية فيها).
