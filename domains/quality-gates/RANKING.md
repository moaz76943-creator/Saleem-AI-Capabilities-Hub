# Best in quality-gates — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[Language Data Audit](../../catalog/cards/language-data-audit.md)** (`language-data-audit`) [APPROVED/88] ترخيص: MIT — وظيفته هنا: تدقيق بيانات لغوية قراءة-فقط مع إثبات عدم التغيير بالبصمة.
2. **[Reels Visual Critic](../../catalog/cards/reels-visual-critic.md)** (`reels-visual-critic`) [APPROVED/84] ترخيص: MIT — وظيفته هنا: بوابة ريلز قبل الإرسال: هوك وحركة وهمية وإيقاع، بقياس لا انطباع.
3. **[Caption Guard Checker (ours)](../../catalog/cards/caption-guard-check.md)** (`caption-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة كابشن بجانب voice/sfx/cut guards
4. **[Cut Guard Checker (ours)](../../catalog/cards/cut-guard-check.md)** (`cut-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: قبل الرندر مع beat_plan، وبعده scene_pulse
5. **[Deliver Guard (final-file delivery spec)](../../catalog/cards/deliver-guard-check.md)** (`deliver-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة ملف نهائي: حاوية/ترميز/VFR/rotation.
6. **[Frame Guard Checker (ours)](../../catalog/cards/frame-guard-check.md)** (`frame-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة إطار قبل الحكم: blur/block/تباين كابشن مقاسة
7. **[Image Guard Checker (ours)](../../catalog/cards/image-guard-check.md)** (`image-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة صور بجانب hook/caption/voice guards
8. **[Metadata Guard Checker (ours)](../../catalog/cards/metadata-guard-check.md)** (`metadata-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: حارس نص المنشور قبل الجدولة: لغة الهوية وحدود المنصة والهاشتاغ والتسرب
9. **[Model Card Guard Checker (ours)](../../catalog/cards/model-guard-check.md)** (`model-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: عيب واحد يوقف الاعتماد
10. **[Motion Guard Checker (ours)](../../catalog/cards/motion-guard-check.md)** (`motion-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: حارس وميض/تقطيع حركة مُرندرة
11. **[pyloudnorm (loudness meter)](../../catalog/cards/pyloudnorm.md)** (`pyloudnorm`) [TESTED/80] ترخيص: MIT — وظيفته هنا: قياس جهارة الريلز الناجح LUFS لمقارنتها بريلزنا
12. **[Scene Pulse Checker (ours)](../../catalog/cards/scene-pulse-check.md)** (`scene-pulse-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: قبل الجدولة مع hook_check وbeat_plan
13. **[SFX Guard Checker (ours)](../../catalog/cards/sfx-guard-check.md)** (`sfx-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة صوت قبل المزج بجانب cut_guard وscene_pulse
14. **[Shot List Guard (rendered cuts vs plan + durations + flash)](../../catalog/cards/shot-list-guard-check.md)** (`shot-list-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة ملف نهائي: extra/missing cut ومدة لقطة وفلاش.
15. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** (`silero-vad`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة صمت/تقطيع كلام قبل المحاذاة؛ يمنع سكتات قاتلة للاحتفاظ.
16. **[Splice Guard (audio click at cuts)](../../catalog/cards/splice-guard-check.md)** (`splice-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة صوت ملف نهائي: قفزة/انحناءة عينة عند القص.
17. **[Step Guard (effective animation frame rate)](../../catalog/cards/step-guard-check.md)** (`step-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة سلاسة حركة قبل الجدولة.
18. **[Transition Guard (black/dip frames)](../../catalog/cards/transition-guard-check.md)** (`transition-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة ملف نهائي: انتقال أسود وسط الريلز يفشل مغلقاً.
19. **[TTS Script Guard Checker (ours)](../../catalog/cards/tts-script-guard-check.md)** (`tts-script-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: عيب واحد = خروج 1 يوقف التوليد
20. **[Video Guard Checker (ours)](../../catalog/cards/video-guard-check.md)** (`video-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: عيب واحد = خروج 1 يوقف التركيب
21. **[Voice Guard Checker (ours)](../../catalog/cards/voice-guard-check.md)** (`voice-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة صوت قبل المزج بجانب sfx_guard وcut_guard
22. **[video-qa-mcp (motion/facts critique gate)](../../catalog/cards/video-qa-mcp.md)** (`video-qa-mcp`) [TESTED/79] ترخيص: MIT — وظيفته هنا: حركة رتيبة/ازدحام حركة/أرقام مختلقة في الكابشن.
23. **[Fairforth Align (20M CPU forced aligner)](../../catalog/cards/fairforth-align.md)** (`fairforth-align`) [TESTED/78] ترخيص: Apache-2.0 code and weights — وظيفته هنا: Sentence-start MAE 19ms vs segment boundaries; feeds held-highlight gate
24. **[ImageHash (perceptual image hashing)](../../catalog/cards/imagehash.md)** (`imagehash`) [TESTED/78] ترخيص: BSD-2-Clause — وظيفته هنا: بوابة جمود/تغيّر إطارات رخيصة قبل النشر بجانب pyscenedetect
25. **[shortform-qc (pre-publish short-form QC gate)](../../catalog/cards/shortform-qc.md)** (`shortform-qc`) [TESTED/78] ترخيص: Apache-2.0 — وظيفته هنا: بوابة صوت ملف نهائي: قفزة/انحناءة عينة عند القص.
26. **[GitHub Spec Kit](../../catalog/cards/spec-kit.md)** (`spec-kit`) [TESTED/78] ترخيص: MIT — وظيفته هنا: بوابات clarify/analyze/checklist قبل التنفيذ.
27. **[agnix (agent config linter)](../../catalog/cards/agnix.md)** (`agnix`) [TESTED/76] ترخيص: MIT OR Apache-2.0 — وظيفته هنا: فحص ملفات تعليمات الوكلاء ومهارات MCP؛ يمنع تعليمات مكسورة.
28. **[reelbench-skills (video-shots/video-sync/video-scrub)](../../catalog/cards/reelbench-skills.md)** (`reelbench-skills`) [TESTED/76] ترخيص: Apache-2.0 — وظيفته هنا: 15 بوابة جودة على كل استدعاء حسب المصدر
29. **[Tesseract OCR (on-screen text extraction)](../../catalog/cards/tesseract-ocr.md)** (`tesseract-ocr`) [TESTED/76] ترخيص: Apache-2.0 code and tessdata models — وظيفته هنا: بوابة كابشن: قراءة النص المحروق من إطارات للتحقق من سلامته.
30. **[Lighthouse (web audit: performance/SEO/accessibility)](../../catalog/cards/lighthouse.md)** (`lighthouse`) [TESTED/74] ترخيص: Apache-2.0 — وظيفته هنا: تدقيق صفحات ويب (أداء/SEO/وصولية) محلياً؛ لصفحات البيع لا الريلزات.
31. **[takecheck (duplicate-replay/blank take QC)](../../catalog/cards/takecheck.md)** (`takecheck`) [TESTED/74] ترخيص: MIT — وظيفته هنا: تكرار إطارات غير متتالٍ + إطارات فارغة؛ frozen/flicker استشاري فقط.
32. **[Wasmer (WebAssembly runtime)](../../catalog/cards/wasmer.md)** (`wasmer`) [TESTED/72] ترخيص: MIT — وظيفته هنا: بوابة عزل للأدوات بصيغة Wasm قبل أي تشغيل.
33. **[eSpeak NG (formant speech synthesizer)](../../catalog/cards/espeak-ng.md)** (`espeak-ng`) [TESTED/62] ترخيص: GPL-3.0 — وظيفته هنا: فحص فونيمات عربي دون اتصال لاكتشاف أخطاء نطق؛ ليس صوت ريلز.
34. **[whisper.cpp (local Whisper ASR, C/C++)](../../catalog/cards/whisper-cpp.md)** (`whisper-cpp`) [TESTED/58] ترخيص: MIT code — وظيفته هنا: بوابة نطق: تفريغ الصوت المولّد ومقارنته بالنص قبل الرندر.
35. **[Microsoft SkillOpt](../../catalog/cards/microsoft-skillopt.md)** (`microsoft-skillopt`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: محسن مهارات وكلاء ببوابات تحقق؛ اختبار معزول قبل درجة
36. **[detekt (Kotlin static analysis)](../../catalog/cards/detekt.md)** (`detekt`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: تحليل ساكن لكود Kotlin؛ بوابة جودة تطبيقات أندرويد.
37. **[RapidOCR (light OCR, ONNX)](../../catalog/cards/rapidocr.md)** (`rapidocr`) [EXPERIMENTAL/unscored] ترخيص: Apache-2.0 code and derived PaddleOCR weights — وظيفته هنا: قراءة نص الهوك/الكابشن المحروق من الإطارات بخفة CPU
38. **[Roborazzi (JVM Android screenshot testing)](../../catalog/cards/roborazzi.md)** (`roborazzi`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: اختبار لقطات شاشة أندرويد على JVM بلا جهاز؛ كشف كسر واجهة.
39. **[Maestro](../../catalog/cards/maestro.md)** (`maestro`) [EXPERIMENTAL/unscored] ترخيص: Apache-2.0 — وظيفته هنا: اختبار واجهة أندرويد/ويب بتدفقات YAML؛ محاكي/جهاز اختبار فقط.
40. **[Paparazzi (Android screen rendering without device)](../../catalog/cards/paparazzi.md)** (`paparazzi`) [DEPRECATED/unscored] ترخيص: Apache-2.0 — وظيفته هنا: لقطات شاشة أندرويد على JVM؛ مكرر تقريباً مع roborazzi الأعلى. — السبب: incompatible with Robolectric (per Roborazzi README comparison); layoutlib rendering differs from real devices; Arabic RTL shaping unmeasured
41. **[Snyk Agent Scan (MCP/skill security scanner)](../../catalog/cards/snyk-agent-scan.md)** (`snyk-agent-scan`) [DEPRECATED/unscored] ترخيص: Apache-2.0 code — وظيفته هنا: فحص مهارات/MCP لكن التحليل سحابي عند Snyk؛ أخيراً لخصوصية وحدود مجانية. — السبب: cloud analysis of local configs; daily free-tier limit; vendor account required; Resolved 2026-12-23: cloud analysis + account/token, FREE_LIMITED; local SkillSpector preferred.
42. **[ModCluster scene-cut detector (int8 ONNX)](../../catalog/cards/modcluster-scenecut.md)** (`modcluster-scenecut`) [REJECTED/unscored] ترخيص: Apache-2.0 — وظيفته هنا: مرفوض: إنذارات كاذبة gradual/flash/pan. — السبب: gradual class unusable on 2.5D motion; flash/pan false hard cuts; landscape 48x27 input squashes vertical
43. **[release-audit.py (ambiguous)](../../catalog/cards/release-audit-py.md)** (`release-audit-py`) [REJECTED/unscored] ترخيص: UNKNOWN — وظيفته هنا: تدقيق إصدار غامض المصدر، مرفوض — السبب: ambiguous identity; license unknown
