---
name: agent-handoff-resume
description: Save project state in a compact resume file and validate it before handing work between models, accounts or fresh chats, so progress, decisions, blockers and next steps survive without re-reading long conversations. Use at session end, before quota runs out, or when resuming. Do not use as a substitute for the project files themselves.
license: MIT (original content of this repository)
compatibility: Python 3.10+ standard library only for the validator; the template is plain Markdown.
metadata:
  version: "1.0.0"
  category: shared
  status: APPROVED (tested scope only, see benchmarks)
---
# Agent Handoff & Resume — حفظ التقدم والاستئناف

## المشكلة
انتقال بين نماذج/حسابات/محادثات يضيّع القرارات ويعيد عملاً مكتملاً ويحرق توكنز في إعادة القراءة.

## الخطوات
1. انسخ `assets/RESUME_TEMPLATE.md` إلى مشروعك واملأه: الهدف، الحالة الآن، ما اكتمل بدليله، القرارات والقيود، العوائق ومن يملكها، الخطوة التالية الواحدة، كيف تتحقق، أين الملفات.
2. اجعله 1000–2500 توكن تقريباً؛ التفاصيل تبقى في ملفات المشروع ويُشار إليها لا تُنسخ.
3. قبل التسليم: `python3 scripts/handoff_check.py RESUME.md` — يفحص الأقسام الإلزامية، الحجم، غياب خطوة تالية، وأنماط أسرار محتملة (يرفضها).
4. المستلم: اقرأ ملف الاستئناف أولاً، تحقق من ادعاءاته الحرجة من المصدر، أكمل من آخر نقطة ناجحة، ولا تعيد المكتمل. لا تفترض وصولاً لمحادثات/ملفات/حصص حساب آخر.
5. حدّث الملف عند كل نقطة ناجحة، لا في النهاية فقط. مهمة واحدة = منفذ نشط واحد؛ النسخة القديمة مرجع.

## فشل شائع
ملخص طويل بلا خطوة تالية؛ «اكتمل» دون دليل/تحقق؛ نسخ أسرار أو محادثة كاملة؛ حالة قديمة تُقدَّم كحالية (اذكر التاريخ دائماً).
