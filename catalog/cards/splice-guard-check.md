# Splice Guard (audio click at cuts) — rank #45 overall

- **ID:** `splice-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** editing, quality-gates, reels · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Final-file guard: hard-cut audio clicks (sample jump / slope bend vs local movement) fail closed; level step warns. Pixel/sync/container guards never hear the splice.
- **Official source:** templates/editing
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** light (CPU, mono 48kHz decode)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل ريلز نهائي قبل الجدولة: طقطقة وصلات القص
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** عتبات اصطناعية تُعاير على صوت عربي حقيقي; لا يحكم جمال الانتقال أو معناه
- **Alternatives:** primary=targeted 8ms crossfade at cut (repair); ffmpeg adeclick only isolated single-sample clicks · secondary=cut_guard.py (plan) + av_drift_guard.py (sync) · offline=manual frame scrub
- **Fallback:** manual waveform scrub at cut points. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-splice-guard.md: 11 planted cases 5/5 defects caught, 6/6 clean pass (pop SFX, speech-like); adeclick blanket repair rejected (splice/bend still fail, 8.85% speech samples changed) vs targeted 8ms crossfade PASS · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** python3 templates/editing/splice_guard.py reel.mp4 -> JSON pass/defects (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
