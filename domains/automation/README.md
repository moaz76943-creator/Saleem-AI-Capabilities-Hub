# قسم أتمتة (`automation`)

جدولة ومسارات ومراقبة.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[Polars](../../catalog/cards/polars.md)** [TESTED/86] — محرك تنظيف كتالوجات: CSV/Excel وتوحيد أسعار وdedupe بسرعة Rust
2. **[DuckDB](../../catalog/cards/duckdb.md)** [TESTED/85] — SQL على CSV/Excel: كشف تكرار SKU ومقارنة كتالوجين وتقارير فروقات
3. **[RapidFuzz](../../catalog/cards/rapidfuzz.md)** [TESTED/82] — مطابقة fuzzy لعناوين/SKU عربي-إنجليزي قبل دمج التكرار القريب

## كيف تختار

عدم تكرار وقاطع عند الحظر. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
