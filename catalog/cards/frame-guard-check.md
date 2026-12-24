# Frame Guard Checker (ours) — rank #29 overall

- **ID:** `frame-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** quality-gates, reels, reels-critique-repair, simulation, captions-rtl · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: حارس جودة الإطار المُرندر — ضبابية blurdetect وتكتّل ضغط blockdetect وتباين كابشن WCAG ضد أسوأ خلية في منطقة الكابشن
- **Official source:** templates/quality-gates
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** very light (CPU, 54x96 gray samples)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل ريلز مُرندر قبل حكم «الصور»/الجدولة: نعومة، تكتّل ضغط، كابشن يختفي على مشهد ساطع
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** الحبيبات/الضجيج تخفي الضبابية: عينة grain قرأت blur 3.07 أحادّ من الحادّ — العين البشرية حكم أخير; درجة blurdetect تعتمد المحتوى والمقياس: قِس بالدقة الأصلية فقط، والعتبة مضبوطة على عينات اصطناعية+ملفين حقيقيين
- **Alternatives:** primary=reels-visual-critic (نقد بصري) + caption_guard (ملف ASS قبل الحرق) · secondary=video_guard (أبعاد/حركة/سواد قبل التجميع) · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-frame-guard.md: sharp/diagram PASS (blur 4.4-5.0); blur sigma2/5 + upscale DEFECT (>=8.5); crf45 DEFECT block 51.7; white caption on bright band DEFECT 1.10-1.88, PASS with outline (surround 4.97); flat NaN DEFECT; real samples PASS blur 3.93-4.41; grain passes (documented limit); Laplacian variance rejected by measurement (sharp spheres 19.1 < blurred 33.4); pyiqa rejected NC license · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/quality-gates/frame_guard.py reel.mp4 --outline 000000 -> JSON ok/defects/warnings/metrics (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
