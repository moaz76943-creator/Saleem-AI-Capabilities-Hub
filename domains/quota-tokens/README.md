# قسم حصة وتوكنز (`quota-tokens`)

إدارة حصص النماذج والبدائل.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[llmfit (local LLM hardware fit)](../../catalog/cards/llmfit.md)** [TESTED/76] — يمنع تنزيل نماذج لا تعمل على CPU فيوفر وقتاً وحصة.
2. **[Headroom (agent context compression)](../../catalog/cards/headroom.md)** [TESTED/72] — ضغط JSON متكرر 12290→6591 حرف (-46%) مختبر محلياً.
3. **[GitIngest (repo to LLM digest, local CLI)](../../catalog/cards/gitingest.md)** [TESTED/74] — يقدّر توكن قبل الإرسال؛ لكنه ضخم، rg أوفر.

## كيف تختار

لا تخفيض مستوى صامت. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
