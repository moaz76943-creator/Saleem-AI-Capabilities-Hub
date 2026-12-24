# قسم توليد الصوت (`voice-generation`)

أصوات TTS مرتبة حسب اللغة.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[TTS Script Guard Checker (ours)](../../catalog/cards/tts-script-guard-check.md)** [TESTED/80] — بوابة نص قبل أي نموذج صوت
2. **[sherpa-onnx (offline speech runtime)](../../catalog/cards/sherpa-onnx.md)** [TESTED/70] — مشغّل TTS/ASR محلي؛ اللغات والترخيص حسب كل نموذج صوت منفصل.
3. **[Piper (piper1-gpl)](../../catalog/cards/piper-tts.md)** [TESTED/64] — عربي أردني+ألماني+44 لغة CPU؛ محرك GPL وكل صوت ترخيصه منفصل commercial=UNKNOWN حتى فحص MODEL_CARD.

## كيف تختار

تجاري صريح داخل تطبيق؛ UNKNOWN لا يُعتمد تجارياً. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
