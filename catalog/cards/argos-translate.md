# Argos Translate — rank #191 overall

- **ID:** `argos-translate` · **Type:** Library · **Status:** QUARANTINED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** language-learning, research, productivity, localization · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-22
- **What it solves:** Open-source offline machine translation library (Python, OpenNMT-based); downloadable language-pair models run fully locally.
- **Official source:** https://github.com/argosopentech/argos-translate
- **License:** MIT code (LICENSE verified 2026-12-22; 6,750 stars, updated 2026-12-22); model packages have separate licenses - verify per pair · **Commercial rights:** code allowed (MIT); each model package license must be checked before commercial use · **Output rights:** yours (verify model terms)
- **License layers:** code=MIT code (LICENSE verified 2026-12-22; 6,750 stars, updated 2026-12-22); model packages have separate licenses - verify per pair · weights=per language-pair packages UNKNOWN until verified · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local after model download
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU-only feasible; models ~100MB per pair (verify); heavy deps (verify)
- **Install:** UNKNOWN - audit deps and model licenses before any install; isolated venv only
- **Recommended for:** offline/private translation fallback; bulk dataset translation drafts with human audit
- **Avoid when:** publishing translations without native review; commercial use before model-license check
- **Known limitations:** quality below large cloud MT, esp. Arabic pairs (unverified); model licenses vary; large dependency footprint
- **Alternatives:** primary=LibreTranslate (AGPL-3.0 verified 2026-12-22, 18,110 stars; self-hosted API over Argos models) · secondary=UNKNOWN · offline=itself (fully offline after models)
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** Not tested: heavy deps + per-model license audit pending. Next: isolated install, one de->ar/en pair, quality sample vs current translation route. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
