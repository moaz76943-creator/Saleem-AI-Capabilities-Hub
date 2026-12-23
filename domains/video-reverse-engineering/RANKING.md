# Best in video-reverse-engineering — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[FFmpeg](../../catalog/cards/ffmpeg.md)** (`ffmpeg`) [TESTED/90] ترخيص: LGPL-2.1+ / GPL depending on build configuration - verify your build — وظيفته هنا: استخراج إطارات مفتاحية وبيانات صوت/صورة من ريلز ناجح لتحليل بنيته.
2. **[Reels Visual Critic](../../catalog/cards/reels-visual-critic.md)** (`reels-visual-critic`) [APPROVED/84] ترخيص: MIT — وظيفته هنا: نقد مقاس للهوك والحركة الوهمية والإيقاع؛ يقارن ريلزنا بالناجح.
3. **[PySceneDetect (scene cut detection)](../../catalog/cards/pyscenedetect.md)** (`pyscenedetect`) [TESTED/82] ترخيص: BSD-3-Clause — وظيفته هنا: تقطيع الريلز الناجح لمشاهد وقياس إيقاع القصات وطول اللقطات.
4. **[pyloudnorm (loudness meter)](../../catalog/cards/pyloudnorm.md)** (`pyloudnorm`) [TESTED/80] ترخيص: MIT — وظيفته هنا: قياس جهارة الريلز الناجح LUFS لمقارنتها بريلزنا
5. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** (`silero-vad`) [TESTED/80] ترخيص: MIT — وظيفته هنا: كشف مقاطع الكلام والصمت؛ قياس إيقاع الكلام والسكتات بالريلز الناجح.
6. **[youtube-transcript-api (captions fetcher)](../../catalog/cards/youtube-transcript-api.md)** (`youtube-transcript-api`) [TESTED/80] ترخيص: MIT — وظيفته هنا: جلب ترجمات/كابشن بتوقيت لتحليل الهوك والبنية، مقتطفات فقط
7. **[ImageHash (perceptual image hashing)](../../catalog/cards/imagehash.md)** (`imagehash`) [TESTED/78] ترخيص: BSD-2-Clause — وظيفته هنا: منحنى تغيّر بصري كل ثانيتين لريلز ناجح للتعلم البنيوي فقط
8. **[yt-dlp (video/audio metadata + captions downloader)](../../catalog/cards/yt-dlp.md)** (`yt-dlp`) [TESTED/78] ترخيص: Unlicense / public domain — وظيفته هنا: جلب بيانات وصفية وكابشن وصور مصغرة للتحليل البنيوي فقط، ضمن شروط المنصات والقانون؛ لا نسخ محتوى.
9. **[librosa (audio analysis)](../../catalog/cards/librosa.md)** (`librosa`) [TESTED/74] ترخيص: ISC — وظيفته هنا: تحليل إيقاع الصوت والسكتات والطاقة بالريلز الناجح
10. **[faster-whisper (CTranslate2 Whisper ASR)](../../catalog/cards/faster-whisper.md)** (`faster-whisper`) [TESTED/72] ترخيص: MIT code — وظيفته هنا: تفريغ كلام الريلز الناجح بتوقيت كلمات على CPU؛ تحليل الهوك والنص.
11. **[rea-video](../../catalog/cards/rea-video.md)** (`rea-video`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: تفكيك فيديو ناجح بنيوياً
12. **[whisper.cpp (local Whisper ASR, C/C++)](../../catalog/cards/whisper-cpp.md)** (`whisper-cpp`) [UNDER_REVIEW/unscored] ترخيص: MIT code — وظيفته هنا: تفريغ محلي خفيف C++ بتوقيتات؛ بديل أخف من whisperx على CPU.
13. **[Tesseract OCR (on-screen text extraction)](../../catalog/cards/tesseract-ocr.md)** (`tesseract-ocr`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 code and tessdata models — وظيفته هنا: قراءة نص الهوك/الكابشن المحروق من الإطارات (عربي) للتعلم البنيوي فقط.
14. **[WhisperX (word-level ASR timestamps)](../../catalog/cards/whisperx.md)** (`whisperx`) [UNDER_REVIEW/unscored] ترخيص: BSD-2-Clause code — وظيفته هنا: محاذاة قسرية بتوقيت كلمات أدق، لكنه ثقيل (torch) على CPU.
15. **[RapidOCR (light OCR, ONNX)](../../catalog/cards/rapidocr.md)** (`rapidocr`) [EXPERIMENTAL/unscored] ترخيص: Apache-2.0 code and derived PaddleOCR weights — وظيفته هنا: قراءة نص الهوك/الكابشن المحروق من الإطارات بخفة CPU
16. **[REA: Reverse Engineer Anything (morluto/rea)](../../catalog/cards/rea-reverse-engineer-anything.md)** (`rea-reverse-engineer-anything`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: تحليل بنية برامج لا فيديو؛ تعلم بنيوي قانوني فقط.
17. **[TransNetV2 (neural shot boundary detection)](../../catalog/cards/transnetv2.md)** (`transnetv2`) [EXPERIMENTAL/unscored] ترخيص: MIT — وظيفته هنا: كشف حدود مشاهد عصبي أدق للانتقالات الناعمة من العتبات ⏳خاملة (لا تحديث >12 شهراً)
