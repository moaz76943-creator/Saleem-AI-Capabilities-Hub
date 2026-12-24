# Motion Guard Checker (ours) — rank #38 overall

- **ID:** `motion-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** motion-graphics, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: فحص جودة الحركة في الريلز المُرندر — وميض ستروب >3/ث وتقطيع رندر freeze-burst
- **Official source:** templates/motion-graphics
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** very light (CPU, 54x96 gray samples)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل ريلز مُرندر قبل الجدولة: وميض/تقطيع حركة
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** سطوع عام فقط: عنصر وامض صغير قد يختبئ; العتبات قواعد إنتاج لا حكم سلامة طبية؛ المشاهدة البشرية أخيرة
- **Alternatives:** primary=scene_pulse.py + beat_cadence (وجود التغيّر) — هذا يفحص نظافة الحركة · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-motion-guard.md: 300 clean series 1 FP (flash-like clustered cuts); planted strobe/stutter caught; ffmpeg gradients PASS, 10Hz strobe FAIL · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** python3 templates/motion-graphics/motion_guard.py reel.mp4 -> JSON pass/defects (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
