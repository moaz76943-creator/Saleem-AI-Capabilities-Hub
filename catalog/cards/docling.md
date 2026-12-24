# Docling (document understanding) — rank #162 overall

- **ID:** `docling` · **Type:** Library · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** productivity, research, language · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-22
- **What it solves:** Parses PDF/DOCX/PPTX/XLSX/HTML/images into structured documents/Markdown/JSON with layout and table understanding; model weights have separate licenses to verify per model.
- **Official source:** https://github.com/docling-project/docling
- **License:** MIT code (LICENSE file verified 2026-12-22; 72,300 stars); bundled/downloaded model weights licensed separately - verify before use · **Commercial rights:** allowed for MIT code; model weights/converted content separate · **Output rights:** yours (packed/converted third-party content keeps its own copyright)
- **License layers:** code=MIT code (LICENSE file verified 2026-12-22; 72,300 stars); bundled/downloaded model weights licensed separately - verify before use · weights=bundled/downloaded model weights separate - verify · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** Python + ML deps; CPU-only possible but unmeasured on 4vCPU/8GB
- **Install:** UNKNOWN - audit deps and model licenses first, pin version+hash, isolated venv, pre-fetch weights from official source only
- **Recommended for:** layout/table-heavy documents for research corpora
- **Avoid when:** simple conversions markitdown handles; unverified model weights
- **Known limitations:** heavy dependencies and model downloads; Arabic OCR/layout quality unmeasured; 2026-12-23 resolved vs bots/motion/skills additions: duplicate/low reels value, reversible
- **Alternatives:** primary=markitdown (lighter) · secondary=trafilatura (web HTML only) · offline=itself after weights are pinned locally
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not tested this cycle (heavy ML deps). Next: isolated install size/RAM/time on synthetic Arabic+English PDF with tables vs markitdown. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
