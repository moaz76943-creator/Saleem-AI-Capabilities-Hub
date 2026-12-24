# قسم بوابات جودة (`quality-gates`)

فحوص تمنع الخطأ قبل النشر.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[Language Data Audit](../../catalog/cards/language-data-audit.md)** [APPROVED/88] — تدقيق بيانات لغوية قراءة-فقط مع إثبات عدم التغيير بالبصمة.
2. **[Reels Visual Critic](../../catalog/cards/reels-visual-critic.md)** [APPROVED/84] — بوابة ريلز قبل الإرسال: هوك وحركة وهمية وإيقاع، بقياس لا انطباع.
3. **[Caption Guard Checker (ours)](../../catalog/cards/caption-guard-check.md)** [TESTED/80] — بوابة كابشن بجانب voice/sfx/cut guards

## كيف تختار

Pass/Fail قاتلة قبل أي درجة مركبة. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
