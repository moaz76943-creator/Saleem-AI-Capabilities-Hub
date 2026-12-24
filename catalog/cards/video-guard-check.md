# Video Guard Checker (ours) — rank #49 overall

- **ID:** `video-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** video-generation, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: حارس كليب مولّد قبل الريلز — 9:16، دقة/fps، مدة مشهد، حركة حقيقية لا سلايدشو، بلا تجميد/سواد، وتعليم أي مسار صوتي للحذف
- **Official source:** templates/video-generation
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python stdlib) · **Hardware:** very light CPU
- **Install:** none - stdlib script in repo
- **Recommended for:** فحص كل كليب مولّد/جاهز قبل تركيب الريلز
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** اصطناعي فقط؛ الجمال والمعنى والتشريح والسلامة حكم بشري/زميل; المسار الصوتي يُعلَّم ولا يُحكم عليه (موسيقى؟ بشري); ~2.8ث/كليب فك ترميز كامل
- **Alternatives:** primary=scene_pulse.py after render · secondary=hook_check.py first frame · offline=manual frame scrub
- **Fallback:** human frame scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-video-guard.md: 40 good clips 0 FP; 10 planted defect types caught each · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/video-generation/video_guard.py clip.mp4 -> JSON pass/defects/warnings (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
