# Best in shared — مرتب من الأفضل للأقل

معيار الترتيب (دائم): 1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[Agent Skills specification](../../catalog/cards/agent-skills-spec.md)** (`agent-skills-spec`) [TESTED/88] ترخيص: Apache-2.0 — وظيفته هنا: Open SKILL.md format with progressive disclosure, adopted across agent platforms.
2. **[Agent Handoff & Resume](../../catalog/cards/agent-handoff-resume.md)** (`agent-handoff-resume`) [APPROVED/86] ترخيص: MIT — وظيفته هنا: Compact resume file + validator for handoff between models/accounts/chats.
3. **[Reels Visual Critic](../../catalog/cards/reels-visual-critic.md)** (`reels-visual-critic`) [APPROVED/84] ترخيص: MIT — وظيفته هنا: Measured + viewer-perspective Reel critique: hook, static/fake motion, pacing.
4. **[Anthropic Skills (reference)](../../catalog/cards/anthropics-skills.md)** (`anthropics-skills`) [UNDER_REVIEW/unscored] ترخيص: per-skill — وظيفته هنا: Reference/example skills; per-skill licenses, some source-available - check each folder.
5. **[Snyk Agent Scan (MCP/skill security scanner)](../../catalog/cards/snyk-agent-scan.md)** (`snyk-agent-scan`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 code — وظيفته هنا: Scanner for MCP servers and agent skills; analysis runs against Snyk cloud API.
6. **[Vercel skills CLI](../../catalog/cards/vercel-skills-cli.md)** (`vercel-skills-cli`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: Installer CLI for Agent Skills across many agents (npx skills add). Audit skills before installing.
7. **[agy-fast](../../catalog/cards/agy-fast.md)** (`agy-fast`) [QUARANTINED/unscored] ترخيص: MIT — وظيفته هنا: MCP accelerator plugin for Google Antigravity claiming large token/turn reductions. Vendor claims only, unverified. — السبب: quota claims unverified; intercepts agent traffic - security review mandatory
