# Polar (billing platform for developers) — rank #219 overall

- **ID:** `polar` · **Type:** Application · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** monetization · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-22
- **What it solves:** Open-source billing/subscriptions platform for software/digital products; hosted Polar service charges fees and pays via Stripe - hosted route is NOT free, only self-hosting the code is.
- **Official source:** https://github.com/polarsource/polar
- **License:** Apache-2.0 (LICENSE verified 2026-12-22; 10,578 stars; updated 2026-12-22) · **Commercial rights:** allowed (Apache-2.0) for self-hosted code; hosted service terms/fees separate · **Output rights:** yours
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-22; 10,578 stars; updated 2026-12-22) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (self-hosted); payment gateway fees/payout rules are separate and not solved by the software
- **Platforms:** Linux · **Hardware:** multi-service stack; footprint unmeasured
- **Install:** UNKNOWN - audit compose/services and network calls before any install; synthetic data only
- **Recommended for:** subscription billing for a future software product, self-hosted
- **Avoid when:** hosted plan (paid); assuming payout eligibility without verification
- **Known limitations:** hosted route = fees + Stripe payout eligibility (Jordan unverified); self-host complexity unmeasured
- **Alternatives:** primary=lago (registered same cycle) · secondary=Kill Bill (Apache-2.0 subscription billing, 5,913 stars) - documented not registered · offline=itself if self-hosted (payments need network)
- **Fallback:** Keep previous stable version / current marketplace channel; library never auto-updates production. · **Rollback:** Remove isolated install and its DB volume; keep existing sales channel untouched.
- **Test results:** Not tested: heavy stack, no payout route to validate against. Next: audit self-host requirements and whether it works without hosted Polar/Stripe. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
