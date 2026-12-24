# Qdrant (vector search engine) — rank #144 overall

- **ID:** `qdrant` · **Type:** Service · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** research, productivity · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Rust vector database/search engine: embeddings similarity, hybrid search, filtering - local semantic search over notes/research/datasets.
- **Official source:** https://github.com/qdrant/qdrant
- **License:** Apache-2.0 (LICENSE verified 2026-12-23; 36,152 stars; updated 2026-12-23) · **Commercial rights:** Apache-2.0 code; cloud offering exists - local self-host only, never paid cloud · **Output rights:** Your vectors/data are yours
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-23; 36,152 stars; updated 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted, no quotas; RAM scales with vectors (in-memory HNSW)
- **Platforms:** Linux (Rust binary/Docker) · **Hardware:** RAM-heavy at scale; small collections fine on 4vCPU/8GB
- **Install:** pinned binary/Docker; not installed - test with small synthetic collection first
- **Recommended for:** semantic dedupe/search over growing research corpus
- **Avoid when:** small corpora keyword search already handles; paid cloud
- **Known limitations:** needs an embedding model (separate license/cost gate); overkill until corpus is large; RAM at scale
- **Alternatives:** primary=ripgrep + registry search script (current) · secondary=meilisearch (registered, keyword) · offline=itself (local)
- **Fallback:** Keyword search (meilisearch/ripgrep) remains primary until semantic gap is measured. · **Rollback:** Stop service, delete data dir; source documents untouched.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** semantic search over research notes; dedupe candidate tools by embedding

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
