# Paparazzi (Android screen rendering without device) — rank #192 overall

- **ID:** `paparazzi` · **Type:** Library · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** applications, android, automation, quality-gates · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Cash App library rendering Android screens (Views/Compose) on the JVM via layoutlib for screenshot tests, without a physical device or emulator.
- **Official source:** https://github.com/cashapp/paparazzi
- **License:** Apache-2.0 (LICENSE.txt verified 2026-12-23; 2,657 stars) · **Commercial rights:** allowed (Apache-2.0) · **Output rights:** yours
- **License layers:** code=Apache-2.0 (LICENSE.txt verified 2026-12-23; 2,657 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** JDK + Android Gradle project; layoutlib native libs, CPU/RAM unmeasured here (no Java in this VM)
- **Install:** UNKNOWN - pin version after auditing release; never dynamic versions
- **Recommended for:** fast JVM screenshot regression for Android screens if Arabic rendering proves correct
- **Avoid when:** as sole proof of on-device appearance; projects needing Robolectric/Hilt in same tests
- **Known limitations:** incompatible with Robolectric (per Roborazzi README comparison); layoutlib rendering differs from real devices; Arabic RTL shaping unmeasured
- **Alternatives:** primary=roborazzi (UNDER_REVIEW, Robolectric-based) · secondary=maestro (UNDER_REVIEW, real device/emulator flows) · offline=itself after dependency download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install / pin previous version; keep existing method untouched.
- **Test results:** Not tested this cycle: no Java/Gradle in this VM. Next: same Arabic RTL Compose sample as Roborazzi A/B (shaping, diff, time). · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
