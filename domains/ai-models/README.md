# قسم نماذج ذكاء اصطناعي (`ai-models`)

نماذج مجانية موثوقة: LLM ورؤية وصوت وتضمين وترجمة، مرتبة مع النوع والحجم وCPU/GPU وترخيص الكود والأوزان منفصلاً.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[SILMA TTS v1](../../catalog/cards/silma-tts.md)** [UNDER_REVIEW/unscored] — TTS عربي تشكيل+استنساخ ~336M/1.3GB CPU، MIT كود/Apache أوزان
2. **[llama.cpp](../../catalog/cards/llama-cpp.md)** [UNDER_REVIEW/unscored] — محرك تشغيل نماذج GGUF على CPU، MIT؛ ترخيص النموذج منفصل دائماً
3. **[Qwen3-4B](../../catalog/cards/qwen3-4b.md)** [UNDER_REVIEW/unscored] — LLM 4B عربي/ألماني/إنجليزي، Q4 ~2.5GB CPU عبر llama.cpp، Apache أوزان

## كيف تختار

أوزان مرخصة تجارياً صراحة داخل تطبيق؛ غير التجاري مرفوض وUNKNOWN بلا اعتماد تجاري؛ CPU مقاس قبل الاعتماد. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
