# detekt (Kotlin static analysis) — rank #189 overall

- **ID:** `detekt` · **Type:** Tool · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** applications, android, productivity, quality-gates · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Static code analysis for Kotlin: code smells, complexity and style rules via CLI or Gradle plugin, fully local.
- **Official source:** https://github.com/detekt/detekt
- **License:** Apache-2.0 (LICENSE blob d227837 verified 2026-12-26; 7,152 stars) · **Commercial rights:** allowed (Apache-2.0) · **Output rights:** yours
- **License layers:** code=Apache-2.0 (LICENSE blob d227837 verified 2026-12-26; 7,152 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** JDK; unmeasured here (no Java in this VM)
- **Install:** UNKNOWN - pinned release/Gradle plugin version after audit; never dynamic versions
- **Recommended for:** Kotlin code-quality gate for Android apps before release
- **Avoid when:** auto-fixing production code without review; unpinned plugin versions
- **Known limitations:** 159 open issues at check; rule tuning needed to avoid noise; does not replace Android Lint for Android-specific checks; needs JDK/Gradle - unmeasured here (no Java in VM)
- **Alternatives:** primary=Android Lint (bundled with Android Gradle Plugin) · secondary=UNKNOWN · offline=itself after pinned download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install / pin previous version; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-26-simulation-unreadable-rank.md: connector audit only (7,152 stars, LICENSE Apache-2.0 blob d227837, HEAD d8ea649 2026-12-24), no code executed, no Java in VM. Retest with JDK: pinned CLI/Gradle plugin on synthetic Kotlin with known smells vs Android Lint, findings/false positives/runtime. Excellent tool kept, not removed for non-use. · **Security:** DOCUMENTED - review before install · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
