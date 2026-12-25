# SFX Guard Checker (ours) — rank #42 overall

- **ID:** `sfx-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** sfx-clean, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-25
- **What it solves:** قالبنا: حارس مؤثر نظيف قبل المزج — قصّ، ذروة تنافس الصوت، نغمة ممتدة تُقرأ موسيقى، صمت بداية/ذيل، وحجب الصوت عند الموضع
- **Official source:** templates/sfx-clean
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** very light (CPU, 54x96 gray samples)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل مؤثر قبل مزجه تحت الصوت العربي وموضعه
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** اصطناعي فقط؛ السمع البشري حكم أخير على قراءة الموسيقى; PCM wav only (8/16/24/32-bit); mp3/float wav convert first
- **Alternatives:** primary=make_sfx.py (generation) + human ear · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-sfx-guard.md (300 good 0 FP; 7 planted 100/100) + RESULTS-2026-12-24-sfx-stereo-kenney.md (8/16/24/32-bit + stereo anti-phase/one-silent: 60 clean 0 FP, planted detected; real Kenney pack 1/51 raw -> 51/51 trimmed) + RESULTS-2026-12-24-sfx-seeded-takes.md (make_sfx v2: --seed variant takes, swipe/thud added, sha256 manifest; seed0 originals byte-identical, guard 18/18 across seeds 0/1/2) + RESULTS-2026-12-25-sfx-boundary-click.md (boundary-click gate: endpoint within 18dB of peak defect; 61 real files 0 FP, planted mid-waveform trims old PASS 4/4 -> new FAIL 4/4, 5ms-fade repair PASS) · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/sfx-clean/make_sfx.py out/ --seed 1 && python3 templates/sfx-clean/sfx_guard.py out/whoosh.wav --voice voice.wav --at 1.85 -> JSON pass/defects/metrics (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
