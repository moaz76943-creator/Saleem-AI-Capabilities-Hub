# قسم بوابات جودة (`quality-gates`)

فحوص تمنع الخطأ قبل النشر.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[Language Data Audit](../../catalog/cards/language-data-audit.md)** [APPROVED/88] — تدقيق بيانات لغوية قراءة-فقط مع إثبات عدم التغيير بالبصمة.
2. **[Reels Visual Critic](../../catalog/cards/reels-visual-critic.md)** [APPROVED/84] — بوابة ريلز قبل الإرسال: هوك وحركة وهمية وإيقاع، بقياس لا انطباع.
3. **[whisper.cpp (local Whisper ASR, C/C++)](../../catalog/cards/whisper-cpp.md)** [UNDER_REVIEW/unscored] — بوابة نطق: تفريغ الصوت المولّد ومقارنته بالنص قبل الرندر.

## كيف تختار

Pass/Fail قاتلة قبل أي درجة مركبة. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
