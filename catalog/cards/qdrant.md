# Qdrant (vector search engine) — rank #111 overall

- **ID:** `qdrant` · **Type:** Service · **Status:** TESTED · **Score:** 72
- **Domains:** research, productivity · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** Rust vector database/search engine: embeddings similarity, hybrid search, filtering - local semantic search over notes/research/datasets.
- **Official source:** https://github.com/qdrant/qdrant
- **License:** Apache-2.0 (LICENSE verified 2026-12-23; 36,152 stars; updated 2026-12-23) · **Commercial rights:** Apache-2.0 code; cloud offering exists - local self-host only, never paid cloud · **Output rights:** Your vectors/data are yours
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-23; 36,152 stars; updated 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted, no quotas; RAM scales with vectors (in-memory HNSW)
- **Platforms:** Linux (Rust binary/Docker) · **Hardware:** RAM-heavy at scale; small collections fine on 4vCPU/8GB
- **Install:** pinned official musl binary v1.21.0 isolated (gnu build needs glibc 2.43 absent here); sha256 3d31e85e54cf6e461680dafdbe7d45ac6e16635ba6e7fa721e1b65c707d03e69; telemetry disabled, localhost only
- **Recommended for:** semantic dedupe/search over growing research corpus
- **Avoid when:** small corpora keyword search already handles; paid cloud
- **Known limitations:** needs an embedding model (separate license/cost gate); overkill until corpus is large; RAM at scale; gnu build needs glibc 2.43 (absent here) - use musl build; startup ~31s under CPU throttle measured
- **Alternatives:** primary=ripgrep + registry search script (current) · secondary=meilisearch (registered, keyword) · offline=itself (local)
- **Fallback:** Keyword search (meilisearch/ripgrep) remains primary until semantic gap is measured. · **Rollback:** Stop service, delete data dir; source documents untouched.
- **Test results:** benchmarks/RESULTS-2026-12-24-motion-guard.md: isolated v1.21.0 musl, dim4 cosine, 3 Arabic-payload points, search 1.0/0.994 exact ranking, delete OK; startup ~31s CPU-throttled · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** semantic search/dedupe over research corpus once embedding model passes its own license gate (مجرّب: collection+Arabic payload search 2026-12-24)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
