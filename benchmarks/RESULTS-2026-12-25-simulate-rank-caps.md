# Simulation cycle 2026-12-25 13:26 — simulate rank respects hard caps; SkillOpt EXPERIMENTAL

Capability served: 5 (measure/repair, repeat the winner) + 2 (hook understood
instantly) — the simulation learner must never mutate toward a variant whose
hook is black or whose audio is missing.

## Defect, planted sample before/after
Before: `scripts/simulate.py` ranked variants with its own inline formula
(100 − 15×variable defects − hook_delay×5) and never read critique's
`score_caps`. On the same planted defect sets: clean variant with 3 minor
defects ranked 55, while a no-audio variant ranked 85, a black-hook variant
70 and a clipping variant 85 — all above the clean variant, although
reels_critique caps them at 20/20/40. The learner's mutation step would
select and breed the hard-defect variant.
After: extracted `rank_score(critique, hook_delay_s)`; rank is min(formula,
every score cap). Same sample: clean 55 (unchanged), no-audio 85→20,
black-hook 70→20, clipping 85→40, perfect proxy 100, hook-delay 1.5 clean
92.5. Locked by SimulateRankCaps.test_rank_never_above_hard_caps.
Limit: planted defect sets, not a full 16-variant render round (each proxy
render ~23s on shared CPU); the ranking function is the measured unit.

## Live search
github_stars simulation: rea-video / PySceneDetect / VideoPipe /
claude-real-video / claude-video-vision / reelbench-skills — all registered
or documented no-add. daily_top_tools: no exceptional candidate
(documented_no_add=4).

## Resolved pending: microsoft-skillopt -> EXPERIMENTAL (unscored)
Connector source audit @6f3f8ca (README SHA f527557), no code executed:
MIT skill-training framework (epochs, mini-batch, learning rate, held-out
validation gate; skillopt-sleep nightly CLI, ~20,285 stars signal, pushed
2026-12-25). Every epoch spends model calls, so it is not truly free in our
use unless a local model drives it; local-model quality/CPU and vendor
gains on our skills are unmeasured. simulate.py + critique caps stay
primary. Revisit only with an isolated local-model-only, quota-budgeted
trial on one of our skills with measured before/after. UNDER_REVIEW 53→52,
WIP cap 53→52.
