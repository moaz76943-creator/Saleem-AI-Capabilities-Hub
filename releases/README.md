# الإصدارات: مستقرة / تطوير
- **مستقرة (stable)**: `stable-manifest.json` + نسخة سجل `stable-capabilities.json`، تُحدّث فقط بعد generate+validate+tests خضراء وبأمر `python3 scripts/release.py snapshot`.
- **تطوير (development)**: السجل الحالي في registry/؛ قد يتقدم على المستقرة، والفحص `python3 scripts/release.py check` يبين الفرق.
- **رجوع فوري**: `python3 scripts/release.py rollback` (تجريبي افتراضياً) ثم `--apply` للتنفيذ؛ يحفظ الحالي في pre-rollback قبل الاستعادة، وبعدها generate+validate+tests إلزامية.
- اختُبر الرجوع فعلياً 2026-12-23 في نسخة معزولة: سجل مُفسد عمداً استُعيد وبصمته طابقت المستقرة.
- لا تحديث تلقائي لأي مستخدم؛ الترقية اختيار بعد قراءة CHANGELOG.
