# BTCPay Server (Bitcoin payments) — rank #175 overall

- **ID:** `btcpay-server` · **Type:** Application · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** monetization · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Self-hosted Bitcoin/Lightning payment processor: invoices, point of sale, no intermediary fees. Only useful if buyers actually pay in BTC.
- **Official source:** https://github.com/btcpayserver/btcpayserver
- **License:** MIT (LICENSE verified 2026-12-23; 7,987 stars; updated 2026-12-22) · **Commercial rights:** MIT: commercial use allowed · **Output rights:** Invoices/keys are yours; custody is yours alone
- **License layers:** code=MIT (LICENSE verified 2026-12-23; 7,987 stars; updated 2026-12-22) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted, no processor fees; on-chain/Lightning network fees apply; needs a Bitcoin node (pruned possible) = disk/bandwidth
- **Platforms:** Linux (Docker, .NET) · **Hardware:** Docker stack + Bitcoin node; heavy for shared 4vCPU/8GB VM, unmeasured
- **Install:** UNKNOWN - audit btcpayserver-docker, pin images+checksums; never on production VM with real funds without owner decision
- **Recommended for:** only if a real buyer insists on BTC
- **Avoid when:** speculative deployment; holding meaningful funds hot
- **Known limitations:** buyer demand for BTC payment unproven; self-custody = irreversible loss risk; Jordan crypto/tax rules unverified
- **Alternatives:** primary=marketplace/platform payouts (current) · secondary=polar/lago (registered) · offline=manual invoicing
- **Fallback:** Do not deploy without proven buyer demand + owner legal/tax decision. · **Rollback:** Sweep funds to cold wallet, revoke API keys, stop stack.
- **Test results:** Not tested 2026-12-23 and not planned: no evidence buyers want BTC payment; custody/legal risks outweigh. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
