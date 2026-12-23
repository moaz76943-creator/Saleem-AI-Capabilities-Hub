# Best in editing — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[FFmpeg](../../catalog/cards/ffmpeg.md)** (`ffmpeg`) [TESTED/90] ترخيص: LGPL-2.1+ / GPL depending on build configuration - verify your build — وظيفته هنا: محرك المونتاج الأساسي: قص ودمج وفلترة وتصيير وتحليل صوت/صورة؛ عمود إنتاج الريلزات.
2. **[auto-editor (automatic silence/loudness cutting)](../../catalog/cards/auto-editor.md)** (`auto-editor`) [TESTED/84] ترخيص: Unlicense / public domain — وظيفته هنا: قص السكتات والأجزاء الثابتة آلياً وتصدير خط زمني؛ يعالج صمتاً فوق 0.22 ثانية.
3. **[PySceneDetect (scene cut detection)](../../catalog/cards/pyscenedetect.md)** (`pyscenedetect`) [TESTED/82] ترخيص: BSD-3-Clause — وظيفته هنا: كشف حدود المشاهد واللقطات الثابتة الطويلة؛ يعالج الملل البصري.
4. **[libass](../../catalog/cards/libass.md)** (`libass`) [TESTED/80] ترخيص: ISC — وظيفته هنا: حرق الكابشن العربي ASS بتوقيته على الفيديو عبر ffmpeg؛ يعالج كابشن RTL.
5. **[GL Transitions](../../catalog/cards/gl-transitions.md)** (`gl-transitions`) [TESTED/76] ترخيص: MIT — وظيفته هنا: انتقالات GLSL داخل المونتاج
6. **[ffmpeg-normalize (EBU R128 loudness normalization)](../../catalog/cards/ffmpeg-normalize.md)** (`ffmpeg-normalize`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: تطبيع جهارة الصوت EBU R128 دفعياً نحو هدف ‎-14 LUFS‎ للريلزات.
7. **[pysubs2 (subtitle file editing, ASS karaoke)](../../catalog/cards/pysubs2.md)** (`pysubs2`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: تحرير ترجمات ASS/SRT مع وسوم كاراوكي؛ لبناء كابشن عربي كلمة-كلمة.
8. **[LosslessCut (lossless trim/merge)](../../catalog/cards/losslesscut.md)** (`losslesscut`) [UNDER_REVIEW/unscored] ترخيص: GPL-2.0-only — وظيفته هنا: قص ودمج بلا إعادة ترميز؛ استخراج مقاطع فوري بلا خسارة جودة أو وقت.
9. **[Concat](../../catalog/cards/concat-editor.md)** (`concat-editor`) [UNDER_REVIEW/unscored] ترخيص: AGPL-3.0 — وظيفته هنا: مونتاج مع MCP
10. **[OpenCut](../../catalog/cards/opencut.md)** (`opencut`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: محرر خط زمني بديل CapCut
11. **[Kdenlive (non-linear video editor)](../../catalog/cards/kdenlive.md)** (`kdenlive`) [UNDER_REVIEW/unscored] ترخيص: GPL-3.0 — وظيفته هنا: محرر خط زمني متعدد المسارات مع بروكسي وكابشن؛ إصلاح إيقاع وهوك يدوياً. خارجي فقط (GPL).
12. **[Shotcut (non-linear video editor)](../../catalog/cards/shotcut.md)** (`shotcut`) [UNDER_REVIEW/unscored] ترخيص: GPL-3.0-or-later — وظيفته هنا: محرر خط زمني واسع الصيغ مع عدادات صوت؛ إصلاح جهارة وكابشن. خارجي فقط (GPL).
13. **[moviepy (Python video editing)](../../catalog/cards/moviepy.md)** (`moviepy`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: تركيب فيديو برمجياً فوق ffmpeg؛ تبعيات أثقل وتنزيل ffmpeg خاص يحتاج تدقيقاً.
14. **[TransNetV2 (neural shot boundary detection)](../../catalog/cards/transnetv2.md)** (`transnetv2`) [EXPERIMENTAL/unscored] ترخيص: MIT — وظيفته هنا: كشف حدود مشاهد عصبي أدق للانتقالات الناعمة من العتبات ⏳خاملة (لا تحديث >12 شهراً)
15. **[Cap (CapSoftware)](../../catalog/cards/cap-screen-recorder.md)** (`cap-screen-recorder`) [REJECTED/unscored] ترخيص: AGPL-3.0 core, MIT capture crates; commercial desktop license paid — وظيفته هنا: تسجيل وتحرير خفيف؛ مدفوع تجارياً فمرفوض. — السبب: commercial desktop use requires paid license ($29/yr+); free tier personal use only; no screen-recording need in Reels pipeline; OBS/ffmpeg cover
