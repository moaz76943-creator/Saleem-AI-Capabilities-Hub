# قسم نماذج ذكاء اصطناعي (`ai-models`)

نماذج مجانية موثوقة: LLM ورؤية وصوت وتضمين وترجمة، مرتبة مع النوع والحجم وCPU/GPU وترخيص الكود والأوزان منفصلاً.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** [TESTED/80] — VAD كشف كلام خفيف MIT CPU
2. **[faster-whisper (CTranslate2 Whisper ASR)](../../catalog/cards/faster-whisper.md)** [TESTED/72] — ASR Whisper int8 CPU MIT، أوزان Whisper MIT
3. **[SILMA TTS v1](../../catalog/cards/silma-tts.md)** [UNDER_REVIEW/unscored] — TTS عربي تشكيل+استنساخ ~336M/1.3GB CPU، MIT كود/Apache أوزان

## كيف تختار

أوزان مرخصة تجارياً صراحة داخل تطبيق؛ غير التجاري مرفوض وUNKNOWN بلا اعتماد تجاري؛ CPU مقاس قبل الاعتماد. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
