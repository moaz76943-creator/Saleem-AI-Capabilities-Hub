# Beancount (double-entry text accounting) — rank #175 overall

- **ID:** `beancount` · **Type:** Library · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** monetization, productivity · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Double-entry accounting from plain-text files (Python). Version-controllable ledger for service/store income, fees, payouts - no server, no database.
- **Official source:** https://github.com/beancount/beancount
- **License:** GPL-2.0 (COPYING verified 2026-12-23; 6,329 stars; updated 2026-12-22) · **Commercial rights:** GPL own use; copyleft on distribution of modified code; ledger data are yours · **Output rights:** Ledger files/reports are yours
- **License layers:** code=GPL-2.0 (COPYING verified 2026-12-23; 6,329 stars; updated 2026-12-22) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CLI/library, no quotas, offline
- **Platforms:** Linux (Python) · **Hardware:** Python only, negligible
- **Install:** pip install beancount==3.2.3 in isolated venv (tested); pin version
- **Recommended for:** auditable income/fee/payout ledger from first dollar; agent-maintained books with balance assertions
- **Avoid when:** publishing real ledger data; as invoicing system
- **Known limitations:** text syntax learning curve; no invoicing/UI (Fava web UI exists, GPL, untested); multi-currency/FX needs care; Resolved 2026-12-23: zero current need at $0 income; revisit when real accounting exists.
- **Alternatives:** primary=spreadsheet (current) · secondary=actual-budget (registered) · offline=itself (fully offline)
- **Fallback:** Ledger is plain text: readable without the tool, zero lock-in. · **Rollback:** Delete venv; ledger files remain plain text.
- **Test results:** TESTED light 2026-12-23: beancount 3.2.3 in throwaway venv; synthetic ledger (open Cash/Income, 50 USD service sale, balance assertion) passed bean-check, loader returned 4 entries 0 errors, Assets:Cash balance 50.00 USD. Venv deleted. Narrow scope = no score yet. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** bean-check ledger.beancount; loader.load_file + realization for balances

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
