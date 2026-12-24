# Deliver Guard (final-file delivery spec) — rank #26 overall

- **ID:** `deliver-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** editing, quality-gates, reels · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Final-file guard: container/codec/pix_fmt/CFR/rotation/HDR-tags/audio-codec/bitrate/faststart delivery spec fails closed before scheduling. Pixel guards never look at the container.
- **Official source:** templates/editing
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** very light (CPU, 54x96 gray samples)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل ريلز نهائي قبل الجدولة: codec/CFR/rotation/HDR/بتريت
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** مواصفة تسليم فقط: لا حكم محتوى/جمال/احتفاظ; عتبة البتريت قاعدة إنتاج لا قياس منصة
- **Alternatives:** primary=video_guard.py (generated clip) + transition/motion guards (pixels) — هذا يفحص الحاوية والمواصفة · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-deliver-guard.md: 16 clean 0 FP; planted yuv444/mpeg4/starved-bitrate/HDR-tags/rotation/low-samplerate/opus/VFR all defect; no-faststart warning only · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** python3 templates/editing/deliver_guard.py reel.mp4 -> JSON pass/defects (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
