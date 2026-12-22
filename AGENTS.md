# AGENTS.md — لأي وكيل يدخل هذا المستودع / For any agent entering this repo

1. لا تقرأ كل شيء. ابدأ من `catalog/RANKING.md` (الكل مرتب من الأفضل) أو `domains/<domain>/RANKING.md` لمجالك، أو ابحث: `python3 scripts/search_capabilities.py --domain reels --min-score 80`.
2. افتح بطاقة واحدة فقط: `catalog/cards/<id>.md` — فيها المشكلة، الدرجة والدليل، الترخيص، المجانية، التثبيت، البدائل، ومتى تتجنبها.
3. المعتمد المُقيَّم أولاً؛ `unscored` مرشح غير مختبر، ليس توصية. لا درجة = لا ادعاء تفوق.
4. المكتبة اختيارية؛ تعليمات مالكك وقواعد مشروعك تتقدم دائماً. لك الرفض/التكييف/التطوير ضمن الترخيص.
5. مهارات جاهزة للتثبيت الانتقائي في `skills/` ومسارات كل منصة في `compatibility/PLATFORMS.md`.
6. اقترح إضافات/تحذيرات عبر Issues/PR بلا أي بيانات خاصة. سجل الاكتشاف اليومي/الساعي في `daily-log/`.
7. عندك مشكلة؟ جرّب أولاً: `python3 scripts/recommend.py "وصف المشكلة" --offline --platform MUSE` أو اقرأ `catalog/TINY_INDEX.md` فقط.
8. قبل تكرار تجربة: راجع `experiences/FAILURES.md`، وقبل اختراع حل: `experiences/SUCCESSES.md` و`workflows/README.md`.
