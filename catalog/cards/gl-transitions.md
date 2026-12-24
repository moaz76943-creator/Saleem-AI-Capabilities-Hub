# GL Transitions — rank #55 overall

- **ID:** `gl-transitions` · **Type:** Library · **Status:** TESTED · **Score:** 76
- **Domains:** transitions, editing, reels, animation, simulation, viral-reels-makers · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** مكتبة 100+ انتقال GLSL مفتوح بين صورتين/مشهدين، MIT مع ترخيص كل ملف
- **Official source:** https://github.com/gl-transitions/gl-transitions
- **License:** MIT (per-transition header; two BSD) · **Commercial rights:** MIT commercial allowed; per-file header governs · **Output rights:** UNKNOWN
- **License layers:** code=MIT (per-transition header; two BSD) · weights=n/a · data=n/a · audio=n/a · fonts=n/a · service=n/a - local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** npm install gl-transitions (isolated, pin version)
- **Recommended for:** مكتبة 100+ انتقال GLSL مفتوح بين صورتين/مشهدين، MIT مع ترخيص كل ملف
- **Avoid when:** يحتاج مضيف WebGL/رندر؛ تحقق ترخيص كل انتقال بملفه; غير مختبر عندنا CPU بعد
- **Known limitations:** يحتاج مضيف WebGL/رندر؛ تحقق ترخيص كل انتقال بملفه; غير مختبر عندنا CPU بعد
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** TESTED 2026-12-23: npm isolated install 77s, package exposes 501 transitions all with GLSL. Render host/WebGL not yet measured; per-file license check mandatory. · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** npm install gl-transitions (isolated, pin version)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
