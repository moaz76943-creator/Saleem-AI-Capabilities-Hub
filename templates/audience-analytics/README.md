# audience-analytics template — retention exit-point analyzer

`python3 templates/audience-analytics/retention_exit.py curve.csv [curveB.csv]`
CSV `second,retention` (0–1 or %, per-second platform export). Stdlib only, MIT (ours).
Reports hook retention at 2s, completion, mean retention, biggest step drop,
3s exit window to fix first, and A/B winner. Sparse points warn (interpolated).
Measured 2026-12-24: planted exit detected within 1s in 300/300 synthetic curves;
fixed-exit B beat A (mean 0.834 vs 0.757). Real platform curve still needed —
synthetic detection is not viewer proof. See `benchmarks/RESULTS-2026-12-24-retention-exit.md`.

`ab_decision.py --a-views N --a-done K --b-views N --b-done K` — winner
guard: WINNER only p<0.05 and >=5% lift, else INCONCLUSIVE + views needed.
Repeat only a WINNER. Measured 2026-12-24: see
`benchmarks/RESULTS-2026-12-24-ab-decision.md`.

`signal_calibration.py reels.csv` — CSV `id,age_days,outcome,<signals...>`:
backtests whether each trusted pre-publish signal (hook syllables, fill %,
peer score...) actually predicts the real outcome on our mature (>=14d)
published Reels. Spearman + permutation p + BH q; INSUFFICIENT below 12
mature Reels, PREDICTIVE only q<0.05 and |rho|>=0.40, else UNPROVEN.
Measured 2026-12-25: planted predictive+/-, noise, constant, immature and
small-n cases 4/4 + fail-closed. See
`benchmarks/RESULTS-2026-12-25-signal-calibration.md`.
