# RESULTS 2026-12-26 — top-discovery / non-commercial gate + habibi-tts

Capability served: (1) topic/tool research that earns a test slot + (3) correct,
commercially-licensed Arabic voice — the exceptional list must never spend the
one test slot on a non-commercial tool.

- Defect (planted sample, same items before/after): `daily_top_tools.filter_candidates`
  spaced hyphens in the description but BAD phrases kept theirs, so
  "non-commercial" and "cc-by-nc" could never match; "non_commercial"
  (underscore) slipped too; and a repo whose SPDX license is CC-BY-NC-4.0
  passed as exceptional. Before: 3/4 noise kept (only "api-key required"
  dropped, via the separate "api key" phrase).
- Fix: `_norm()` (lowercase, hyphen/underscore → space, collapse) applied to
  BOTH description and BAD phrases; "noncommercial" added; SPDX `-NC`
  licenses dropped as bad_keyword, `LicenseRef-*` as unclear_license.
  After: only the clean control kept (bad_keyword=4 on the 5-item sample).
  Locked by `DailyTopGate.test_noncommercial_hyphen_underscore_and_nc_license_filtered`.
  Limit: phrase gate only — a non-commercial tool with clean wording and a
  permissive code license still needs the weights-license audit (habibi-tts
  below is exactly that shape).
- Pending resolved before any addition: habibi-tts UNDER_REVIEW → EXPERIMENTAL
  unscored. Connector audit only, no code executed: HEAD 7ed86e1 (v0.1.4,
  2026-12-20), LICENSE MIT re-read, README split re-verified — specialized
  MSA/EGY/ALG/IRQ/MAR weights Apache-2.0, unified/SAU/UAE CC-BY-NC-SA-4.0
  excluded. Heavy torch/F5 stack, CPU latency/RAM unmeasured, reference
  conditioning is a cloning risk (own/consented voice only), pronunciation
  needs a human listening gate. Kept, not removed (excellent candidate);
  current voice stays primary. Pending 46→45, WIP cap 46→45.
- Discovery: github_stars top-discovery = awesome lists only, no candidate
  serving the five capabilities; daily_top_tools re-run: nothing exceptional
  (known=11, documented_no_add=4). No new UNDER_REVIEW.
- Registry 305 (129 TESTED / 45 UNDER_REVIEW / 20 EXPERIMENTAL);
  generate+validate 0 errors; unittest 54 OK; golden 9 pass / 3 skip.
