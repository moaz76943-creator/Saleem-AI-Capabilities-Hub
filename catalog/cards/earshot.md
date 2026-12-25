# earshot (procedural SFX by description) — rank #156 overall

- **ID:** `earshot` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** sfx-clean, audio · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** مرشح: 922 تصميم مؤثر صوتي يُرندر بالكود CPU-only (whoosh/واجهة/foley) MIT؛ مشروع فتي وثقيل ~350MB ويحتاج تدقيق مصدر التسجيلات قبل أي اعتماد
- **Official source:** https://github.com/Leonxlnx/earshot
- **License:** MIT · **Commercial rights:** MIT code; README: every sound it makes is yours to use (verify LICENSE + recording provenance before commercial reliance) · **Output rights:** yours per README (unverified for learned-from-recording designs)
- **License layers:** code=MIT · weights=UNKNOWN - listen-extra CLAP/AST weights, audit before use · data=public-domain recordings claimed, provenance UNKNOWN per design · audio=output yours per README, unverified · fonts=n/a · service=n/a - local (optional Gemini critique extra excluded)
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CPU; base install ~350MB (numpy/scipy/soundfile/soxr/numba); listen extra downloads ~1.1GB models - excluded until weights licenses audited
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU; scales with resolution/filters
- **Install:** pip install 'earshot @ git+https://github.com/Leonxlnx/earshot@<pinned-commit>' isolated only; PyPI name belongs to another project
- **Recommended for:** candidate whoosh/foley/interface SFX by description, CPU-only, after audit
- **Avoid when:** music loops or tonal designs for Reels; listen extra before weights-license audit; unpinned git install
- **Known limitations:** young project (2026-10-15); star growth is discovery signal only; base install ~350MB; listen extra ~2.2GB on disk; learned-from-recording provenance must be audited per design; catalogue includes music loops - never use for Reels
- **Alternatives:** primary=templates/sfx-clean + kenney-ui-audio · secondary=jsfxr (retro click only) · offline=templates/sfx-clean
- **Fallback:** Keep templates/sfx-clean/Kenney; earshot optional after audit+test. · **Rollback:** Remove isolated npm package; production pipeline unchanged.
- **Test results:** Not tested locally. Documented 2026-12-23 from official repo: MIT, 7,706 stars, created 2026-10-15 (young), 922 designs incl. whoosh/interface/foley, 309 learned from 692 public-domain recordings (provenance audit required), includes 3 music loops (exclude - no music rule), listen models CLAP/AST weights licenses separate. No score before isolated test + provenance/security audit. | 2026-12-25 text audit @613c867: MIT, base deps numpy/scipy/soundfile/soxr/numba; catalogue includes 3 music loops+drums - category whitelist mandatory (no-music rule); code not executed (execution-risk refusal), stays UNDER_REVIEW unscored; uisfx CC0-audio waitlisted in benchmarks/RESULTS-2026-12-25-critique-silent-clip-black.md (cap 59/59). · **Security:** UNDER_REVIEW - young repo, git-install supply chain, pin commit + audit scripts/deps/network before running · **Next review:** 2026-12-30
- **Last activity:** 2026-12-19 · **Example:** UNKNOWN - not tested yet

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
