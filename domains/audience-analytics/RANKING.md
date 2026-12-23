# Best in audience-analytics — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[sqlite-utils (SQLite CLI/Python)](../../catalog/cards/sqlite-utils.md)** (`sqlite-utils`) [TESTED/82] ترخيص: Apache-2.0 — وظيفته هنا: تحليل احتفاظ: استيراد تصدير المنصة وحساب نقطة الخروج بـSQL
2. **[Umami (privacy-first web analytics)](../../catalog/cards/umami.md)** (`umami`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: تحليلات ويب/منتج ذاتية الاستضافة بلا كوكيز؛ قياس حملات وتحويل.
3. **[Shlink (self-hosted URL shortener + visit stats)](../../catalog/cards/shlink.md)** (`shlink`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: روابط قصيرة بنطاقنا مع إحصاء زيارات؛ تتبع نقر الحملات والعروض.
4. **[Mautic (marketing automation)](../../catalog/cards/mautic.md)** (`mautic`) [DEPRECATED/unscored] ترخيص: GPL-3.0-or-later — وظيفته هنا: أتمتة تسويق ثقيلة (جهات/حملات)؛ أكبر من حاجتنا الحالية بدخل صفر. — السبب: heavyweight vs listmonk for simple newsletters; contact data = privacy/security liability; automation does not fix deliverability or consent
5. **[OpenSEO (every-app/open-seo)](../../catalog/cards/openseo.md)** (`openseo`) [REJECTED/unscored] ترخيص: MIT code; DataForSEO data paid per query — وظيفته هنا: بيانات SEO مدفوعة؛ لا مجانية فعلية. — السبب: search data paid (DataForSEO key required); hosted $10/mo; not truly free in our use
