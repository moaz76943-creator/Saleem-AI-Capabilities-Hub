# sqlite-utils (SQLite CLI/Python) — rank #110 overall

- **ID:** `sqlite-utils` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** productivity, research, language-learning · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-23
- **What it solves:** CLI + Python library to insert/query/transform SQLite from JSON/CSV: quick local datasets, dedupe, FTS. 2,293 stars 2026-12-23.
- **Official source:** https://github.com/simonw/sqlite-utils
- **License:** Apache-2.0 (LICENSE verified 2026-12-23) · **Commercial rights:** Apache-2.0, commercial use allowed · **Output rights:** Your databases/data are yours
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python) · **Hardware:** very light
- **Install:** pip pinned (tested 3.39) in venv; removed after test
- **Recommended for:** quick local dataset building/querying; dedupe/FTS over notes and ledgers
- **Avoid when:** multi-writer production DB; un-audited plugins
- **Known limitations:** single-writer SQLite limits; plugins need audit
- **Alternatives:** primary=python sqlite3 stdlib (current) · secondary=Datasette (not registered) · offline=sqlite3 CLI
- **Fallback:** Stdlib sqlite3 scripts. · **Rollback:** Remove venv; .db files standard SQLite.
- **Test results:** TESTED 2026-12-23 isolated venv (deleted after): sqlite-utils 3.39 inserted 2-row German/Arabic JSON into SQLite, query count=2 correct. Narrow scope, no score. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** UNKNOWN · **Example:** vocabulary/dataset tables, outreach dedupe checks, log analysis with SQL

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
