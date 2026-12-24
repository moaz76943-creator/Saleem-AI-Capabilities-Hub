# Image Guard Checker (ours) — rank #31 overall

- **ID:** `image-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** image-generation, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: حارس مجموعة صور مولّدة قبل الريلز — 9:16، دقة، فراغ/سواد/احتراق/ضبابية، منطقة واجهة سفلية، ≥6 صور مختلفة بلا تكرار
- **Official source:** templates/image-generation
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python stdlib) · **Hardware:** very light CPU
- **Install:** none - stdlib script in repo
- **Recommended for:** فحص كل مجموعة صور مولّدة قبل تركيب الريلز
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** اصطناعي فقط؛ الجمال والمعنى والتشريح والسلامة حكم بشري/زميل; aHash خشن: مشهدان مختلفان بتوزيع إضاءة واحد قد يُتهمان تكراراً
- **Alternatives:** primary=hook_check.py first frame + human viewing · secondary=scene_pulse.py after render · offline=manual frame scrub
- **Fallback:** human frame scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-image-guard.md: 60 good sets 0 FP; 10 planted defect types caught each · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/image-generation/image_guard.py img1.png ... img6.png -> JSON pass/defects/warnings (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
