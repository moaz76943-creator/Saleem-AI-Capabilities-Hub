# InvoicePlane (self-hosted invoicing) — rank #80 overall

- **ID:** `invoiceplane` · **Type:** Application · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** monetization, productivity · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-22
- **What it solves:** Lightweight self-hosted invoicing/clients/payments app (PHP + MySQL/MariaDB) for freelance/service income records.
- **Official source:** https://github.com/InvoicePlane/InvoicePlane
- **License:** MIT (LICENSE.txt verified 2026-12-22 incl. trademark notice for name/logo; 3,327 stars) · **Commercial rights:** allowed (MIT); name/logo trademark restrictions apply · **Output rights:** yours
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (self-hosted); payment gateway fees/payout rules are separate and not solved by the software
- **Platforms:** Linux · **Hardware:** PHP + MySQL/MariaDB; light, unmeasured
- **Install:** UNKNOWN - pin audited release, verify checksum, isolated synthetic clients first
- **Recommended for:** professional invoices/records for service clients
- **Avoid when:** public exposure without hardening/backups
- **Known limitations:** records invoices, does not collect money by itself; self-host security patching is on us
- **Alternatives:** primary=none registered (no invoicing tool yet) · secondary=Akaunting (accounting, 10,405 stars, license to verify) - documented not registered · offline=itself (self-hosted)
- **Fallback:** Keep previous stable version / current marketplace channel; library never auto-updates production. · **Rollback:** Remove isolated install and its DB volume; keep existing sales channel untouched.
- **Test results:** Not tested this cycle. Next: isolated install with synthetic client/invoice, PDF export check, backup/restore test. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
