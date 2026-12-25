# Top-discovery cycle 2026-12-25 12:26 — daily_top fork/topic gate; OpenMontage EXPERIMENTAL

Capability served: 1 (topic research) + 5 (measure/repair) — discovery list
accuracy is the measurement; a noisy "exceptional" list wastes the next
cycle's test budget on known/cloning tools.

## Defect, planted sample before/after
Before: fork of a known tool (fork=true, clean MIT) and a voice-cloning
repo with clean description (cloning only in topics=["voice-cloning"])
both kept as exceptional new (2/2 noise). Also main() built the known-URL
set from source_repository only; 11 registry entries carry the GitHub URL
only in official_url, so they could be re-listed as new.
After: fork dropped (new dropped["fork"] counter), bad-keyword scan covers
description + name + topics (hyphens normalized), known set includes
official_url. Planted: only z/real-new kept, fork=1, bad_keyword=1.
Locked by DailyTopGate.test_fork_and_topic_only_cloning_filtered.
Limit: planted sample; live run below is the real-world check.

## Live search
github_stars top-discovery: only awesome lists (build-your-own-x,
awesome, awesome-selfhosted...) — no candidate serving the 5 capabilities.
daily_top_tools rerun after fix: see catalog/DAILY_TOP.md (no exceptional).

## Resolved pending: openmontage -> EXPERIMENTAL (unscored)
Connector source audit @cdf36a0, no code executed: 90,960 stars, pushed
2026-12-24, AGPL-3.0 external only. .env.example 7.3KB provider keys;
bundled skills include ElevenLabs music (paid key; music banned by owner
rules) and Remotion rendering (own company-license layer). Free
fully-local path, Arabic quality, CPU cost unmeasured; ffmpeg/GOLDEN
stays primary. Card defects fixed: commercial_rights wrongly said
"Apache-2.0" and recommended_uses described HyperFrames (GSAP) —
copy-paste from another entry. UNDER_REVIEW 54->53, cap 54->53.
Revisit only with isolated free-path render passing maker_gate
--expect-caption. Rollback: status field only, no install to remove.
