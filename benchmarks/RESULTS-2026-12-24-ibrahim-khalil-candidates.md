# Ibrahim Khalil candidates — comparison evaluation 2026-12-24

Page: ~263 posts / 6 months, n8n automation. Candidates evaluated head-to-head
against what we have; duplicate ≠ reject, better/wider wins with measured
evidence. Under-review cap was full (64/64), so no new UNDER_REVIEW entries;
the two wider candidates go to the documented wait queue below, unscored.

## Wait queue (wider, unscored, enter when cap frees + isolated test)
1. **Hindsight (hindsightai/hindsight, MIT)** — structured agent memory
   (retain/recall/reflect, Postgres+pgvector, 4-way search). Wider than
   claude-mem UNDER_REVIEW (hooks/telemetry audit pending) on consolidation
   into beliefs. Blockers before test: needs LLM for extraction (cost/quota),
   default MCP endpoint reportedly unauthenticated + Memory Defense off by
   default — lock down before any sensitive data. Test: Arabic fact
   retain/recall sample vs claude-mem, local model only.
2. **NVIDIA OpenShell (Apache-2.0, Rust)** — kernel-enforced agent sandbox
   (Landlock + seccomp, default-deny network, credentials injected only to
   approved endpoints). Wider than wasmer TESTED 72 (Wasm modules only) and
   our run-sandboxed. Blockers: v0.1.x experimental interfaces, needs
   Landlock ABI 3 / Docker; installer is curl|sh (banned pattern — use
   pinned release binary + hash). Test: default-deny proof (blocked GET,
   allowed GET, blocked POST) in isolation.

## Already ours (no change)
- HyperFrames, Ponytail — registered. Paperclip / VODER — wait queue per brief.
- **n8n templates** — n8n already REJECTED (Sustainable Use License fair-code,
  not OSI open source); templates inherit that gate.

## Rejected by comparison (registered REJECTED, no score)
- **World Monitor** (koala73, AGPL-3.0) — wider than miniflux/changedetection
  but geopolitics/conflict monitoring is off-mission, ~450MB repo, AGPL
  network copyleft, hosted value behind paid plans + 65+ data providers.
- **MiniMind** (Apache-2.0) — full LLM training pipeline wider than llama-cpp,
  but GPU-only (our env CPU), 64M toy hallucinates per own README, no Arabic.
  Conditional revisit if GPU arrives.
- **OpenSRE** (Tracer-Cloud, Apache-2.0) — public alpha v0.1, needs LLM key/
  Ollama + infra access, telemetry opt-out; we have no failing CI/production.
  Name collides with swapnildahiphale/OpenSRE.
- **Sherlock** (MIT) — 400+ site username probing: abuse/rate-limit risk,
  hit ≠ same person, profiling others vs our privacy lines. Own-brand check
  on known platforms manually is safer.
- **AirLLM** (Apache-2.0) — 70B on 4GB VRAM wider than llama-cpp, but
  GPU-required, disk-bound (~292s/token cited for Kimi K3), ~2x disk.
  Conditional revisit only with GPU.
- **Decepticon** (Apache-2.0) — autonomous offensive attack chains
  (exploitation/C2); legal only with written authorization we do not have.
  Safety gate, not tested.
- **API Mega List** (cporter202) — 11k+ APIs but NO license file, 200
  sponsored listings, paid-community funnel; per-API terms unverified.
- **release-audit.py** — at least 3 distinct same-name scripts, no confirmed
  original; narrower than our measured guards.

Registry 268→276 by this evaluation (277 after a parallel cycle),
under-review 64/64 at evaluation (cap full). Validate 0 errors, 42 tests OK.
