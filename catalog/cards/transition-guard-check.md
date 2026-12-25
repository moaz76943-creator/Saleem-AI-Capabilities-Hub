# Transition Guard (black/dip frames) — rank #49 overall

- **ID:** `transition-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** transitions, quality-gates, reels · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Final-file guard: near-black runs and dip-to-black transitions mid-Reel fail closed (mean luma 10fps). Complements cut_guard (plan) and av_drift_guard (sync).
- **Official source:** templates/motion-graphics
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** very light (CPU, 54x96 gray samples)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل ريلز مُرندر قبل الجدولة: انتقال أسود/فجوة سوداء
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** سطوع عام فقط: عنصر أسود صغير لا يُرى; العتبات قواعد إنتاج لا قياس احتفاظ مشاهد
- **Alternatives:** primary=cut_guard.py (plan) + av_drift_guard.py (sync) — هذا يفحص البكسلات النهائية · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-transition-guard.md: 300 clean 0 FP; planted dip/black-gap 100/100; dark-readable scene passes; ffmpeg gradients PASS, dip clip FAIL · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** python3 templates/transitions/transition_guard.py reel.mp4 -> JSON pass/defects (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
