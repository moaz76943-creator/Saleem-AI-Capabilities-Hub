# simulate stability + identical-variant cache — 2026-12-25 (23:26 simulation cycle)

Capability served: 5 (measure, fix from exit point, repeat the winner).

## Defect (planted sample, before)
- Stability checked only `motion` equality: best {motion T, scene F,
  hook 1.5, silence 1.0} @70, then winners {scene T} @65 and
  {scene T, hook 0} @60 both counted stable -> learner stops after 2
  rounds although the winning variant changed every round.
- The all-good winner's round-2 mutation grid dedupes to itself, so the
  identical variant was re-rendered every round (~23s/proxy shared CPU).

## Fix
- `is_stable_round`: stable only when the same full parameter set wins
  again without improving (`variant_key` ignores round id).
- Cross-round `seen` cache in main: identical parameters are never
  re-rendered; reused results are marked `cached` in results.jsonl.

## After (same planted sample)
- Moved variant @65: not stable. Same variant @70: stable. Same variant
  improved @75: not stable. No best: not stable.
- Locked by test `SimulateStabilityCache` in tests/test_skills.py.

Limit: planted dicts, no full 16-variant render round this cycle.
