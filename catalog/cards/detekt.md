# detekt (Kotlin static analysis) — rank #126 overall

- **ID:** `detekt` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** applications, android, productivity, quality-gates · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Static code analysis for Kotlin: code smells, complexity and style rules via CLI or Gradle plugin, fully local.
- **Official source:** https://github.com/detekt/detekt
- **License:** Apache-2.0 (LICENSE verified 2026-12-23; 7,142 stars) · **Commercial rights:** allowed (Apache-2.0) · **Output rights:** yours
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-23; 7,142 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** JDK; unmeasured here (no Java in this VM)
- **Install:** UNKNOWN - pinned release/Gradle plugin version after audit; never dynamic versions
- **Recommended for:** Kotlin code-quality gate for Android apps before release
- **Avoid when:** auto-fixing production code without review; unpinned plugin versions
- **Known limitations:** 155 open issues at check; rule tuning needed to avoid noise; does not replace Android Lint for Android-specific checks
- **Alternatives:** primary=Android Lint (bundled with Android Gradle Plugin) · secondary=UNKNOWN · offline=itself after pinned download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install / pin previous version; keep existing method untouched.
- **Test results:** Not tested this cycle: no Java in this VM. Next: pinned CLI on a synthetic Kotlin file with known smells, check findings/false positives and runtime. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
