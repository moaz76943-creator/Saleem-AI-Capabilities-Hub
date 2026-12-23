# قسم لغة ونص (`language`)

استخراج وتحويل نصوص ومستندات.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[MarkItDown (documents to Markdown)](../../catalog/cards/markitdown.md)** [TESTED/80] — Microsoft Python tool converting PDF/Office/HTML/images/audio and more to Markdown for LLM pipelines; optional LLM image descriptions excluded (paid/API).
2. **[faster-whisper (CTranslate2 Whisper ASR)](../../catalog/cards/faster-whisper.md)** [UNDER_REVIEW/unscored] — Whisper reimplementation on CTranslate2, word timestamps, CPU int8. 27,729 stars 2026-12-23. Lighter alternative to whisperx (torch) for caption sync; model weights license separate gate.
3. **[whisper.cpp (local Whisper ASR, C/C++)](../../catalog/cards/whisper-cpp.md)** [UNDER_REVIEW/unscored] — C/C++ port of OpenAI Whisper for fast local transcription/timestamps on CPU; lighter alternative to torch-based whisperx for Arabic caption-sync QA.

## كيف تختار

عربي RTL مقاس لا مفترض. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
