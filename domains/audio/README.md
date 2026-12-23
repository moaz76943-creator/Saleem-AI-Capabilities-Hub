# قسم صوت (`audio`)

معالجة صوت وكشف كلام ومزامنة.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[pyloudnorm (loudness meter)](../../catalog/cards/pyloudnorm.md)** [TESTED/80] — قياس جهارة الريلز الناجح LUFS لمقارنتها بريلزنا
2. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** [TESTED/80] — كشف مقاطع الكلام والصمت؛ قياس إيقاع الكلام والسكتات بالريلز الناجح.
3. **[ffmpeg-normalize (EBU R128 loudness normalization)](../../catalog/cards/ffmpeg-normalize.md)** [TESTED/74] — Python wrapper around ffmpeg loudnorm for batch EBU R128 normalization. 1,554 stars 2026-12-23. Relevant to -14 LUFS Reels target.

## كيف تختار

بوابة WER قبل أي اعتماد. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
