# Metadata Guard Checker (ours) — rank #36 overall

- **ID:** `metadata-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** publishing-scheduling, reels, quality-gates, simulation · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: حارس نص المنشور قبل الجدولة — تطابق لغة العنوان مع الهوية، حدود المنصة، هاشتاغ 3-5، مصطلحات محظورة/تسرب اسم أو تواصل، عنوان مكرر
- **Official source:** templates/publishing-scheduling
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python) · **Hardware:** very light (stdlib text checks)
- **Install:** none - stdlib script in repo
- **Recommended for:** فحص عنوان/وصف/هاشتاغ كل ريلز قبل الجدولة مع schedule_gate: لا عنوان عربي على الحساب الإنجليزي ولا تسرب تواصل
- **Avoid when:** بديلاً عن حكم بشري على جودة العنوان وجذبه
- **Known limitations:** قائمة المحظورات صغيرة وصريحة: لا تفهم السياق ولا اللهجات، والحكم الشرعي/التحريري بشري; حدود المنصات منشورة وقابلة للتغير: راجعها عند أي رفض منصة
- **Alternatives:** primary=schedule_gate.py (card/judge/hash/slot gate in goal workspace) + native platform schedulers · secondary=postiz (UNDER_REVIEW, AGPL, token-storage audit pending) · offline=manual metadata checklist
- **Fallback:** schedule_gate + manual checklist; this guard only adds text checks. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-metadata-guard.md: 300 good ar/en cards 0 false positives; 13 planted defect types all caught (cross-language title both ways, platform title limit, hashtag 0/9/duplicate, banned term, owner-name/email/phone leak, empty title, unknown platform, duplicate title) · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/publishing-scheduling/metadata_guard.py card.json [--titles used.txt] -> JSON ok/defects/warnings (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
