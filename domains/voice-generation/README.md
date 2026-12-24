# قسم توليد الصوت (`voice-generation`)

أصوات TTS مرتبة حسب اللغة.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[sherpa-onnx (offline speech runtime)](../../catalog/cards/sherpa-onnx.md)** [TESTED/70] — مشغّل TTS/ASR محلي؛ اللغات والترخيص حسب كل نموذج صوت منفصل.
2. **[SILMA TTS v1](../../catalog/cards/silma-tts.md)** [UNDER_REVIEW/unscored] — عربي فصحى+إنجليزي، تشكيل كامل واستنساخ <8ث؛ كود MIT وأوزان Apache تجارية صريحة. مرشح صوت Saleem الأول محلياً.
3. **[Habibi-TTS (Arabic dialectal TTS, MSA specialized model)](../../catalog/cards/habibi-tts.md)** [UNDER_REVIEW/unscored] — عربي: فصحى+لهجات متخصصة Apache؛ Unified/SAU/UAE غير تجارية مستبعدة. استنساخ بمرجع مأذون فقط.

## كيف تختار

تجاري صريح داخل تطبيق؛ UNKNOWN لا يُعتمد تجارياً. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
