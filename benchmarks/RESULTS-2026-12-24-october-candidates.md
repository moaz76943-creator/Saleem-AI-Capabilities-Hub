# تقييم مقارن — مرشحو أكتوبر (Chris Porter / chriiske) 2026-12-24

القاعدة: المكرر يُقارن لا يُرفض؛ الأفضل/الأوسع يستبدل بدليل مقاس؛ سقف المعلّق 69/69 ممتلئ فلا UNDER_REVIEW جديد؛ درجة بعد اختبار فقط.

| المرشح | المصدر/الترخيص | مقارنتنا | الحكم |
|---|---|---|---|
| Spec Kit | github/spec-kit MIT | لا أداة spec-driven عندنا؛ agent-handoff أضيق | **TESTED 78** (اختبار أدناه) |
| promptfoo | promptfoo/promptfoo MIT (جزء من OpenAI الآن) | فجوة تقييم LLM حقيقية | انتظار أولوية: تثبيت npm فشل مهلة مرتين (>280ث) عندنا؛ لا درجة بلا اختبار |
| OpenScreen | getopenscreen/openscreen MIT تجاري مجاني | Cap مرفوض (تجاري مدفوع)؛ OBS/ffmpeg عندنا | انتظار: أفضل من Cap بالمقارنة، لكن GUI سطح مكتب غير مختبر headless ولا حاجة ريلز |
| Recordly | webadderallorg/Recordly AGPL-3.0 + Cloud مدفوع/تجاري غامض | OpenScreen MIT أوضح | رفض بالمقارنة |
| filmcraft | storytold/filmcraft MIT/Apache alpha (~56% جاهزية ذاتياً) | ffmpeg90/auto-editor84/kdenlive/shotcut معلّقان | رفض الآن: GUI يدوي لا خط وكيل، alpha |
| ARTEMIS | google/artemis Apache-2.0 | mobile-mcp TESTED72 + maestro | انتظار مشروط: أوسع NL أندرويد لكن مفتاح AI مدفوع/حصة + جهاز؛ محاكي فقط أبداً هاتف Saleem؛ 99% ادعاء ذاتي |
| laya | NandhaKishorM/laya Apache-2.0 (أوزان HF)؛ vegaml-learn غير تجاري مستبعد | e5-small TESTED74 تصنيف/تشابه | انتظار: قرار مكتوب 100+ لغة أوسع، يحتاج اختبار عربي CPU ووزن 421M قبل أي درجة |
| Agentic AI Starters | cporter202 MIT blueprints | workflows/skills عندنا | رفض: مخططات تسويقية لAPIs مدفوعة، لا كود قابل للقياس |
| career-ops | career-ops-hq MIT، لا تيليمتري، لا إرسال تلقائي | لا أداة بحث وظائف عندنا | انتظار: ذو صلة بالدخل لكن يحتاج AI CLI وسيرة تذهب لنموذج سحابي وPlaywright ثقيل؛ doctor فحص رشيق بلا deps |
| Skill Recorder | microsoft MIT + Copilot/BYOK سحابي | مسجل REJECTED أصلاً | يبقى مرفوضاً: تحليل سحابي وهدف Microsoft؛ حُدّثت ملاحظته |
| image-blaster | neilsonnn MIT لكن كل خطوة API مدفوعة (Marble/FAL/ElevenLabs)، خامل منذ 2026-05 | blender/mcp-for-blender | رفض: ليس مجانياً فعلياً |
| continue | continuedev Apache-2.0 لكن read-only بعد استحواذ Cursor | منظومة Muse الحالية | رفض: غير مصان، لا تصحيحات أمان |

## اختبار Spec Kit المعزول
- clone سطحي + venv: pip install من المصدر نجح؛ specify --help يعمل.
- `specify init demo --integration claude --ignore-agent-tools --non-interactive`: 11.5ث، 30 ملفاً، 9 مهارات speckit (constitution/specify/clarify/plan/tasks/analyze/checklist/implement/converge)، قوالب بلا شبكة، venv 89MB.
- حدود: مراسم ثقيلة وتكلفة توكن أعلى؛ كتالوج مجتمع extensions/presets غير مدقق من GitHub — لا تثبيت منه بلا تدقيق؛ الوكيل/النموذج نفسه مدفوع/حصة منفصلة.
- درجة 78 نطاق ضيق: scaffolding مواصفات قابل للقياس، لا إثبات جودة كود ناتج.

## اختبار promptfoo الفاشل (دليل)
- npm install --ignore-scripts promptfoo@0.128.0 فشل مهلة 240ث ثم 280ث على بيئتنا (حزمة 36MB غير مضغوطة، تبعيات كثيرة). لا ادعاء عيب بالأداة؛ كلفة تثبيت عندنا غير مقبولة الآن. يعاد عند تحسن الشبكة/وقت أطول، بProvider echo محلي بلا مفاتيح.
