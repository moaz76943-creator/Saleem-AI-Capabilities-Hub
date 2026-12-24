# Best in quota-tokens — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[llmfit (local LLM hardware fit)](../../catalog/cards/llmfit.md)** (`llmfit`) [TESTED/76] ترخيص: MIT — وظيفته هنا: يمنع تنزيل نماذج لا تعمل على CPU فيوفر وقتاً وحصة.
2. **[Headroom (agent context compression)](../../catalog/cards/headroom.md)** (`headroom`) [TESTED/72] ترخيص: Apache-2.0 — وظيفته هنا: ضغط JSON متكرر 12290→6591 حرف (-46%) مختبر محلياً.
3. **[GitIngest (repo to LLM digest, local CLI)](../../catalog/cards/gitingest.md)** (`gitingest`) [TESTED/74] ترخيص: MIT — وظيفته هنا: يقدّر توكن قبل الإرسال؛ لكنه ضخم، rg أوفر. ⏳خاملة (لا تحديث >12 شهراً)
4. **[Ponytail (DietrichGebert)](../../catalog/cards/ponytail.md)** (`ponytail`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: خفض توكنز الإخراج المقاس
5. **[claude-mem (thedotmack)](../../catalog/cards/claude-mem.md)** (`claude-mem`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: فهرس 50-100 توكن بدل إعادة قراءة
6. **[LLMLingua (prompt/context compression)](../../catalog/cards/llmlingua.md)** (`llmlingua`) [UNDER_REVIEW/unscored] ترخيص: MIT code — وظيفته هنا: ضغط برومبت/سياق بادعاءات كبيرة؛ يحتاج قياس فقد معنى عربي قبل اعتماد.
7. **[Repomix (repo-to-AI-file packer)](../../catalog/cards/repomix.md)** (`repomix`) [DEPRECATED/unscored] ترخيص: MIT — وظيفته هنا: حزم مستودع بملف واحد مع عدّ توكنز وفحص أسرار؛ يقلل حرق السياق. — السبب: packed output can leak secrets/private code if exclusions fail - human review mandatory before sending anywhere; token counts are estimates per tokenizer; 2026-12-23 resolved vs bots/motion/skills additions: duplicate/low reels value, reversible
8. **[code2prompt (codebase to LLM prompt)](../../catalog/cards/code2prompt.md)** (`code2prompt`) [DEPRECATED/unscored] ترخيص: MIT — وظيفته هنا: تحويل كود لبرومبت واحد مع عدّ توكنز وقوالب؛ بديل أخف. — السبب: smaller ecosystem than repomix; exclusion/secret behavior unmeasured
9. **[FreeLLM API](../../catalog/cards/freellmapi.md)** (`freellmapi`) [REJECTED/unscored] ترخيص: MIT — وظيفته هنا: مجمّع حصص مرفوض — السبب: خطر شروط مزودين وإغلاق حساب; مفاتيح كثيرة سطح هجوم
