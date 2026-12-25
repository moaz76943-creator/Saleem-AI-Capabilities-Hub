# CAMeL Tools (Arabic NLP suite) — rank #115 overall

- **ID:** `camel-tools` · **Type:** Library · **Status:** TESTED · **Score:** 68
- **Domains:** audio, arabic-voice, reels · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** NYU Abu Dhabi Arabic NLP: morphology, disambiguation, dialect ID, normalization/dediacritization utilities. 607 stars 2026-12-23. Heavy: torch+transformers+sklearn; data packages have separate licenses.
- **Official source:** https://github.com/CAMeL-Lab/camel_tools
- **License:** MIT code (LICENSE verified 2026-12-23, NYU Abu Dhabi); datasets/models separate · **Commercial rights:** code allowed (MIT); each data package/model license must be verified before commercial/app use · **Output rights:** yours (data license may restrict)
- **License layers:** code=MIT code (LICENSE verified 2026-12-23, NYU Abu Dhabi); datasets/models separate · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** heavy Python stack (torch, transformers, pandas, sklearn); CPU unmeasured
- **Install:** UNKNOWN - pinned camel-tools==1.6.0 isolated with TMPDIR on large disk; audit data downloads
- **Recommended for:** offline Arabic script QA experiments
- **Avoid when:** lightweight app embedding; unverified data packages
- **Known limitations:** full install heavy: transformers>=4.44+torch-class deps; use --no-deps for utils only; morphology/disambiguation untested here; data packages licenses separate; import 3.2s even for utils; stdlib gate is faster for tashkeel QA
- **Alternatives:** primary=manual diacritization + human review (current) · secondary=sherpa-onnx diacritization candidate · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-23-tashkeel-gate.md: camel-tools 1.6.0 --no-deps isolated venv 29MB (+regex/emoji/six/docopt/future): dediac_ar exact on vocalized hook, normalize alef/teh-marbuta correct, 1000 dediac 0.085s, RSS 52MB, import 3.2s. Full install NOT done: deps include transformers>=4.44 (overflowed 512MB /tmp tmpfs); morphology analyzer untested (needs cachetools+data packages, separate licenses). Stdlib templates/arabic-voice/tashkeel_gate.py covers the tashkeel check with zero deps and stays primary. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** pip install --no-deps camel-tools regex emoji six docopt future; from camel_tools.utils.dediac import dediac_ar (tested exact 2026-12-23). For script tashkeel QA prefer templates/arabic-voice/tashkeel_gate.py (stdlib).

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
