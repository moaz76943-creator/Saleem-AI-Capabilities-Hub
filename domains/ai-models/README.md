# قسم نماذج ذكاء اصطناعي (`ai-models`)

نماذج مجانية موثوقة: LLM ورؤية وصوت وتضمين وترجمة، مرتبة مع النوع والحجم وCPU/GPU وترخيص الكود والأوزان منفصلاً.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[Model Card Guard Checker (ours)](../../catalog/cards/model-guard-check.md)** [TESTED/80] — بوابة ترخيص أوزان وحجم قبل التنزيل
2. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** [TESTED/80] — VAD كشف كلام خفيف MIT CPU
3. **[llmfit (local LLM hardware fit)](../../catalog/cards/llmfit.md)** [TESTED/76] — يرتب 16400 نموذج محلي حسب عتادك قبل التنزيل (مختبر 2.4ث).

## كيف تختار

أوزان مرخصة تجارياً صراحة داخل تطبيق؛ غير التجاري مرفوض وUNKNOWN بلا اعتماد تجاري؛ CPU مقاس قبل الاعتماد. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
