# قسم صوت (`audio`)

معالجة صوت وكشف كلام ومزامنة.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[pyloudnorm (loudness meter)](../../catalog/cards/pyloudnorm.md)** [TESTED/80] — قياس جهارة الريلز الناجح LUFS لمقارنتها بريلزنا
2. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** [TESTED/80] — كشف مقاطع الكلام والصمت؛ قياس إيقاع الكلام والسكتات بالريلز الناجح.
3. **[YAMNet zero-music guard (Google Apache-2.0 ONNX)](../../catalog/cards/yamnet-music-guard.md)** [TESTED/80] — كاشف موسيقى YAMNet على الموجة الخام: بوابة صفر-موسيقى مقاسة، تلتقط فراشاً مدفوناً ‎-25dB تحت الصوت

## كيف تختار

بوابة WER قبل أي اعتماد. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
