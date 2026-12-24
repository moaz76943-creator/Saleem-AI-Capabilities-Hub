# Androguard (Android APK analysis) — rank #226 overall

- **ID:** `androguard` · **Type:** Tool · **Status:** QUARANTINED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** applications, android · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Python toolkit to inspect APK/DEX: manifest, permissions, classes, strings, disassembly/decompilation and vulnerability scanning. QUARANTINED: v5 in repo is not the PyPI package (4.1.4) and its dependencies are unpinned git URLs - supply-chain risk until pinned/audited releases exist.
- **Official source:** https://github.com/androguard/androguard
- **License:** Apache-2.0 (LICENCE file verified 2026-12-23; 6,513 stars) · **Commercial rights:** allowed (Apache-2.0) once a pinned audited release is used · **Output rights:** yours
- **License layers:** code=Apache-2.0 (LICENCE file verified 2026-12-23; 6,513 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** Python 3.10+; v5 extras need Rust toolchain; unmeasured
- **Install:** DO NOT INSTALL until dependencies are pinned to audited releases with hashes; bare pip name currently fetches old 4.1.4 per upstream README
- **Recommended for:** none until quarantine lifts; then read-only permission/manifest audit of our own APKs
- **Avoid when:** any install while dependencies are unpinned git URLs; analyzing third-party APKs we have no rights to
- **Known limitations:** v5 not on PyPI at check; name installs 4.1.4; unpinned git+ dependencies; reverse-engineering scope wider than our APK QA need
- **Alternatives:** primary=manual APK zip/manifest inspection (current method) · secondary=bundletool (UNDER_REVIEW, AAB side) · offline=manual inspection
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install / pin previous version; keep existing method untouched.
- **Test results:** Not tested: quarantined before any install/run due to unpinned git dependencies and PyPI/repo version mismatch documented upstream. · **Security:** QUARANTINED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-21 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
