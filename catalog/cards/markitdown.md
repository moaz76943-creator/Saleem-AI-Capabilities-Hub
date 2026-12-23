# MarkItDown (documents to Markdown) — rank #98 overall

- **ID:** `markitdown` · **Type:** Library · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** productivity, research, language · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-22
- **What it solves:** Microsoft Python tool converting PDF/Office/HTML/images/audio and more to Markdown for LLM pipelines; optional LLM image descriptions excluded (paid/API).
- **Official source:** https://github.com/microsoft/markitdown
- **License:** MIT (LICENSE file verified 2026-12-22; 203,676 stars) · **Commercial rights:** allowed (MIT); converted content copyright separate · **Output rights:** yours (packed/converted third-party content keeps its own copyright)
- **License layers:** code=MIT (LICENSE file verified 2026-12-22; 203,676 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** Python; CPU-only; unmeasured (extras vary)
- **Install:** UNKNOWN - audit extras/deps first, pin version+hash, isolated venv, core install only (no llm extras)
- **Recommended for:** feeding office documents into research/language pipelines as Markdown
- **Avoid when:** scanned/Arabic documents before fidelity test; LLM-description extras (API cost)
- **Known limitations:** conversion fidelity varies; Arabic RTL unmeasured; optional extras pull heavy/paid-adjacent deps - core only
- **Alternatives:** primary=docling (heavier, layout-aware) · secondary=pandoc (markup-to-markup) · offline=itself on local files (core, offline)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not tested this cycle. Next: isolated core install, convert synthetic DOCX/PDF/HTML with Arabic text, check RTL/table fidelity vs current document tools. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
