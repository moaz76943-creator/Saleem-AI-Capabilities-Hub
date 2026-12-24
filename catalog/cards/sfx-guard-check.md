# SFX Guard Checker (ours) — rank #38 overall

- **ID:** `sfx-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** sfx-clean, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: حارس مؤثر نظيف قبل المزج — قصّ، ذروة تنافس الصوت، نغمة ممتدة تُقرأ موسيقى، صمت بداية/ذيل، وحجب الصوت عند الموضع
- **Official source:** templates/sfx-clean
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** very light (CPU, 54x96 gray samples)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل مؤثر قبل مزجه تحت الصوت العربي وموضعه
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** اصطناعي فقط؛ السمع البشري حكم أخير على قراءة الموسيقى; wav 16/8-bit فقط
- **Alternatives:** primary=make_sfx.py (generation) + human ear · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-sfx-guard.md: 300 good 0 FP; 7 planted defect types 100/100; masking flagged/passed correctly; ZCR version false-flagged whoosh and was replaced by autocorrelation pitch strength · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/sfx-clean/sfx_guard.py sfx.wav --voice voice.wav --at 1.85 -> JSON pass/defects/metrics (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
