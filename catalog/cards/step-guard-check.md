# Step Guard (effective animation frame rate) — rank #49 overall

- **ID:** `step-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** animation, quality-gates, reels · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Stepped-animation guard: repeated hold-jump cycles in a 30fps container (effective <=7.5fps) fail closed before scheduling; relative thresholds, on-twos and static pass.
- **Official source:** templates/animation
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** very light (CPU, 54x96 gray samples)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل ريلز أنيميشن قبل الجدولة: معدل فعلي لا احتجاز إطارات
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** فروق إطار عامة: عنصر صغير سلس فوق خلفية ساكنة قد يخفي التقطع; stop-motion المقصود يُدان بالتصميم; دليل اصطناعي+lavfi، يُعاير على ريلز حقيقي
- **Alternatives:** primary=motion_guard.py (strobe/stutter >=0.3s holds) — هذا يقيس معدل الأنيميشن الفعلي داخل الحاوية · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-step-guard.md: synthetic 60 clean 0 FP, 60 planted all detected; real ffmpeg smooth/on-twos/static pass, stepped 6fps and 5fps defect at correct effective rate · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** python3 templates/animation/step_guard.py reel.mp4 -> JSON pass/defects (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
