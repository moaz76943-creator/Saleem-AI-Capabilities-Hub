# Shot Variety Guard (fake/jump cut + reused shot) — rank #44 overall

- **ID:** `shot-variety-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** editing, quality-gates, reels · **Evidence:** TESTED · **Last verified:** 2026-12-25
- **What it solves:** Final-file gate: mid-shot fingerprints (54x96 gray, caption band excluded, brightness/contrast-invariant correlation) — consecutive shots corr>=0.88 = fake/jump cut, non-consecutive corr>=0.92 = reused shot (loop pair exempt). GOLDEN same-anchor stills make near-identical consecutive framing a real risk no prior guard measured.
- **Official source:** templates/editing
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** light (CPU, 54x96 gray samples + scdet pass)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل ريلز نهائي: لا قطع وهمي/قفزي بين لقطتين شبه متطابقتين ولا لقطة معادة
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** mid-shot frame only: a shot that morphs into the next framing mid-shot can pass; corr thresholds calibrated on honey stills + 2 real Reels; recalibrate on more styles; intentional match-cut/before-after same framing will defect — that is the point, human overrides with reason
- **Alternatives:** primary=shot-list-guard-check TESTED 80 (cuts/durations/flash, blind to framing similarity); takecheck TESTED_NARROW 74 (exact segment replay only) · secondary=scene-pulse-check (dead zone) + transition_guard (black/dip) · offline=manual frame scrub
- **Fallback:** manual waveform scrub at cut points. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-25-shot-variety.md: planted defect video old shot_list PASS blind -> new FAIL fake cut corr0.925 + reused corr1.0; brightness-only fake corr1.0 caught (MAD17 would pass MAD-only); good+loop-return PASS; real honey v1/v2 PASS max consecutive corr 0.611/0.504 · **Security:** REVIEWED · **Next review:** 2027-01-01
- **Last activity:** 2026-12-25 · **Example:** python3 templates/editing/shot_variety_guard.py reel.mp4 [--plan cuts.json] -> JSON pass/defects/pairs (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
