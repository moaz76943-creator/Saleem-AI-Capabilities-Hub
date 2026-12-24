# Retention Exit Analyzer (ours) — rank #57 overall

- **ID:** `retention-exit-analyzer` · **Type:** Template · **Status:** TESTED · **Score:** 78
- **Domains:** audience-analytics, reels, simulation, reels-critique-repair · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Per-second retention CSV -> hook 2s, completion, mean, biggest drop, 3s exit window, A/B winner.
- **Official source:** templates/audience-analytics/
- **License:** MIT (ours) · **Commercial rights:** allowed (MIT, ours) · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python) · **Hardware:** very light
- **Install:** in-repo template, stdlib only, nothing to install
- **Recommended for:** find viewer exit window before re-render; A/B mean-retention compare (significance via ab-decision-guard)
- **Avoid when:** declaring a winner on tiny view counts; scraping platforms
- **Known limitations:** synthetic validation only - real per-second platform export still needed; sparse points interpolate exit window (warns); measures exit, does not guarantee retention or virality
- **Alternatives:** primary=platform analytics UI (no exit-window math) · secondary=ab-decision-guard for winner significance · offline=same script offline
- **Fallback:** Read curve manually per second. · **Rollback:** Delete template file; no state.
- **Test results:** TESTED 2026-12-24: planted exit within 1s 300/300 synthetic curves; A/B fixed-exit winner correct (mean 0.834 vs 0.757). benchmarks/RESULTS-2026-12-24-retention-exit.md · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** UNKNOWN · **Example:** python3 templates/audience-analytics/retention_exit.py curve.csv curveB.csv (مجرّب: 300 منحنى مزروع، benchmarks/RESULTS-2026-12-24-retention-exit.md)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
