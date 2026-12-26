# RESULTS 2026-12-26 — Graph API version sunset guard (scheduling/distribution)

- Gap: `reels-auto-publisher/publish_reels.py` pinned Graph API `v21.0` by
  default (workflow sets no `GRAPH_VERSION`). Meta's version table (read via
  live search 2026-12-26, multiple summaries of developers.facebook.com):
  v21.0 available until **2027-01-21**, then removed; calls to a removed
  version are silently answered by the next oldest usable version (v22.0) —
  an untested version change mid-publish, 26 days out. v25.0 available
  until 2028-07-29; v26.0/v27.0 current (TBD end).
- Fix: `graph_version()` — default `v25.0` (mature, long support window;
  our calls are plain POSTs, no legacy protocol features), refuse pins
  below v22.0 or malformed (`v25`, `latest`, `v25.1`) fail-closed at
  import, before any network call.
- Measured: planted test 12/12 (default/empty→v25.0, v22/v25/v26/v27 pass,
  v21/v20/malformed refused); publisher `--dry-run` exit 0; explicit
  `GRAPH_VERSION=v21.0` refused with reason. Test:
  `goals/goal/hidden_files/reels-tools-research/2026-12-26-1814-scheduling/test_graph_version.py`.
- Limit: no live Meta call (tokens live in GitHub Secrets, Muse 4 owns
  Actions); first real FB publish on v25.0 is the live proof — watch ledger.
- Candidates documented no-add: itskavin/ZeroCost-Shorts (fork, whole
  faceless pipeline, token custody), khan-masud/YT-Automator (MIT whole
  pipeline, Edge TTS/Gemini/Pexels, token custody) — both narrower than
  our gated publisher head-to-head (no Gemini gate, topic lock, dedup,
  ambiguous ledger, slot/collision guards). JPalgo verdict stands.
  `notifySubscribers` defaults true (official videos.insert docs) — that
  is the desired behaviour for 12:00/20:00 slots, not suppressed.
- Registry unchanged (309). Next axis: templates/skills/MCP/bots.
