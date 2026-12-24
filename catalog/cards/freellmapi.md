# FreeLLM API — rank #280 overall

- **ID:** `freellmapi` · **Type:** Tool · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** quota-tokens, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** مجمّع 87 مزود LLM مجاني بمفاتيح: خطر تجاوز حصص وشروط مزودين وتسريب مفاتيح؛ مرفوض رغم MIT و68,296 نجمة
- **Official source:** https://github.com/tashfeenahmed/freellmapi
- **License:** MIT (68,296 stars verified 2026-12-23) · **Commercial rights:** allowed (MIT code); model/provider terms separate · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=provider terms apply
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** DO NOT INSTALL
- **Recommended for:** UNKNOWN
- **Avoid when:** خطر شروط مزودين
- **Known limitations:** خطر شروط مزودين وإغلاق حساب; مفاتيح كثيرة سطح هجوم
- **Alternatives:** primary=official free quotas only · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Documented reject 2026-12-23: aggregating free tiers/keys risks provider terms and account closure; owner rule no quota bypass. · **Security:** Source documented 2026-12-23; audit skill scripts/deps before any install; least privilege. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN - not tested as-is

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
