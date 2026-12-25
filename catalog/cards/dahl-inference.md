# Dahl Inference — rank #265 overall

- **ID:** `dahl-inference` · **Type:** Service · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** ai-models, quota-tokens · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** بوابة OpenAI-compatible لنماذج مفتوحة على شبكة GPU لامركزية (Gonka): منحة تسجيل 100M توكن مرة واحدة، تنتهي بعد 7 أيام خمول، ثم مدفوع.
- **Official source:** https://inference.dahl.global/
- **License:** closed service · **Commercial rights:** UNKNOWN - trial grant terms, then paid · **Output rights:** UNKNOWN
- **License layers:** code=closed · weights=model licenses separate · data=UNKNOWN · audio=n/a · fonts=n/a · service=trial grant then paid
- **Cost:** TRIAL_ONLY · **Limits:** UNKNOWN
- **Platforms:** Linux · **Hardware:** none (cloud)
- **Install:** DO NOT REGISTER for trial grant; documented rejection 2026-12-24
- **Recommended for:** UNKNOWN
- **Avoid when:** sending private prompts to unknown nodes; building on expiring trial grants
- **Known limitations:** 100M tokens one-time, expires 7 idle days, then paid = TRIAL_ONLY banned class; only 3 rotating models documented; data handling on decentralized nodes unproven
- **Alternatives:** primary=approved provider quotas + local models (current) · secondary=OpenRouter last-resort capped (current) · offline=local models where proven
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-24-ahmedyahia6-candidates.md (documented comparison, no install) · **Security:** REJECTED: one-time expiring grant + prompts to unknown decentralized nodes + bulk-account abuse ecosystem around it · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** UNKNOWN - not registered; documented grant/expiry comparison in benchmark

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
