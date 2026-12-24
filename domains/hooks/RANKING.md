# Best in hooks — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[FFmpeg](../../catalog/cards/ffmpeg.md)** (`ffmpeg`) [TESTED/90] ترخيص: LGPL-2.1+ / GPL depending on build configuration - verify your build — وظيفته هنا: استخراج إطارات أول ثانيتين وcontact sheet للفحص
2. **[auto-editor (automatic silence/loudness cutting)](../../catalog/cards/auto-editor.md)** (`auto-editor`) [TESTED/84] ترخيص: Unlicense / public domain — وظيفته هنا: قص سكتة البداية حتى يبدأ الهوك فوراً
3. **[Reels Visual Critic](../../catalog/cards/reels-visual-critic.md)** (`reels-visual-critic`) [APPROVED/84] ترخيص: MIT — وظيفته هنا: فحص أول ثانيتين: جمود/حركة الهوك قبل النشر
4. **[Motion](../../catalog/cards/motion.md)** (`motion`) [TESTED/83] ترخيص: MIT — وظيفته هنا: حركة دخول ناعمة لعنصر الهوك
5. **[Beat Plan Template (ours)](../../catalog/cards/beat-plan-template.md)** (`beat-plan-template`) [TESTED/82] ترخيص: MIT — وظيفته هنا: هوك سؤال ≤9 كلمات شرط خطة قبل الإنتاج
6. **[PySceneDetect (scene cut detection)](../../catalog/cards/pyscenedetect.md)** (`pyscenedetect`) [TESTED/82] ترخيص: BSD-3-Clause — وظيفته هنا: كشف أول قطع وتوقيت تغير المشهد بالهوك
7. **[GSAP (animation library)](../../catalog/cards/gsap.md)** (`gsap`) [TESTED/80] ترخيص: Proprietary GSAP standard license, 100% free incl. all plugins and commercial use per official README — وظيفته هنا: أنيميشن دخول عنصر الهوك بحركة مقصودة
8. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** (`silero-vad`) [TESTED/80] ترخيص: MIT — وظيفته هنا: كشف بداية الكلام حتى لا يضيع الهوك بصمت
9. **[youtube-transcript-api (captions fetcher)](../../catalog/cards/youtube-transcript-api.md)** (`youtube-transcript-api`) [TESTED/80] ترخيص: MIT — وظيفته هنا: جلب ترجمات/كابشن بتوقيت لتحليل الهوك والبنية، مقتطفات فقط
10. **[ImageHash (perceptual image hashing)](../../catalog/cards/imagehash.md)** (`imagehash`) [TESTED/78] ترخيص: BSD-2-Clause — وظيفته هنا: قياس تغيّر المعنى البصري أول ثانيتين بمسافة pHash؛ قرب الصفر = هوك جامد خطر
11. **[yt-dlp (video/audio metadata + captions downloader)](../../catalog/cards/yt-dlp.md)** (`yt-dlp`) [TESTED/78] ترخيص: Unlicense / public domain — وظيفته هنا: بيانات/إطارات ريلز ناجح لتحليل هوكه بنيوياً فقط
12. **[YouTube Agent Skill (11 skills + 6 local Python tools)](../../catalog/cards/youtube-agent-skill.md)** (`youtube-agent-skill`) [TESTED/76] ترخيص: MIT — وظيفته هنا: ترتيب outlier مقابل وسيط القناة نفسها وقراءة تسرب الاحتفاظ؛ الهوك العربي لا يعمل فيها
