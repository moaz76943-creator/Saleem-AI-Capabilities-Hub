# Best in arabic-assets — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[libass](../../catalog/cards/libass.md)** (`libass`) [TESTED/80] ترخيص: ISC — وظيفته هنا: عرض كابشن عربي مشكّل وموقّت على الفيديو؛ أصل نصي عربي عملي.
2. **[Lucide Icons (SVG icon set)](../../catalog/cards/lucide-icons.md)** (`lucide-icons`) [TESTED/78] ترخيص: ISC — وظيفته هنا: أيقونات SVG متسقة مرخصة ISC للتطبيقات والمصغرات والتسويق.
3. **[Kenney UI Audio](../../catalog/cards/kenney-ui-audio.md)** (`kenney-ui-audio`) [TESTED/76] ترخيص: CC0-1.0 — وظيفته هنا: مؤثرات CC0 تجارية صريحة
4. **[Kenney Impact Sounds](../../catalog/cards/kenney-impact-sounds.md)** (`kenney-impact-sounds`) [TESTED/73] ترخيص: CC0-1.0 — وظيفته هنا: مؤثرات CC0 تجارية صريحة
5. **[python-arabic-reshaper + python-bidi](../../catalog/cards/arabic-reshaper-bidi.md)** (`arabic-reshaper-bidi`) [REJECTED/unscored] ترخيص: MIT — وظيفته هنا: تحذير: تشكيل عربي لعارضات بلا raqm فقط؛ مع raqm يكسر الحروف ويحذف التشكيل افتراضياً — لا يستخدم بمسارنا. — السبب: presentation-form hack: breaks search/copy, diacritics (tashkeel) placement imperfect - prefer libraqm/HarfBuzz shaping where available; mixed numbers/Latin need care; Resolved 2026-12-23: breaks Arabic with raqm and deletes tashkeel (consultation 11); do not use where raqm/Chromium exists.
