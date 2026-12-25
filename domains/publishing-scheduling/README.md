# قسم نشر وجدولة آمنة (`publishing-scheduling`)

نشر API رسمي ومنع تكرار.

مولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.

## أفضل 3

1. **[Metadata Guard Checker (ours)](../../catalog/cards/metadata-guard-check.md)** [TESTED/80] — حارس نص المنشور قبل الجدولة: لغة الهوية وحدود المنصة والهاشتاغ والتسرب
2. **[Slot planner (highest-first 12:00/20:00 queue assignment)](../../catalog/cards/slot-planner-check.md)** [TESTED/80] — Queue assignment: highest-first 12:00/20:00 Amman, English-only, «الصور» >80 zero-defect vs ledger; paused Arabic identity rejected; plan only, native scheduling + proof still required.
3. **[Postiz (social media scheduling)](../../catalog/cards/postiz.md)** [EXPERIMENTAL/unscored] — جدولة نشر اجتماعي ذاتية الاستضافة لمنصات كثيرة مع CLI/MCP؛ النسخة المدفوعة مستبعدة.

## كيف تختار

قراءة بعد كتابة، ولا إعادة عند الغموض. المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.

الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)
