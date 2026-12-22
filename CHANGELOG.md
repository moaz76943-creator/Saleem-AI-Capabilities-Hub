# CHANGELOG
## 0.2.0 — 2026-12-22
تحول إلى مكتبة قدرات عامة Saleem-AI-Capabilities-Hub: سجل قدرات مركزي بكل الحقول، فئات ومجالات كفهارس، بحث خفيف، نظام تقييم موحد، تصنيف مجانية، ترخيص MIT للمحتوى الأصلي، README عربي/إنجليزي. لا محتوى خاص.
## 0.1.0 — 2026-12-22
تأسيس المكتبة: بنية، سجل مهارات/مصادر، توافق منصات، أدلّة بدء لكل نموذج، 3 مهارات أصلية مختبرة (reels-visual-critic, language-data-audit, agent-handoff-resume)، أدوات تحقق/تثبيت انتقائي، 6 اختبارات ونتائج A/B.

## 0.4.0 — 2026-12-22 (دفعة مراجعة أسترا)
- مصدر حقيقة واحد registry/capabilities.json؛ skills.json والفهارس والبطاقات والترتيب مولدة آلياً.
- validate_library.py يفحص كل القدرات: حقول/حالات/درجات/بوابة مجانية المعتمد/مسارات/مزامنة/أسرار.
- install_skill.py يرفض REJECTED/QUARANTINED ويحذر من غير المعتمد.
- scripts/recommend.py: ترشيح حسب المشكلة عربي/إنجليزي والقيود مع أسباب وضعف وبدائل وتراجع.
- experiences/ (نجاحات وفشل)، workflows/، compatibility/MATRIX.md، catalog/TINY_INDEX.md، documentation/GAPS.md.
- اختبارات واقعية متنوعة وإصلاح كشف related_id/image_id في مدقق اللغات (benchmarks/RESULTS-2026-12-22-realistic.md).
