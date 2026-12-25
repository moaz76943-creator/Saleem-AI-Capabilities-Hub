# Best in simulation — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[FFmpeg](../../catalog/cards/ffmpeg.md)** (`ffmpeg`) [TESTED/90] ترخيص: LGPL-2.1+ / GPL depending on build configuration - verify your build — وظيفته هنا: رندر بروكسي ومقارنة متغيرات
2. **[auto-editor (automatic silence/loudness cutting)](../../catalog/cards/auto-editor.md)** (`auto-editor`) [TESTED/84] ترخيص: Unlicense / public domain — وظيفته هنا: قص صمت قابل للقياس
3. **[Reels Visual Critic](../../catalog/cards/reels-visual-critic.md)** (`reels-visual-critic`) [APPROVED/84] ترخيص: MIT — وظيفته هنا: نقد بصري قبل/بعد
4. **[sqlite-utils (SQLite CLI/Python)](../../catalog/cards/sqlite-utils.md)** (`sqlite-utils`) [TESTED/84] ترخيص: Apache-2.0 — وظيفته هنا: بيانات عينة واستعلام
5. **[Beat Plan Template (ours)](../../catalog/cards/beat-plan-template.md)** (`beat-plan-template`) [TESTED/82] ترخيص: MIT — وظيفته هنا: عيوب مزروعة 11 نوعاً 100/100 و300 سليمة بلا إيجابي كاذب
6. **[PySceneDetect (scene cut detection)](../../catalog/cards/pyscenedetect.md)** (`pyscenedetect`) [TESTED/82] ترخيص: BSD-3-Clause — وظيفته هنا: كشف مشاهد في عينة
7. **[Caption Guard Checker (ours)](../../catalog/cards/caption-guard-check.md)** (`caption-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: 10 عيوب مزروعة 50/50 و300 سليم 0 إيجابي كاذب
8. **[Cut Guard Checker (ours)](../../catalog/cards/cut-guard-check.md)** (`cut-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: عيوب مزروعة 6 أنواع كُشفت 100/100
9. **[Film Scene Method (ours)](../../catalog/cards/film-scene-method.md)** (`film-scene-method`) [TESTED/80] ترخيص: MIT — وظيفته هنا: فحص خطة ومعاينة رمادية قبل الرندر
10. **[Frame Guard Checker (ours)](../../catalog/cards/frame-guard-check.md)** (`frame-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: عيوب مزروعة: ضبابية/تكبير/CRF45/شريط ساطع كُشفت كلها
11. **[Image Guard Checker (ours)](../../catalog/cards/image-guard-check.md)** (`image-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: 60 مجموعة سليمة 0 إيجابي كاذب و10 عيوب مزروعة كُشفت
12. **[Metadata Guard Checker (ours)](../../catalog/cards/metadata-guard-check.md)** (`metadata-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: حارس نص المنشور قبل الجدولة: لغة الهوية وحدود المنصة والهاشتاغ والتسرب
13. **[Model Card Guard Checker (ours)](../../catalog/cards/model-guard-check.md)** (`model-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: محاكاة 300 سليم/9 عيوب
14. **[Motion Guard Checker (ours)](../../catalog/cards/motion-guard-check.md)** (`motion-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: حارس وميض/تقطيع حركة مُرندرة
15. **[Scene Pulse Checker (ours)](../../catalog/cards/scene-pulse-check.md)** (`scene-pulse-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: عيوب مزروعة: ميتة/سلايدشو/زوم كُشفت، ضجيج حد موثّق
16. **[SFX Guard Checker (ours)](../../catalog/cards/sfx-guard-check.md)** (`sfx-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: عيوب مزروعة 100/100 و300 سليم بلا إيجابي كاذب
17. **[TTS Script Guard Checker (ours)](../../catalog/cards/tts-script-guard-check.md)** (`tts-script-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: محاكاة 300 سليم/9 عيوب مزروعة
18. **[Video Guard Checker (ours)](../../catalog/cards/video-guard-check.md)** (`video-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: محاكاة 40 سليم/10 عيوب مزروعة
19. **[Voice Guard Checker (ours)](../../catalog/cards/voice-guard-check.md)** (`voice-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: 8 عيوب مزروعة 50/50 و300 سليم 3 إيجابي كاذب موثق
20. **[A/B Decision Guard (ours)](../../catalog/cards/ab-decision-guard.md)** (`ab-decision-guard`) [TESTED/78] ترخيص: MIT — وظيفته هنا: Views+completions per variant -> Wilson CI, two-proportion z-test, WINNER only at p<0.05 and >=5% lift, else INCONCLUSIVE + views needed. Stops crowning noise at tiny view counts.
21. **[Retention Exit Analyzer (ours)](../../catalog/cards/retention-exit-analyzer.md)** (`retention-exit-analyzer`) [TESTED/78] ترخيص: MIT — وظيفته هنا: Per-second retention CSV -> hook 2s, completion, mean, biggest drop, 3s exit window, A/B winner; plus signal_calibration.py backtesting whether trusted pre-publish signals predict real outcomes on mature published Reels.
22. **[yt-dlp (video/audio metadata + captions downloader)](../../catalog/cards/yt-dlp.md)** (`yt-dlp`) [TESTED/78] ترخيص: Unlicense / public domain — وظيفته هنا: بيانات موضوع حقيقية للعينة
23. **[reelbench-skills (video-shots/video-sync/video-scrub)](../../catalog/cards/reelbench-skills.md)** (`reelbench-skills`) [TESTED/76] ترخيص: Apache-2.0 — وظيفته هنا: إيقاع لقطات ومنحنى حركة لمعايرة متغيرات المحاكاة
24. **[GL Transitions](../../catalog/cards/gl-transitions.md)** (`gl-transitions`) [TESTED/75] ترخيص: MIT — وظيفته هنا: انتقالات GLSL للتجربة
25. **[Hugging Face Transformers](../../catalog/cards/transformers.md)** (`transformers`) [TESTED/70] ترخيص: Apache-2.0 — وظيفته هنا: تشغيل مرشحين على عينات
26. **[Higgsfield Previz to Film](../../catalog/cards/higgsfield-previz-to-film.md)** (`higgsfield-previz-to-film`) [EXPERIMENTAL/unscored] ترخيص: UNKNOWN — وظيفته هنا: previz رمادي رخيص قبل الرندر
27. **[Higgsfield Film Take Check](../../catalog/cards/higgsfield-film-take-check.md)** (`higgsfield-film-take-check`) [EXPERIMENTAL/unscored] ترخيص: UNKNOWN — وظيفته هنا: قبل/بعد بأقل تغيير وقياس
28. **[Higgsfield Film Scene Plan](../../catalog/cards/higgsfield-film-scene-plan.md)** (`higgsfield-film-scene-plan`) [EXPERIMENTAL/unscored] ترخيص: UNKNOWN — وظيفته هنا: خطة قابلة للفحص قبل المحاكاة
29. **[Microsoft SkillOpt](../../catalog/cards/microsoft-skillopt.md)** (`microsoft-skillopt`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: محسن مهارات وكلاء ببوابات تحقق؛ اختبار معزول قبل درجة
30. **[MoneyPrinterTurbo](../../catalog/cards/moneyprinterturbo.md)** (`moneyprinterturbo`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: يُختبر على عينة موحدة
