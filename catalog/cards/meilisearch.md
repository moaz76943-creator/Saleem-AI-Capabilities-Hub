# Meilisearch (self-hosted search engine) — rank #212 overall

- **ID:** `meilisearch` · **Type:** Application · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** research, applications, productivity · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-22
- **What it solves:** Fast typo-tolerant full-text/hybrid search API (Rust) for own sites/apps/datasets. Enterprise Edition parts are BUSL-1.1 = excluded; core MIT.
- **Official source:** https://github.com/meilisearch/meilisearch
- **License:** MIT core + OpenLDAP (heed) + BUSL-1.1 EE parts excluded (LICENSE verified 2026-12-22; 60,284 stars) · **Commercial rights:** allowed for MIT core; EE/BUSL features excluded, hosted Cloud paid excluded · **Output rights:** yours (extracted third-party content keeps its own copyright)
- **License layers:** code=MIT core + OpenLDAP (heed) + BUSL-1.1 EE parts excluded (LICENSE verified 2026-12-22; 60,284 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** single Rust binary; unmeasured
- **Install:** UNKNOWN - pin audited release, verify checksum, bind localhost, set master key
- **Recommended for:** search over own datasets/catalogs/apps
- **Avoid when:** exposing without API key, EE-dependent designs
- **Known limitations:** EE features BUSL - do not depend on them; Arabic morphology/tokenization unmeasured; 2026-12-23 resolved vs bots/motion/skills additions: duplicate/low reels value, reversible
- **Alternatives:** primary=SQLite FTS5 (embedded, zero server) · secondary=Typesense (GPL, unverified) · offline=itself (self-hosted, offline capable)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not tested this cycle. Next: isolated binary, index synthetic Arabic/German dataset, typo/Arabic tokenization check, RAM measure. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
