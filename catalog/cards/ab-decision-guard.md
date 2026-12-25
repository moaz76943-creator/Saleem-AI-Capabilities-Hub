# A/B Decision Guard (ours) — rank #57 overall

- **ID:** `ab-decision-guard` · **Type:** Template · **Status:** TESTED · **Score:** 78
- **Domains:** audience-analytics, reels, simulation · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Views+completions per variant -> Wilson CI, two-proportion z-test, WINNER only at p<0.05 and >=5% lift, else INCONCLUSIVE + views needed. Stops crowning noise at tiny view counts.
- **Official source:** templates/audience-analytics/
- **License:** MIT (ours) · **Commercial rights:** allowed (MIT, ours) · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python) · **Hardware:** very light
- **Install:** in-repo template, stdlib only, nothing to install
- **Recommended for:** decide repeat-the-winner only on real evidence; size next test before rendering variants
- **Avoid when:** tiny samples as proof; non-comparable audiences/times
- **Known limitations:** binary outcome only (completion/hook-hold), not watch-time distribution; 5% false-winner by design at alpha .05; assumes independent comparable audiences; platform distribution bias not modeled
- **Alternatives:** primary=retention-exit-analyzer mean compare (no significance) · secondary=platform A/B UI when available · offline=same script offline
- **Fallback:** Read curve manually per second. · **Rollback:** Delete template file; no state.
- **Test results:** TESTED 2026-12-24 simulation 2000 trials/scenario: null false-winner 5.0-5.6% (=alpha, stated), real 30->36% power 81.6% at n=1000/variant, 24.3% at n=200; 3-vs-4 views correctly INCONCLUSIVE. benchmarks/RESULTS-2026-12-24-ab-decision.md · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** UNKNOWN · **Example:** python3 templates/audience-analytics/ab_decision.py --a-views 1200 --a-done 300 --b-views 1150 --b-done 360 (مجرّب: محاكاة 2000 تجربة/سيناريو، benchmarks/RESULTS-2026-12-24-ab-decision.md)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
