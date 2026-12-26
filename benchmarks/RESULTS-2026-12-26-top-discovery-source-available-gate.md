# RESULTS 2026-12-26 — top-discovery / source-available + trial gate, bundletool

Capability served: (1) topic/tool research that earns a test slot — the
exceptional list must never spend the one test slot on a tool that is not
truly free/commercial in our use.

- Defect (planted sample, same 6 items before/after): BUSL-1.1, SSPL-1.0 and
  Elastic-2.0 SPDX licenses, a "research only / personal use only"
  description, and a "free trial, subscription required" description all
  passed `daily_top_tools.filter_candidates` as exceptional. Before: 5/5
  noise kept beside the clean control.
- Fix: source-available SPDX prefixes (BUSL/SSPL/Elastic/PolyForm) and
  CC-BY-ND dropped as bad_keyword; BAD phrases research only / personal
  use only / free trial / subscription / freemium added. After: only the
  clean control kept (bad_keyword=5). Locked by
  `DailyTopGate.test_source_available_and_trial_funnel_filtered`.
  Limit: phrase/SPDX gate only — clean wording over restrictive weights
  still needs the license-layers audit before any adoption.
- Simulation this cycle: simulate.py 1 round workers=2 hit the 180s budget
  under machine load (renders 8-31s vs 6-9s earlier); accumulated
  benchmarks/simulation/results.jsonl (98 trials) still ranks
  motion+scene_change, hook_delay 0, silence 0 best (proxy 100) — current
  ffmpeg line stays primary. Round not claimed complete.
- Pending resolved before any addition: bundletool UNDER_REVIEW →
  EXPERIMENTAL unscored. Connector audit only, no code executed: 4,062
  stars, LICENSE Apache-2.0 (blob d645695), HEAD 586a43a "Prepare for
  release 1.18.3" 2025-12-15 (last_activity corrected from repo
  updated_at 2026-12-25, which is not a push). No Java in this VM, so
  size/inspect unmeasured; manual AAB zip inspection stays primary.
  Retest with JDK: pinned jar + checksum, get-size/inspect on a synthetic
  .aab; signing/keystore use excluded until audit. Excellent Google tool,
  kept not removed. Pending 42→41, WIP cap 42→41 (cap_history also closes
  the 08:26 openreel-video record gap, 43→41).
- Discovery: github_stars top-discovery = awesome lists only, no candidate
  serving the five capabilities; daily_top_tools: nothing exceptional
  (known=11, documented_no_add=4). No new UNDER_REVIEW.
- Registry 307 (131 TESTED / 41 UNDER_REVIEW / 24 EXPERIMENTAL);
  generate+validate 0 errors; unittest 57 OK; golden 9 pass / 3 skip.
