# OmniRoute — rank #288 overall

- **ID:** `omniroute` · **Type:** Tool · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** quota-tokens · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** بوابة LLM محلية MIT تجمع طبقات مجانية لمئات المزودين خلف endpoint واحد؛ مرفوضة: تجميع حصص كFreeLLMAPI المرفوض + افتراضيات غير آمنة.
- **Official source:** https://github.com/cheaper-inference/OmniRoute
- **License:** MIT (code only; upstream provider ToS separate) · **Commercial rights:** code MIT; provider free-tier terms govern routed calls · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=n/a · data=provider terms per routed model · audio=n/a · fonts=n/a · service=self-hosted; upstream quotas/ToS separate
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux · **Hardware:** Node.js local gateway port 20128
- **Install:** DO NOT INSTALL for quota aggregation; documented rejection 2026-12-24
- **Recommended for:** UNKNOWN
- **Avoid when:** aggregating free tiers; routing subscription accounts
- **Known limitations:** free-tier aggregation = same banned pattern as freellmapi (87 providers); subscription-account routing risks account closure; wider than freellmapi (290+ providers claimed) but wider in the banned direction
- **Alternatives:** primary=single approved provider quota + fallback map (current) · secondary=OpenRouter last-resort capped (current) · offline=local models where proven
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-24-moujtaba-for3on-candidates.md (documented comparison, no install) · **Security:** REJECTED: key-vault surface + insecure defaults + provider-ToS/quota-bypass risk · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** UNKNOWN - not installed; comparison vs freellmapi REJECTED in benchmark

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
