# قسم نماذج ذكاء اصطناعي (`ai-models`)

نماذج مجانية موثوقة: LLM ورؤية وصوت وتضمين وترجمة، مرتبة مع النوع والحجم وCPU/GPU وترخيص الكود والأوزان منفصلاً.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[Model Card Guard Checker (ours)](../../catalog/cards/model-guard-check.md)** [TESTED/80] — بوابة ترخيص أوزان وحجم قبل التنزيل
2. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** [TESTED/80] — VAD كشف كلام خفيف MIT CPU
3. **[Depth Anything V2 Small (ONNX depth parallax)](../../catalog/cards/depth-anything-v2-small.md)** [TESTED/78] — 20M wav2vec2 CTC aligner, int8 ONNX 27MB Apache-2.0

## كيف تختار

أوزان مرخصة تجارياً صراحة داخل تطبيق؛ غير التجاري مرفوض وUNKNOWN بلا اعتماد تجاري؛ CPU مقاس قبل الاعتماد. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
