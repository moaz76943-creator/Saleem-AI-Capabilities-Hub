# LanguageTool (open-source core) — rank #154 overall

- **ID:** `languagetool` · **Type:** Application · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** language-learning, productivity, localization · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Open-source grammar/style checker for 25+ languages incl. German and Arabic; self-hostable server or standalone.
- **Official source:** https://github.com/languagetool-org/languagetool
- **License:** LGPL 2.1 or later for core (README verified 2026-12-23; 15,388 stars, updated 2026-12-22). Premium/cloud features are paid and excluded. · **Commercial rights:** LGPL: use as separate service/library with LGPL obligations; do not bundle modified core into closed app without compliance review · **Output rights:** Corrections are user content
- **License layers:** code=LGPL 2.1 or later for core (README verified 2026-12-23; 15,388 stars, updated 2026-12-22). Premium/cloud features are paid and excluded. · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted; public API has rate limits and is not for production reliance
- **Platforms:** Linux, Java · **Hardware:** JVM, RAM ~1GB+ (verify per language modules)
- **Install:** UNKNOWN - no Java in this environment; standalone zip pinned + checksum only
- **Recommended for:** check German example sentences in datasets before publishing; learner writing feedback in a self-hosted tool
- **Avoid when:** cloud premium API (paid); embedding in shipped app without LGPL review
- **Known limitations:** heavy JVM footprint vs phone use; best German rules partly in premium offering - core coverage must be measured; LGPL compliance if embedded
- **Alternatives:** primary=manual/native review · secondary=hunspell dictionaries (spell only) · offline=standalone mode
- **Fallback:** Keep current method (py-fsrs custom repetition / wiktextract data); remove installed copy to roll back. · **Rollback:** Remove isolated install / pin previous version; library never auto-updates production.
- **Test results:** Not tested (no Java here). Next: isolated JVM, German case/article error sample, RAM/latency measure. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** UNKNOWN · **Example:** POST /v2/check with language=de-DE

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
