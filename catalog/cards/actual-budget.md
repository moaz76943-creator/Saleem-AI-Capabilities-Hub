# Actual Budget (local-first finance) — rank #62 overall

- **ID:** `actual-budget` · **Type:** Application · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** monetization, productivity · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Local-first budgeting/finance app with self-hostable sync server. Tracks income/expenses across channels in one ledger UI.
- **Official source:** https://github.com/actualbudget/actual
- **License:** MIT (LICENSE.txt verified 2026-12-23; 30,995 stars; updated 2026-12-23) · **Commercial rights:** MIT: commercial use allowed · **Output rights:** Budget data are yours; local-first, exportable
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted sync server free; bank-sync integrations (GoCardless/SimpleFIN) are paid/regional and excluded - manual/CSV import only
- **Platforms:** Linux (Node.js server), Web, Desktop · **Hardware:** Node server, light; unmeasured
- **Install:** UNKNOWN - pin server image/version+checksum, audit before deploy
- **Recommended for:** visual income/expense tracking once revenue exists
- **Avoid when:** storing bank credentials; before any revenue to track
- **Known limitations:** bank sync paid/regional - manual entry; personal-finance focus, not business invoicing
- **Alternatives:** primary=beancount (registered, text ledger) · secondary=spreadsheet (current) · offline=beancount
- **Fallback:** Beancount/spreadsheet until volume justifies a UI. · **Rollback:** Export budget, stop server, delete data.
- **Test results:** Not tested 2026-12-23. Firefly III (AGPL, PHP, 25,555 stars) noted as heavier alternative, not registered to avoid duplicate. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
