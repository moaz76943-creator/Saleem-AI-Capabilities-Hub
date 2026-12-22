---
name: language-data-audit
description: Read-only audit of language-learning datasets (JSON/JSONL/CSV) and their image/translation links - duplicate ids and words, missing fields, broken references, empty or copied translations, banned terms - without modifying source data. Use before importing, merging or publishing learning records. Do not use to edit or auto-fix data.
license: MIT (original content of this repository)
compatibility: Python 3.10+ standard library only; no network.
metadata:
  version: "1.0.0"
  category: language-learning
  status: APPROVED (tested scope only, see benchmarks)
---
# Language Data Audit — فحص بيانات اللغات دون تعديلها

## المشكلة
آلاف السجلات (كلمات/جمل/صور/ترجمات) تتسلل إليها تكرارات وروابط مكسورة وترجمات حرفية، واكتشافها بعد الدمج مكلف. الفحص يجب ألا يلمس الأصل.

## الخطوات
1. `python3 scripts/audit_language_data.py DATA.json [--images-dir DIR] [--banned term1,term2]`
2. السكربت يقرأ فقط ويتحقق أن بصمة الملف قبل/بعد متطابقة (`source_unchanged: true`) وإلا فشل صريح.
3. راجع النتائج بفئاتها: duplicate_id, duplicate_word, missing_field, empty_translation, translation_equals_source, broken_image_ref, broken_relation_ref, banned_term.
4. الإصلاح قرار منفصل بموافقة صاحب المشروع وبمصدر حقيقة المشروع نفسه؛ لا تنقل بيانات بين المشاريع تلقائياً، ولا تدّعِ صحة ترجمة لم يراجعها ناطق/مختص (native_reviewed يبقى كما هو).
5. أعد الفحص بعد الإصلاح وقارن الأعداد قبل/بعد.

## حدود
لا يكشف خطأ معنى دقيقاً ولا ترجمة حرفية سليمة الشكل؛ تلك مراجعة لغوية بشرية/نموذجية منفصلة. أسماء الحقول المتوقعة قابلة للضبط من سطر الأوامر.
