# Best in quality-gates — مرتب من الأفضل للأقل

معيار الترتيب (دائم): 1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[Language Data Audit](../../catalog/cards/language-data-audit.md)** (`language-data-audit`) [APPROVED/88] ترخيص: MIT — وظيفته هنا: تدقيق بيانات لغوية قراءة-فقط مع إثبات عدم التغيير بالبصمة.
2. **[Reels Visual Critic](../../catalog/cards/reels-visual-critic.md)** (`reels-visual-critic`) [APPROVED/84] ترخيص: MIT — وظيفته هنا: بوابة ريلز قبل الإرسال: هوك وحركة وهمية وإيقاع، بقياس لا انطباع.
3. **[whisper.cpp (local Whisper ASR, C/C++)](../../catalog/cards/whisper-cpp.md)** (`whisper-cpp`) [UNDER_REVIEW/unscored] ترخيص: MIT code — وظيفته هنا: بوابة نطق: تفريغ الصوت المولّد ومقارنته بالنص قبل الرندر.
4. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** (`silero-vad`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: بوابة صمت/تقطيع كلام قبل المحاذاة؛ يمنع سكتات قاتلة للاحتفاظ.
5. **[Tesseract OCR (on-screen text extraction)](../../catalog/cards/tesseract-ocr.md)** (`tesseract-ocr`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 code and tessdata models — وظيفته هنا: بوابة كابشن: قراءة النص المحروق من إطارات للتحقق من سلامته.
6. **[eSpeak NG (formant speech synthesizer)](../../catalog/cards/espeak-ng.md)** (`espeak-ng`) [UNDER_REVIEW/unscored] ترخيص: GPL-3.0 — وظيفته هنا: فحص فونيمات عربي دون اتصال لاكتشاف أخطاء نطق؛ ليس صوت ريلز.
7. **[agnix (agent config linter)](../../catalog/cards/agnix.md)** (`agnix`) [UNDER_REVIEW/unscored] ترخيص: MIT OR Apache-2.0 — وظيفته هنا: فحص ملفات تعليمات الوكلاء ومهارات MCP؛ يمنع تعليمات مكسورة.
8. **[detekt (Kotlin static analysis)](../../catalog/cards/detekt.md)** (`detekt`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: تحليل ساكن لكود Kotlin؛ بوابة جودة تطبيقات أندرويد.
9. **[Roborazzi (JVM Android screenshot testing)](../../catalog/cards/roborazzi.md)** (`roborazzi`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: اختبار لقطات شاشة أندرويد على JVM بلا جهاز؛ كشف كسر واجهة.
10. **[Lighthouse (web audit: performance/SEO/accessibility)](../../catalog/cards/lighthouse.md)** (`lighthouse`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: تدقيق صفحات ويب (أداء/SEO/وصولية) محلياً؛ لصفحات البيع لا الريلزات.
11. **[Maestro](../../catalog/cards/maestro.md)** (`maestro`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: اختبار واجهة أندرويد/ويب بتدفقات YAML؛ محاكي/جهاز اختبار فقط.
12. **[Snyk Agent Scan (MCP/skill security scanner)](../../catalog/cards/snyk-agent-scan.md)** (`snyk-agent-scan`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 code — وظيفته هنا: فحص مهارات/MCP لكن التحليل سحابي عند Snyk؛ أخيراً لخصوصية وحدود مجانية.
13. **[Paparazzi (Android screen rendering without device)](../../catalog/cards/paparazzi.md)** (`paparazzi`) [DEPRECATED/unscored] ترخيص: Apache-2.0 — وظيفته هنا: لقطات شاشة أندرويد على JVM؛ مكرر تقريباً مع roborazzi الأعلى. — السبب: incompatible with Robolectric (per Roborazzi README comparison); layoutlib rendering differs from real devices; Arabic RTL shaping unmeasured
