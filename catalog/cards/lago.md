# Lago (usage-based billing) — rank #138 overall

- **ID:** `lago` · **Type:** Application · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** monetization · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-23
- **What it solves:** Self-hosted metering/pricing/billing/invoicing for software/AI products; cloud version paid and excluded.
- **Official source:** https://github.com/getlago/lago
- **License:** AGPL-3.0 (LICENSE verified 2026-12-22; 11,023 stars) · **Commercial rights:** allowed for own use (AGPL-3.0 network copyleft if offered as service); cloud paid excluded · **Output rights:** yours
- **License layers:** code=AGPL-3.0 (LICENSE verified 2026-12-22; 11,023 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (self-hosted); payment gateway fees/payout rules are separate and not solved by the software
- **Platforms:** Linux · **Hardware:** multi-service (Go/API/workers + DB); footprint unmeasured
- **Install:** UNKNOWN - pin audited version, isolated synthetic metering test first
- **Recommended for:** usage-based pricing if a metered API/product launches
- **Avoid when:** simple one-off digital sales (too heavy)
- **Known limitations:** overkill without a metered product; does not provide payout route
- **Alternatives:** primary=polar (registered same cycle) · secondary=flexprice (usage billing, 6,866 stars) - documented not registered · offline=itself (self-hosted)
- **Fallback:** Keep previous stable version / current marketplace channel; library never auto-updates production. · **Rollback:** Remove isolated install and its DB volume; keep existing sales channel untouched.
- **Test results:** Not tested this cycle. Next: isolated install, synthetic usage events -> invoice, measure resources. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
