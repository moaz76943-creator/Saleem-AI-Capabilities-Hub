# قسم نماذج ذكاء اصطناعي (`ai-models`)

نماذج مجانية موثوقة: LLM ورؤية وصوت وتضمين وترجمة، مرتبة مع النوع والحجم وCPU/GPU وترخيص الكود والأوزان منفصلاً.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** [TESTED/80] — VAD كشف كلام خفيف MIT CPU
2. **[multilingual-e5-small](../../catalog/cards/multilingual-e5-small.md)** [TESTED/74] — تضمين 118M عربي/ألماني 384d MIT أوزان؛ TESTED 74 ديدوب مواضيع AUC 0.833 مقابل 0.292 أساس، علم مراجعة لا رفض
3. **[faster-whisper (CTranslate2 Whisper ASR)](../../catalog/cards/faster-whisper.md)** [TESTED/72] — ASR Whisper int8 CPU MIT، أوزان Whisper MIT

## كيف تختار

أوزان مرخصة تجارياً صراحة داخل تطبيق؛ غير التجاري مرفوض وUNKNOWN بلا اعتماد تجاري؛ CPU مقاس قبل الاعتماد. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
