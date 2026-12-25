# mo.js — rank #117 overall

- **ID:** `mojs` · **Type:** Programming Library · **Status:** TESTED · **Score:** 68
- **Domains:** motion-graphics, animation, reels · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** حقيبة موشن غرافيك للويب: أشكال وانفجارات حركة خفيفة
- **Official source:** https://github.com/mojs/mojs
- **License:** MIT (19,011 stars verified 2026-12-23) · **Commercial rights:** allowed (MIT code); model/provider terms separate · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=UNKNOWN
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** npm i @mojs/core (isolated, pin version)
- **Recommended for:** عناصر حركة داخل HyperFrames
- **Avoid when:** متصفح فقط
- **Known limitations:** متصفح فقط، يفشل Node headless; آخر دفع 2026-07-30
- **Alternatives:** primary=GSAP · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Isolated 2026-12-23: npm @mojs/core install 5.6s/1.3MB, but Node require fails (self undefined, browser-only). Needs browser/HyperFrames host; headless render untested. · **Security:** Source documented 2026-12-23; audit skill scripts/deps before any install; least privilege. · **Next review:** 2026-12-29
- **Last activity:** 2026-07-30 · **Example:** npm i @mojs/core (browser host only)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
