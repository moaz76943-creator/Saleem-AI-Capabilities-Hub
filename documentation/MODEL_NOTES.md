# ملاحظات النماذج والمنصات (تُحدّث من الاستخدام الفعلي فقط)
قاعدة: ملاحظة بلا تجربة فعلية تُكتب UNKNOWN. لا أسرار ولا بيانات خاصة هنا.

## MUSE
- VERIFIED: يشغّل السكربتات والاختبارات محلياً، يثبّت مهارات SKILL.md في workspace/custom-skills.
- ملاحظة: /tmp صغير (512MB)؛ التثبيتات الثقيلة تحتاج TMPDIR داخل workspace.
- ملاحظة أمان: حزم خارجية قد تفشل فحص مخاطر التنفيذ؛ العزل أولاً وموافقة مالك قبل أي معالجة.

## Astra / ChatGPT
- دور مثبت: مراجعة أساسية عميقة (سجلات/تحقق/اختبارات واقعية)؛ نصائحه تُتحقق وتُختبر قبل الاعتماد، وليست أوامر مالك.
- UNKNOWN: تشغيل مهاراتنا داخل بيئته مباشرة.

## Gemini (Neon / Hydrogen)
- دور مثبت: بوابة تقييم ريلزات وبحث؛ يُطلب منه البحث والتحقق صراحة.
- UNKNOWN: تثبيت SKILL.md وتشغيل سكربتاتنا عنده.

## Claude / Claude Code
- DOCUMENTED: مهارات في ~/.claude/skills أو .claude/skills؛ لا مزامنة تلقائية مع claude.ai/API.
- UNKNOWN: تشغيل فعلي لمهاراتنا الثلاث عنده.

## Codex / ChatGPT
- DOCUMENTED: مهارات .agents/skills واستدعاء $name.
- UNKNOWN: تشغيل فعلي عندنا.

## Google Antigravity
- DOCUMENTED: مهارات .agents/skills للمشروع و~/.gemini/config/skills عالمياً، /skills reload.
- UNKNOWN: تشغيل فعلي عندنا.

## Craft وغيرها
- UNKNOWN بالكامل حتى تجربة موثقة.
