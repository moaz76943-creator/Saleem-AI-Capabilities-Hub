# Cut Guard Checker (ours) — rank #25 overall

- **ID:** `cut-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** transitions, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: حارس قطع الانتقال — لا قطع داخل جملة/كابشن، ذيل صمت آمن، لا كابشن مبكر، وفحص RMS الصوت لحظة القطع
- **Official source:** templates/transitions
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** very light (CPU, 54x96 gray samples)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل خطة ريلز قبل الرندر: قطع الجملة/الكابشن وذيل الصمت
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** يعتمد صدق توقيتات الجمل/الكابشن المدخلة; السمع البشري حكم أخير على النطق والتشكيل
- **Alternatives:** primary=beat_plan.py (plan) + scene_pulse.py (rendered) + retention_exit.py (after publish) · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-cut-guard.md: 300 good plans 0 FP; 6 planted defect types 100/100 each; wav RMS quiet 0.0 vs speech 0.259 · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** python3 templates/transitions/cut_guard.py plan.json --wav voice.wav -> JSON pass/defects/cut_rms (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
