# Pandoc (document converter) — rank #73 overall

- **ID:** `pandoc` · **Type:** Tool · **Status:** TESTED · **Score:** 74
- **Domains:** productivity, research, localization · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Universal document converter: Markdown<->HTML/DOCX/PDF(via LaTeX)/EPUB/ODT etc. 47,353 stars 2026-12-23.
- **Official source:** https://github.com/jgm/pandoc
- **License:** GPL-2.0-or-later (COPYING.md verified 2026-12-23) · **Commercial rights:** GPL tool: running it to convert your documents is fine; do not bundle modified pandoc into a sold app without GPL compliance · **Output rights:** Converted documents are yours
- **License layers:** code=GPL-2.0-or-later (COPYING.md verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (static binary) · **Hardware:** light; PDF via LaTeX heavy if used
- **Install:** isolated venv pypandoc-binary (170MB, deleted after test); pin version, audit Lua filters
- **Recommended for:** report format conversion; client deliverables from Markdown
- **Avoid when:** un-audited third-party Lua filters; bundling into sold app
- **Known limitations:** GPL-2.0-or-later: external tool only, never bundle in sold app; Arabic RTL DOCX/PDF shaping unmeasured; PDF needs LaTeX stack
- **Alternatives:** primary=markitdown/docling (registered) for intake · secondary=manual conversion · offline=itself (offline)
- **Fallback:** Keep current document workflow. · **Rollback:** Delete binary; documents unaffected.
- **Test results:** benchmarks/RESULTS-2026-12-24-model-guard.md: Arabic MD->HTML/plain/LaTeX preserved, 0.018-0.041s each · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** Markdown reports to DOCX/EPUB/HTML for clients; docx intake to Markdown for agents

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
