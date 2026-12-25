# GL Transitions — rank #83 overall

- **ID:** `gl-transitions` · **Type:** Library · **Status:** TESTED · **Score:** 75
- **Domains:** transitions, editing, reels, animation, simulation, viral-reels-makers · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** مكتبة 100+ انتقال GLSL مفتوح بين صورتين/مشهدين، MIT مع ترخيص كل ملف
- **Official source:** https://github.com/gl-transitions/gl-transitions
- **License:** MIT (per-transition header; two BSD) · **Commercial rights:** MIT commercial allowed; per-file header governs · **Output rights:** UNKNOWN
- **License layers:** code=MIT (per-transition header; two BSD) · weights=n/a · data=n/a · audio=n/a · fonts=n/a · service=n/a - local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** npm install gl-transitions (isolated, pin version)
- **Recommended for:** مكتبة 100+ انتقال GLSL مفتوح بين صورتين/مشهدين، MIT مع ترخيص كل ملف
- **Avoid when:** يحتاج مضيف WebGL (SwiftShader headless مثبت 2026-12-25)؛ ترخيص كل انتقال بملفه; Morph حواف ملوّنة وCrossZoom قفزة 36.6x على عينة اصطناعية؛ xfade أنعم للوصل السلس; انتقال أسلوبي قصير فقط ≤0.4ث، أبداً بديلاً عن حركة حقيقية
- **Known limitations:** يحتاج مضيف WebGL (SwiftShader headless مثبت 2026-12-25)؛ ترخيص كل انتقال بملفه; Morph حواف ملوّنة وCrossZoom قفزة 36.6x على عينة اصطناعية؛ xfade أنعم للوصل السلس; انتقال أسلوبي قصير فقط ≤0.4ث، أبداً بديلاً عن حركة حقيقية
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** TESTED 2026-12-23: npm isolated install 77s, 501 transitions all GLSL. RENDER-MEASURED 2026-12-25 (benchmarks/RESULTS-2026-12-25-gl-transitions-render.md): headless Chrome SwiftShader, 540x960 0.4s transition same sample vs xfade/minterpolate: Morph spike 9.3x + color fringing, CrossZoom 36.6x blur rush, xfade fade 7.0x/1.3s/zero-install stays seamless default; endpoints exact; 30MB npm; traps: GLSL declares own param uniforms (redeclare=white frames), screenshot strip cap ~8192px. Score 76->75. · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-25 · **Example:** npm install gl-transitions (isolated, pin version)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
