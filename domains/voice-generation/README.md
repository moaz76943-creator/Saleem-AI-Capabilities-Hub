# قسم توليد الصوت (`voice-generation`)

أصوات TTS مرتبة حسب اللغة.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[Phoneme guard (Kokoro/espeak heteronym gate)](../../catalog/cards/phoneme-guard-check.md)** [TESTED/80] — يمسك نطق heteronym الخاطئ قبل توليد Kokoro
2. **[TTS Script Guard Checker (ours)](../../catalog/cards/tts-script-guard-check.md)** [TESTED/80] — بوابة نص قبل أي نموذج صوت
3. **[Pocket TTS (Kyutai 100M CPU English)](../../catalog/cards/pocket-tts.md)** [TESTED/74] — مختبر ضيق 74: أوضح بديل مقاس لـKokoro بنص مباشر وصمت رأس صفر، لكن CC-BY و198MB وسرعة ~1x؛ سماع بشري وقرار Saleem قبل أي استبدال.

## كيف تختار

تجاري صريح داخل تطبيق؛ UNKNOWN لا يُعتمد تجارياً. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
