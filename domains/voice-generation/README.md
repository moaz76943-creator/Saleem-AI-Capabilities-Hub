# قسم توليد الصوت (`voice-generation`)

أصوات TTS مرتبة حسب اللغة.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[Phoneme guard (Kokoro/espeak heteronym gate)](../../catalog/cards/phoneme-guard-check.md)** [TESTED/80] — يمسك نطق heteronym الخاطئ قبل توليد Kokoro
2. **[TTS Script Guard Checker (ours)](../../catalog/cards/tts-script-guard-check.md)** [TESTED/80] — بوابة نص قبل أي نموذج صوت
3. **[Voice assemble (trimmed clips, exact gaps, honest voice-times)](../../catalog/cards/voice-assemble-check.md)** [TESTED/80] — فجوات دقيقة وأزمنة صادقة بعد قص صمت المقاطع

## كيف تختار

تجاري صريح داخل تطبيق؛ UNKNOWN لا يُعتمد تجارياً. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
