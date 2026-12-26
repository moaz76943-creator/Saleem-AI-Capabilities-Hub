# dotLottie-web — rank #129 overall

- **ID:** `dotlottie-web` · **Type:** Tool · **Status:** TESTED · **Score:** 66
- **Domains:** motion-graphics · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** مشغل Lottie حديث WASM
- **Official source:** https://github.com/LottieFiles/dotlottie-web
- **License:** MIT (npm @lottiefiles/dotlottie-web 0.85.0 verified 2026-12-24) · **Commercial rights:** MIT, commercial use allowed (code); animation assets keep own licenses · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=none · data=animation assets separate per file · audio=none · fonts=embedded in assets, separate · service=none (local WASM)
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** npm install --ignore-scripts @lottiefiles/dotlottie-web@0.85.0 (isolated, pin version)
- **Recommended for:** إطار HTML/CSS+GSAP إلى MP4 حتمي للوكلاء، Apache-2.0 بلا رسوم رندر، قوالب جاهزة
- **Avoid when:** يحتاج Node 22+ وChrome headless؛ كلفة CPU غير مقاسة عندنا; قوالب/نماذج Pro مدفوعة خارج الاستخدام؛ الأساسي فقط
- **Known limitations:** مشغل متصفح/WASM: الاستيراد مختبر، الرندر على canvas غير مختبر بعد; 6.7MB حزمة — أثقل من lottie-web المختبر 80؛ لا اعتماد قبل رندر حقيقي مقاس; أصول Lottie نفسها بتراخيصها الخاصة، لا يغطيها MIT المشغل
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** isolated npm 0.85.0 --ignore-scripts, 0 dependencies, 6.7MB (removed after test): ESM import OK in Node, exports DotLottie/DotLottieWorker/isWasmSimdSupported, SIMD supported=true; canvas rendering NOT tested (browser-only) - narrow verdict · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** node -e "import('@lottiefiles/dotlottie-web').then(m=>console.log(Object.keys(m), m.isWasmSimdSupported()))" -> [DotLottie, DotLottieWorker, isWasmSimdSupported] true (2026-12-24)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
