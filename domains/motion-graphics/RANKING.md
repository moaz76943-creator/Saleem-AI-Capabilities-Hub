# Best in motion-graphics — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[Manim Community](../../catalog/cards/manim.md)** (`manim`) [TESTED/85] ترخيص: MIT — وظيفته هنا: شرح علمي متحرك
2. **[Motion](../../catalog/cards/motion.md)** (`motion`) [TESTED/83] ترخيص: MIT — وظيفته هنا: حركة React
3. **[Anime.js](../../catalog/cards/anime-js.md)** (`anime-js`) [TESTED/82] ترخيص: MIT — وظيفته هنا: حركة DOM/SVG MIT
4. **[GSAP (animation library)](../../catalog/cards/gsap.md)** (`gsap`) [TESTED/80] ترخيص: Proprietary GSAP standard license, 100% free incl. all plugins and commercial use per official README — وظيفته هنا: حركة ويب، ترخيص مشروط غير OSI
5. **[Lottie Web](../../catalog/cards/lottie-web.md)** (`lottie-web`) [TESTED/80] ترخيص: MIT — وظيفته هنا: تشغيل Lottie، خليفته dotLottie
6. **[Motion Guard Checker (ours)](../../catalog/cards/motion-guard-check.md)** (`motion-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: حارس وميض/تقطيع حركة مُرندرة
7. **[Scene Pulse Checker (ours)](../../catalog/cards/scene-pulse-check.md)** (`scene-pulse-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة ملف مُرندر: أطول فجوة سكون ونافذتها للإصلاح
8. **[givemotion](../../catalog/cards/givemotion.md)** (`givemotion`) [TESTED/76] ترخيص: MIT — وظيفته هنا: HTML templates full-size ungated, ~6x vawe pixel throughput
9. **[Mosio](../../catalog/cards/mosio.md)** (`mosio`) [TESTED/75] ترخيص: MIT OR Apache-2.0 — وظيفته هنا: per-scene cache: edit 1/2 scenes 7.2s vs 20.8s full, measured 2026-12-25
10. **[Motion Director (agent skill)](../../catalog/cards/motion-director.md)** (`motion-director`) [TESTED/75] ترخيص: MIT — وظيفته هنا: deterministic zero-dep render + preflight/energy audit, 16s/2s full-size
11. **[seek2mp4](../../catalog/cards/seek2mp4.md)** (`seek2mp4`) [TESTED/74] ترخيص: Apache-2.0 — وظيفته هنا: 2.2-2.9x givemotion render speed + motion blur, seek-driven pages
12. **[vawe (@vawe/cli)](../../catalog/cards/vawe.md)** (`vawe`) [TESTED/74] ترخيص: Apache-2.0 — وظيفته هنا: HTML/CSS/three.js templates, Arabic RTL verified in draft
13. **[HyperFrames](../../catalog/cards/hyperframes.md)** (`hyperframes`) [TESTED/70] ترخيص: Apache-2.0 — وظيفته هنا: رندر موشن HTML/CSS إلى MP4
14. **[mo.js](../../catalog/cards/mojs.md)** (`mojs`) [TESTED/68] ترخيص: MIT — وظيفته هنا: حركة أشكال ويب خفيفة
15. **[dotLottie-web](../../catalog/cards/dotlottie-web.md)** (`dotlottie-web`) [TESTED/66] ترخيص: MIT — وظيفته هنا: مشغل dotLottie WASM؛ استيراد مختبر فقط، lottie-web يبقى الأساسي حتى رندر مقاس
16. **[Video Shotcraft](../../catalog/cards/video-shotcraft.md)** (`video-shotcraft`) [EXPERIMENTAL/unscored] ترخيص: Apache-2.0 — وظيفته هنا: حركة إعلان منتج بوصفات جاهزة
17. **[Remotion (Skills)](../../catalog/cards/remotion.md)** (`remotion`) [DEPRECATED/unscored] ترخيص: Remotion License — وظيفته هنا: React MP4 مشروط ترخيص الشركة — السبب: not open source; free only for individuals/teams <=3, larger companies pay; not yet tested in our pipeline
18. **[Motion Canvas](../../catalog/cards/motion-canvas.md)** (`motion-canvas`) [DEPRECATED/unscored] ترخيص: MIT — وظيفته هنا: خامل الصيانة — السبب: development pace slow (recorded 2026-12-22); not yet tested in our pipeline
19. **[Revideo](../../catalog/cards/revideo.md)** (`revideo`) [REJECTED/unscored] ترخيص: MIT — وظيفته هنا: محرك موشن TS بديل Motion Canvas — السبب: render crash measured 2026-12-24, no output; 3 undeclared package deps; repo stale since 2026-07-15, team moved to Midrender; 387MB + 413MB Chrome; telemetry opt-out required
20. **[Hairline (isometric line figures)](../../catalog/cards/hairline.md)** (`hairline`) [REJECTED/unscored] ترخيص: MIT claimed, unverified by us — وظيفته هنا: رسوم خطية أيزومترية 1px تتفاعل مع المؤشر في ملف HTML واحد، MIT مدّعى — السبب: flat line style banned for full Reels; pointer interaction useless in video; source/license unverified by us
21. **[img2threejs](../../catalog/cards/img2threejs.md)** (`img2threejs`) [REJECTED/unscored] ترخيص: Apache-2.0 — وظيفته هنا: ممتاز Apache لكن كلفته 80-180k توكن للكائن الواحد تقدير مشروعه؛ أغلى من بدائلنا الحالية، مؤجل حتى حاجة 3D حقيقية — السبب: ممتاز Apache لكن كلفته 80-180k توكن للكائن الواحد تقدير مشروعه؛ أغلى من بدائلنا الحالية، مؤجل حتى حاجة 3D حقيقية
