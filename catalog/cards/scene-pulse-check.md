# Scene Pulse Checker (ours) — rank #34 overall

- **ID:** `scene-pulse-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** motion-graphics, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: فحص نبض المشهد في الفيديو المُرندر — أطول فجوة بلا تغيّر مشهد، رفض منطقة ميتة >4ث وسلايدشو وزوم بطيء
- **Official source:** templates/motion-graphics
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** very light (CPU, 54x96 gray samples)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل ريلز مُرندر قبل الجدولة: منطقة ميتة/سلايدشو/زوم
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** تغيّر البكسل ليس معنى: خلفية مشغولة/ضجيج تنبض بلا فهم — حكم بشري + محلل احتفاظ; عتبة 6 افتراضية قد تحتاج ضبطاً على ريلز حقيقي
- **Alternatives:** primary=beat_plan.py (plan gate before production) + retention_exit.py (after publish) · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-scene-pulse.md: good PASS gap 2.5s; planted 8s dead zone exact window; slideshow + slow zoom rejected; 300 good series 0 FP, 300 planted detected; noise passes (documented limit) · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** python3 templates/motion-graphics/scene_pulse.py reel.mp4 -> JSON pass/defects/longest_gap_s (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
