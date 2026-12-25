# Shot List Guard (rendered cuts vs plan + durations + flash) — rank #44 overall

- **ID:** `shot-list-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** editing, quality-gates, reels · **Evidence:** TESTED · **Last verified:** 2026-12-25
- **What it solves:** Final-file gate: actual hard cuts (ffmpeg scdet thr=5) vs planned cut times, shot durations vs GOLDEN 1.8-2.5s band, 1-frame flash frames. Plan-level cut_guard cannot see what the render actually did.
- **Official source:** templates/editing
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** light (CPU, 54x96 gray samples + scdet pass)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل ريلز نهائي: القطع الفعلية مقابل الخطة ومدد اللقطات وإطارات الفلاش
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** gradual/dissolve transitions not detected (measured: dissolve MAD 1.1 < in-shot motion 1.7-6.7; neural gradual class noisy on 2.5D); scdet thr=5 may miss cuts between near-identical frames; plan comparison catches missing only if plan supplied
- **Alternatives:** primary=ffmpeg scdet thr=5 raw (no plan/duration/flash logic); PySceneDetect TESTED 82 offline analysis · secondary=cut_guard.py (plan level) + splice_guard.py (audio splice) + transition_guard (black/dip) · offline=manual frame scrub
- **Fallback:** manual waveform scrub at cut points. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-25-shot-list-guard.md: planted 12s cuts exact [2,4,8.5,10], flash@8.0 caught, wrong-plan missing+extra caught; real honey-golden-v2 11 cuts=12 shots, 4 shots >2.5s + 3 <1.8s exposed; modcluster scenecut REJECTED head-to-head same sample (10 events vs scdet exact, gradual halos) · **Security:** REVIEWED · **Next review:** 2027-01-01
- **Last activity:** 2026-12-25 · **Example:** python3 templates/editing/shot_list_guard.py reel.mp4 --plan cuts.json -> JSON pass/defects (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
