# Top-discovery documented-no-add gate + edge-tts quarantine (2026-12-25, 08:26 cycle)

Capability served: (5) real measurement / repeat-the-winner decisions, and
(1) topic research time not re-spent on already-judged tools.
Question: what do I need for a million-view Reel? Discovery that surfaces
only genuinely new, gate-passing candidates — not the same rejected tools
re-labelled "exceptional" every two days.

## Gap measured before fix
`scripts/daily_top_tools.py` deduped only against registry entries.
Live run 2026-12-25 listed 4 "exceptional new" candidates:
unslothai/unsloth, GraphiteEditor/Graphite, modelscope/FunASR,
nexu-io/openmotion. All four were already evaluated and documented
no-add on 2026-12-23 (daily-log 2026-12-23; benchmarks/
RESULTS-2026-12-23-top-discovery-gate.md): GPU-only waitlist, heavy
design duplicate, whisper duplicate with unproven Arabic, BYOK
paid-model funnel duplicate. Precision of the exceptional list: 0/4.

## Fix + after (same live sample, minutes apart)
New `registry/discovery_seen.json` records documented no-add repos with
date + reason; `filter_candidates(..., documented_no_add)` drops them
under a counted `documented_no_add` reason; reconsideration requires new
evidence answering the recorded reason, then removing the entry.
After: exceptional list empty ("nothing exceptional new today"),
filtered noise {duplicate:2, known:11, bad_keyword:2,
unclear_license:1, documented_no_add:4}. Regression locked in
`tests/test_skills.py::DailyTopGate.test_documented_no_add_not_relisted`.
Limit: seed contains only the 4 exact repos proven re-listed; future
documented no-adds must be appended in the same cycle they are judged.

## Pending resolved before any addition: edge-tts -> QUARANTINED
Audit only; no text sent to the service, no code run. Card evidence
(verified 2026-12-23): unofficial client for Microsoft Edge online TTS,
script text sent to Microsoft servers, service/voice commercial rights
for monetized Reels UNVERIFIED, SSL failures observed in this
environment, endpoint can break/block anytime. Owner gate: ambiguity on
truly-free/commercial = QUARANTINED whatever the quality. Not deleted:
re-review only with official Microsoft terms explicitly allowing this
use. English-only production and local Apache-2.0 voices make it
non-blocking. UNDER_REVIEW 58 -> 57, cap 58 -> 57.

## Also checked, no addition
- github_stars top-discovery live: only generic awesome lists
  (build-your-own-x, awesome, awesome-selfhosted, awesome-python...),
  none serving the five Reel capabilities; stars = signal only.
- changedetection-io 0.71.5 wheel (6.4MB) failed the execution-risk
  check on download and was deleted unrun; stays UNDER_REVIEW unscored.
- rea-video clone exceeded 3.5 min and was stopped; GitHub API then
  rate-limited (403). Stays UNDER_REVIEW; audit via connector next cycle.
