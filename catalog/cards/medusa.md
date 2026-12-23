# Medusa (headless commerce platform) — rank #159 overall

- **ID:** `medusa` · **Type:** Application · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** monetization, marketing · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-23
- **What it solves:** Self-hosted headless commerce platform (Node/TypeScript + Postgres) for own storefront/digital products; needs own hosting and a payment provider.
- **Official source:** https://github.com/medusajs/medusa
- **License:** MIT for core (LICENSE verified 2026-12-22; Enterprise Edition materials excluded under separate ENTERPRISE-LICENSE.md; 37,835 stars; updated 2026-12-22) · **Commercial rights:** allowed for MIT core; Enterprise Edition materials NOT free - never enable them · **Output rights:** yours
- **License layers:** code=MIT for core (LICENSE verified 2026-12-22; Enterprise Edition materials excluded under separate ENTERPRISE-LICENSE.md; 37,835 stars; updated 2026-12-22) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (self-hosted); payment gateway fees/payout rules are separate and not solved by the software
- **Platforms:** Linux · **Hardware:** Node + Postgres server; footprint unmeasured on 4vCPU/8GB
- **Install:** UNKNOWN - pin audited version, isolated install, no enterprise modules, synthetic catalog first
- **Recommended for:** own digital-product store if a payout-capable gateway exists
- **Avoid when:** before a lawful payout route exists; enabling Enterprise Edition materials
- **Known limitations:** does not solve Jordan payout/payment-gateway eligibility; hosting/maintenance burden vs marketplaces; enterprise features paywalled
- **Alternatives:** primary=none registered (no own store yet) · secondary=Saleor (BSD-3 headless commerce, 23,676 stars) / Bagisto (Laravel, 28,596 stars) - documented not registered · offline=itself (self-hosted; checkout needs network payment provider)
- **Fallback:** Keep previous stable version / current marketplace channel; library never auto-updates production. · **Rollback:** Remove isolated install and its DB volume; keep existing sales channel untouched.
- **Test results:** Not tested: server stack not run this cycle. Next: isolated install, synthetic digital product, measure RAM/CPU, verify no enterprise code paths. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
