# Maker gate caption/caps hard fails + Concat audit (2026-12-25, viral-reels-makers cycle)

Capability served: (2) hook/caption understood instantly + (5) measured
repair. Question: what do I need for a million-view Reel? A maker
whose output cannot pass with a merged burned caption — the exact
defect class critique learned to OCR this morning (10:26 cycle).

## Gap measured before fix
`templates/viral-reels-makers/maker_gate.py` echoed critique defects
only as repairs and never read `score_caps`; its CLI also had no way
to request the caption OCR check. Planted verdict dicts (28s vertical,
otherwise PASS): merged-caption defect (`honeynever spoils`) returned
**PASS**, hard score cap 20 (freeze from 0s) returned **PASS** — 2/2
blind, clean control PASS.

## Fix + after
Gate now hard-REJECTs any critique defect and any score cap;
`--proxy` exempts only the `duration<25s` defect critique always adds
for samples (the gate already waives duration there). CLI passes
`--expect-caption/--caption-at/--tessdata` through to critique.
After: caption-defect REJECT, capped REJECT, clean PASS, proxy-duration
PASS / production-duration REJECT — 0 false fire. Regression locked in
`tests/test_skills.py::MakerGate`. Limit: planted dicts, not a real
maker render; caption OCR itself was measured in the 10:26 cycle.

## Pending resolved before any addition: concat-editor -> EXPERIMENTAL
No code executed. GitHub connector audit 2026-12-25 @5e99d5e:
jub0t/Concat, Rust GUI editor, 29,641 stars, pushed 2026-12-25, wgpu
GPU playback/export path (latest commit is GPU cut-playback perf),
sign-in tests in tree, `voice-cloning` topic (excluded by owner
rules). AGPL-3.0 = external tool only, never embed. Headless CPU
export of 1080x1920 is unmeasured in our environment, so EXPERIMENTAL
unscored — not deleted (excellent tools are not removed for non-use),
not a recommendation; ffmpeg TESTED 90 stays the primary maker path.
Re-review only with an isolated pinned headless export test on the
unified sample judged through maker_gate. UNDER_REVIEW 55 -> 54,
cap 55 -> 54.

## Live search
`github_stars --domain viral-reels-makers` top 15: MoneyPrinterTurbo /
HyperFrames / OpenMontage / video-shotcraft / rea-video / Wan
registered; hypit + LivePortrait + Duix-Avatar + waoowaoo NOASSERTION
(face/avatar cloning, documented-rejected class); Pixelle-Video /
OpenMotion documented no-add; Toonflow/brag/OpenCreator not serving
the five capabilities better than registered makers (paid-model /
launch-video / dubbing funnels). No addition. `daily_top_tools`
2026-12-25: nothing exceptional (documented_no_add=4).
