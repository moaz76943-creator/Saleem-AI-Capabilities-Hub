# Roborazzi (JVM Android screenshot testing) — rank #198 overall

- **ID:** `roborazzi` · **Type:** Library · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** applications, android, automation, quality-gates · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Screenshot testing for Android on the JVM via Robolectric Native Graphics: capture Compose/View screens in local unit tests, no emulator or device.
- **Official source:** https://github.com/takahirom/roborazzi
- **License:** Apache-2.0 (LICENSE verified 2026-12-23; 1,114 stars) · **Commercial rights:** allowed (Apache-2.0) · **Output rights:** yours
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-23; 1,114 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** JDK + Android Gradle project; CPU/RAM unmeasured here (no Java in this VM)
- **Install:** UNKNOWN - pin version in Gradle version catalog after auditing release; never dynamic versions
- **Recommended for:** visual regression of Android UI (incl. Arabic RTL) without emulator, if Arabic rendering proves correct
- **Avoid when:** as sole proof of on-device appearance; unpinned Gradle dependencies
- **Known limitations:** Robolectric rendering is not a real device (fonts/GPU may differ); Arabic RTL shaping in screenshots unmeasured; Gradle plugin supply chain must be pinned/audited
- **Alternatives:** primary=paparazzi (UNDER_REVIEW, layoutlib-based, no Robolectric) · secondary=maestro (UNDER_REVIEW, real device/emulator flows) · offline=itself after dependency download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install / pin previous version; keep existing method untouched.
- **Test results:** Connector audit 2026-12-26 (README blob ecf8652, no code executed): Robolectric Native Graphics screenshot testing, Paparazzi-incompatible-with-Robolectric gap documented; Apache-2.0. No Java/Gradle in this VM, so render/RAM/Arabic-RTL unmeasured -> EXPERIMENTAL unscored; retest head-to-head vs Paparazzi on an Arabic RTL Compose sample when a JDK/Android project is available. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
