# Best in agent-skills — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[Agent Skills specification](../../catalog/cards/agent-skills-spec.md)** (`agent-skills-spec`) [TESTED/88] ترخيص: Apache-2.0 — وظيفته هنا: معيار صيغة المهارات
2. **[Superpowers (obra)](../../catalog/cards/obra-superpowers.md)** (`obra-superpowers`) [DEPRECATED/unscored] ترخيص: MIT — وظيفته هنا: منهجية مهارات، مراجعة shell — السبب: UNDER_REVIEW
3. **[Vercel skills CLI](../../catalog/cards/vercel-skills-cli.md)** (`vercel-skills-cli`) [DEPRECATED/unscored] ترخيص: MIT — وظيفته هنا: مثبت مهارات، telemetry — السبب: installs third-party code/instructions - security review required per skill
4. **[Snyk Agent Scan (MCP/skill security scanner)](../../catalog/cards/snyk-agent-scan.md)** (`snyk-agent-scan`) [DEPRECATED/unscored] ترخيص: Apache-2.0 code — وظيفته هنا: فحص أمان مهارات، سحابي — السبب: cloud analysis of local configs; daily free-tier limit; vendor account required; Resolved 2026-12-23: cloud analysis + account/token, FREE_LIMITED; local SkillSpector preferred.
5. **[Anthropic Skills (reference)](../../catalog/cards/anthropics-skills.md)** (`anthropics-skills`) [QUARANTINED/unscored] ترخيص: per-skill — وظيفته هنا: مهارات رسمية، ترخيص لكل مجلد — السبب: no repo-wide license; verify per skill before commercial use; QUARANTINED 2026-12-23: no repo-wide license; per-skill verification required before any use
