# قسم تحليلات جمهور (`audience-analytics`)

احتفاظ ومشاهدات وتجارب.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[sqlite-utils (SQLite CLI/Python)](../../catalog/cards/sqlite-utils.md)** [TESTED/84] — تحليل احتفاظ: استيراد تصدير المنصة وحساب نقطة الخروج بـSQL
2. **[A/B Decision Guard (ours)](../../catalog/cards/ab-decision-guard.md)** [TESTED/78] — قدرة 5: كرر الفائز فقط بدليل؛ INCONCLUSIVE يعني أكمل الاختبار لا تتوج ضجيجاً
3. **[Retention Exit Analyzer (ours)](../../catalog/cards/retention-exit-analyzer.md)** [TESTED/78] — قدرة 5: أصلح مشهد نافذة الخروج وأعد A/B؛ يكمل SQL في sqlite-utils

## كيف تختار

قياس فعلي لا درجات نموذج. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
