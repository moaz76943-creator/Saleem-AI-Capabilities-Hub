# تجربة مستقلة: أدوات الريلز والنقد والصوت — 2026-12-22
Status: EXPERIMENTAL, local CPU, no paid services, no production approval.

## منهج التقييم
درجات اختبار محلية أولية، وليست قياس ذكاء أو تقييم جمهور أو ترقية سجل الاعتماد.
مجموع 100 = ملاءمة وصحة ضمن المهمة 40 + قابلية التكرار 25 + فائدة/كلفة التشغيل 20 + وضوح القيود 15.
النتيجة لا تخوّل النشر. المجهول UNKNOWN. لا أصول خاصة أو مقاطع أو أصوات أو محادثات مرفقة.
البيئة Linux CPU، Blender 4.3.2، FFmpeg 7.1.6، Python 3.12، Pillow 13.0.0، NumPy 2.3.5.

| مورد | الترخيص/الرابط | دليل التجربة الفعلية | التقييم (40+25+20+15) | القرار والعيب |
|---|---|---|---:|---|
| Reels Visual Critic 1.0.0 | MIT، skills/reels/reels-visual-critic | فحص ثلاث نسخ فعلية: كشف مقطعين منخفضي الحركة 6.5 و5.5 ثانية في A. B اجتاز البوابات البرمجية رغم إخراج ضعيف. C رصد 24 تقريباً تغيّراً كبيراً مقابل عدم تجمد الفريمات؛ التغيّر ليس إثبات قطع. | 27+23+18+10 = 78 | يستعمل مرشحاً لا ناقداً مستقلاً؛ لا يكشف صوتاً صامتاً داخل stream ولا جودة الهوك أو جمال المشهد. خوارزمية التغير العام تتأثر بحركة الخلفية. |
| FFmpeg 7.1.6 | https://ffmpeg.org/legal.html (LGPL/GPL بحسب البناء) | تصدير/فك ترميز H.264 1080×1920، 30fps؛ فحص تجمد وقياس مستوى الصوت، 3 حالات صوتية اصطناعية أدناه. | 39+23+17+13 = 92 | مفيد كأداة فحص/ترميز؛ لا يثبت جودة النطق أو الحقوق، ولا يفيد تأهيل مرور تقني كاعتماد. |
| Blender Workbench 4.3.2 | https://www.blender.org/about/license/ GPL-3.0-or-later | آلية مجسمة متحركة حقيقية؛ 469 إطاراً فعلياً 486×864، 16fps ثم 1080×1920/30fps للعرض. نحو 0.4–0.6 ثانية/إطار بعد التهيئة على هذه البيئة. | 30+20+12+14 = 76 | يتيح قياساً/تشريحاً مجسماً؛ تكلفة الوقت، تكرار زوايا ومشاهد، والتصدير ليس 30 إطاراً أصلياً. لا اعتماد إبداعي أو توصية لكل فكرة. |
| Arabic Reel Studio + Pillow/RAQM | https://github.com/moaz76943-creator/Reels-Master-Factory/tree/main/studio ؛ https://python-pillow.org/ ؛ https://github.com/HOST-Oman/libraqm | اختبارات الاستوديو 5/5. تطوير تجربة مستقلة 30 ثانية عبر 4 نسخ: ثلاث مناطق حركة ضعيفة في النسخة الثانية (1.5،1،0.5 ثانية)؛ في الرابعة صفر مناطق تحت عتبة القياس، وصفر تجمد ≥0.5 ثانية عند -55dB. صُحح glyph ناقص وتداخل عنوان الانتقال. لا راوٍ؛ النموذج غير مؤهل للنشر. | 27+24+17+8 = 76 | مفيد لتجارب مكونات المشهد السريعة؛ إخراج ثنائي الأبعاد ما زال تبسيطياً، العناوين تحتاج اختبار glyph بالعين، لا برهان جاذبية أو صوت. |
| check_audio_signal.py (مساهمة تجريبية) | MIT، نفس المستودع | 3/3 اختبارات اصطناعية: فيديو بلا صوت ← MISSING_AUDIO؛ صمت رقمي ← SILENT_AUDIO؛ موجة اختبار ← SIGNAL_PRESENT_REVIEW مع speech_verified=false. تم تشغيله على فيديو حقيقي يحمل إشارة (mean -17.4 dBFS, peak -1.1 dBFS) وعلى نسخة بلا راوٍ. | 32+23+17+10 = 82 | قراءة فقط. لا يمنح الاعتماد النطقي/التجاري، لا يتعرف على نوع الصوت، يبلّغ فجوات الصمت بدءاً من 0.22s. لا يغير أداة النقد القائمة. |
| Audar-TTS / VoiceTut-TTS | https://huggingface.co/audarai/Audar-TTS-V1-Flash ؛ https://huggingface.co/oaattia/VoiceTut-TTS | قراءة تعريف المورد فقط، لم يجر توليد صوت أو التحقق من حقوق المرجع/الأوزان/بيانات التدريب، ولا سماع. | UNKNOWN | UNDER_REVIEW؛ لا تثبيت أو اعتماد أو استخدام إنتاجي حتى حسم الحقوق والجودة. |

## تشغيل اختبار الإضافة
`python3 -m unittest discover -s experiments/dot-reels-audio-signal -v`
`python3 experiments/dot-reels-audio-signal/check_audio_signal.py VIDEO.mp4`

Speech verification remains false even with a non-silent signal; an actual male Arabic narration, pronunciation, music absence, and rights are separate gates. This is a read-only diagnostic, not a publisher, renderer, or narrator. Do not transfer media to the repo. No changes to existing approval scores, main project code or schedules.