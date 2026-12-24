# Beat plan + reel-studio narrow test — 2026-12-24 (ready-templates cycle)

Capability served: 4 (meaning change ~2.5s) + 2 (hook <=9 words).
Gap: ready templates existed (Manim/GSAP/HyperFrames) but nothing checked the
beat structure of a plan before production spend.

## templates/ready-templates/beat_plan.py (stdlib, MIT)
Simulation (seed 7, 0.81s): 300 generated good plans -> 0 false positives;
11 planted defect types x100 -> 100/100 detected each (long hook, hook not
question, >4s beat, background-only motion, missing meaning_change, caption
chunk 6 words, <6 image beats, no drawing beats, missing loop question,
total 18s, timing gap). First run showed 4/300 false positives; root cause
was the simulation generator merging a <1.2s tail into a >4s beat — the
validator was right, generator fixed to split the tail, rerun clean.
Limit: structure only; a plan can pass and still be boring/unbeautiful.

## Pending resolved: reel-studio TESTED_NARROW 70 (was UNDER_REVIEW)
Isolated shallow clone (commit 7879102, 2026-12-19, 60MB, deleted after):
Apache-2.0 own code; engine is Remotion (free <=3 people, company license
>=4); setup downloads pinned SHA-256 Windows tools (not run); music features
exist and must stay off. Ran pure stdlib suite with no install:
`node --test tests/text-check.test.mjs` -> 7/7 pass in 0.74s, incl.
tashkeel-insensitive Arabic on-screen-text subset-of-spoken check.
Full render untested; our beat_plan+ffmpeg pipeline stays primary.
Oldest pending audar-tts stays gated on human listening; no removal.
