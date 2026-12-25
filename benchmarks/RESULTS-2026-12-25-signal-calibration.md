# Hook/retention axis — signal calibration gate (2026-12-25)

## Gap
We gate hooks on priors (hook_check syllables/content words, fill %,
peer score) and measure exits per Reel (retention_exit) and A/B winners
(ab_decision), but nothing ever backtests whether a trusted signal
actually predicts a real outcome on OUR published Reels. A prior that
never earns its keep keeps taxing every production cycle.

## External candidates (live search 2026-12-25, duplicate rule)
- AlphaaCode/reels-analyzer (MIT, v0.2.0): ffmpeg-measured signals +
  bring-your-own AI virality score + calibration engine (Spearman
  backtest, permutation p, BH correction, min sample, 14-day maturity).
  Wider than our stack on calibration alone; narrower/heavier overall:
  Next 16 + React + Electron app, score comes from an AI provider
  (conflicts: no self/AI score as gate, 100% free local), calibration
  buried in the app. NOT adopted as app; transferable part (calibration
  math + maturity/min-n fail-closed) adopted as our own stdlib tool.
  Note: cloned copy failed the execution-risk check, so it was read as
  text only and never run/installed — no performance claim about it.
- hsnmzhrr/hook-analyzer: REJECTED with numbers. No LICENSE file in
  repo root (license gate fail). Window is first 60 words / ~15s vs our
  <=9-word / 2s hook; rewards second-person address and "power words"
  (secret/shocking/hack class) that our hook gate treats as generic
  throat-clearing; text-only, no pixels/audio/beats. Narrower than
  hook_check on every axis that matters here. Also read as text only
  (same execution-risk check), never run.
- SIGNAL / instagram-agent-skill forks / short-form-clip-system:
  hook-formula scorers in the youtube-agent-skill family already
  TESTED 76; surface score, no rendered-file or outcome judgement.
  Documented no-add (cap; resolve-before-add).

## Change (ours, MIT, stdlib, 1 file)
`templates/audience-analytics/signal_calibration.py`: CSV
`id,age_days,outcome,<signals...>` -> per signal Spearman rho vs real
outcome, seeded permutation p (2000 reps), BH q across signals.
Fail-closed verdicts: INSUFFICIENT (n<12 mature Reels, age<14d rows
excluded as immature), PREDICTIVE (q<0.05 and |rho|>=0.40, direction
shown), UNPROVEN otherwise (do not gate production on it).

## Head-to-head, same planted sample (24 mature + 6 immature Reels)
Incumbents: retention_exit + ab_decision answer 0/4 calibration
questions (they measure one curve / two variants, never signal->outcome).
New tool 4/4: fill_pct rho +0.992 PREDICTIVE higher=better;
hook_syllables rho -0.957 PREDICTIVE lower=better; noise rho -0.006
UNPROVEN (p 0.981); constant signal UNPROVEN. 6 immature rows that
would flip fill_pct were excluded (24 mature counted). Small-n subset
(8 Reels): all INSUFFICIENT, no claim. Honest near-miss during testing:
one random noise seed correlated rho 0.51 at n=24 and correctly passed
the math — association at small n can still be luck/confounded
(topic, platform, posting time); PREDICTIVE must be re-checked as n
grows, never treated as causation or a virality promise.

Limits: synthetic validation only — real verdicts need >=12 mature
published Reels with platform outcome exports (hook 2s retention /
completion / views), which we do not have yet; until then every signal
honestly reports INSUFFICIENT. Score of retention-exit-analyzer stays
78 (no real-data evidence, no inflation). Next axis: editing/transitions.
