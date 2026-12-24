# Saleor (headless commerce API) — rank #213 overall

- **ID:** `saleor` · **Type:** Application · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** monetization · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Headless commerce API (Python/Django, GraphQL): catalog, checkout, orders, payments. Heavier alternative to Medusa for an own digital-goods store.
- **Official source:** https://github.com/saleor/saleor
- **License:** BSD-3-Clause (LICENSE verified 2026-12-23; 23,677 stars; updated 2026-12-23) · **Commercial rights:** BSD-3: commercial use allowed, keep notices, no endorsement · **Output rights:** Store/catalog/order data are yours
- **License layers:** code=BSD-3-Clause (LICENSE verified 2026-12-23; 23,677 stars; updated 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted, no quotas; payment gateways still charge their own fees and need merchant accounts/KYC (owner step)
- **Platforms:** Linux (Python/Django + PostgreSQL + Redis) · **Hardware:** Django+Postgres+Redis+dashboard; heavyweight for 4vCPU/8GB shared VM, footprint unmeasured
- **Install:** UNKNOWN - pin release images+checksums and audit compose before any deploy
- **Recommended for:** own storefront ONLY after proven order volume
- **Avoid when:** before first real orders; storing card data
- **Known limitations:** heavyweight vs Medusa for a small digital store; GraphQL-only API = more integration work; cloud/paid Saleor offerings excluded - self-host only
- **Alternatives:** primary=medusa (registered) · secondary=marketplace platforms (current) · offline=manual orders + invoiceplane (registered)
- **Fallback:** Stay on marketplaces/manual until a store is justified by real orders. · **Rollback:** Export catalog/orders, stop stack, revoke gateway keys.
- **Test results:** Not tested 2026-12-23: full stack too heavy for a light cycle. Medusa (registered) stays first candidate; Saleor only if Medusa fails a measured requirement. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
