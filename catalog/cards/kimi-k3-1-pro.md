# Kimi K3.1 Pro (Moonshot AI) — rank #264 overall

- **ID:** `kimi-k3-1-pro` · **Type:** Model · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** نموذج مفتوح الأوزان 2.8T بترخيص معدل عن MIT تجاري صريح لنا، لكن أوزانه 1.56TB وتحتاج GPU مركز بيانات؛ مرفوض لبيئتنا CPU الحالية ويعاد النظر عند توفر GPU.
- **Official source:** https://huggingface.co/moonshotai/Kimi-K3.1-Pro/raw/main/LICENSE
- **License:** Kimi K3.1-Pro License (modified MIT): free use/copy/modify/sell; separate agreement only for model-as-service >$20M/12mo; name display >100M MAU or >$20M/mo · **Commercial rights:** allowed explicit for us (modified MIT, verified official LICENSE 2026-12-24) · **Output rights:** yours per license (AS IS, no warranty)
- **License layers:** code=modified MIT (Kimi K3.1-Pro License) · weights=modified MIT, commercial allowed below huge-scale thresholds · data=training data not public · audio=n/a · fonts=n/a · service=hosted free limited; API $2/$10 per 1M tokens
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** weights ~1.56TB, 2.8T total/104B active params, 1M context; hosted free plan limited; API $2 in/$10 out per 1M tokens
- **Platforms:** Web · **Hardware:** multi-GPU datacenter (about 8 accelerators); CPU-only impossible in practice
- **Install:** DO NOT DOWNLOAD on CPU environment; revisit only with real GPU access or official small distilled release
- **Recommended for:** UNKNOWN
- **Avoid when:** CPU-only environment; downloading weights without GPU
- **Known limitations:** 1.56TB weights, datacenter GPU only; hosted free plan limited, API paid; benchmarks vendor-reported; qwen3-4b UNDER_REVIEW narrower but locally runnable
- **Alternatives:** primary=qwen3-4b UNDER_REVIEW (locally runnable) · secondary=approved provider quotas (current) · offline=smaller local models
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-24-mahmoud-jabaly-candidates.md · **Security:** REJECTED for current hardware only: license clean, runtime infeasible here · **Next review:** 2026-12-31
- **Last activity:** UNKNOWN · **Example:** UNKNOWN - not run; official license/size verification in benchmark

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
