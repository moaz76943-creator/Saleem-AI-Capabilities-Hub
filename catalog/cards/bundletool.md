# bundletool (Android App Bundle tool, Google) — rank #203 overall

- **ID:** `bundletool` · **Type:** Tool · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** applications, android · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Google command-line tool to build/inspect Android App Bundles (.aab), generate device-specific APK sets and measure download size before Play upload.
- **Official source:** https://github.com/google/bundletool
- **License:** Apache-2.0 (LICENSE verified 2026-12-23; 4,061 stars) · **Commercial rights:** allowed (Apache-2.0) · **Output rights:** yours
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-23; 4,061 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** JDK (Java jar); unmeasured here (no Java in this VM)
- **Install:** UNKNOWN - pinned release jar with checksum verification only; never unpinned downloads
- **Recommended for:** pre-upload AAB size/inspection and split-APK generation for Android releases
- **Avoid when:** with production signing keys before audit; unpinned jar downloads
- **Known limitations:** needs JDK; signing operations touch keystores - isolate; Play Console remains the authority for final delivery size
- **Alternatives:** primary=manual APK/AAB zip inspection (current method) · secondary=UNKNOWN · offline=itself after pinned download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install / pin previous version; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-26-top-discovery-source-available-gate.md: connector audit only (4,062 stars, LICENSE Apache-2.0 blob d645695, HEAD 586a43a 2025-12-15), no code executed, no Java in VM. Retest with JDK: pinned jar+checksum, get-size/inspect on synthetic .aab vs manual zip listing. Signing/keystore use excluded until audit. · **Security:** DOCUMENTED - review before install · **Next review:** 2026-12-30
- **Last activity:** 2025-12-15 ⏳خاملة (لا تحديث >12 شهراً) · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
