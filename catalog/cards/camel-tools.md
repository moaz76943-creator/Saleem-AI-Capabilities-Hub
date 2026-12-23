# CAMeL Tools (Arabic NLP suite) — rank #104 overall

- **ID:** `camel-tools` · **Type:** Library · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** audio, arabic-voice, reels · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** NYU Abu Dhabi Arabic NLP: morphology, disambiguation, dialect ID, normalization/dediacritization utilities. 607 stars 2026-12-23. Heavy: torch+transformers+sklearn; data packages have separate licenses.
- **Official source:** https://github.com/CAMeL-Lab/camel_tools
- **License:** MIT code (LICENSE verified 2026-12-23, NYU Abu Dhabi); datasets/models separate · **Commercial rights:** code allowed (MIT); each data package/model license must be verified before commercial/app use · **Output rights:** yours (data license may restrict)
- **License layers:** code=MIT code (LICENSE verified 2026-12-23, NYU Abu Dhabi); datasets/models separate · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** heavy Python stack (torch, transformers, pandas, sklearn); CPU unmeasured
- **Install:** UNKNOWN - pinned camel-tools==1.6.0 isolated with TMPDIR on large disk; audit data downloads
- **Recommended for:** offline Arabic script QA experiments
- **Avoid when:** lightweight app embedding; unverified data packages
- **Known limitations:** install failed here: /tmp 512MB tmpfs too small for deps (environment limit, not proven defect); data licenses separate
- **Alternatives:** primary=manual diacritization + human review (current) · secondary=sherpa-onnx diacritization candidate · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** NOT TESTED 2026-12-23: isolated install attempt failed on /tmp space (512MB tmpfs) before import; no score, no quality claim. Next: TMPDIR on home disk, dediac/normalize on diacritized sample, measure venv size/time. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** Arabic normalization, dediacritization, morphological analysis for script QA

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
