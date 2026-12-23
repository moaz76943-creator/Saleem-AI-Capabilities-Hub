# wordfreq — rank #121 overall

- **ID:** `wordfreq` · **Type:** Library · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** language-learning, research, localization · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Word frequency database for many languages (incl. German/Arabic) for ranking vocabulary by usefulness.
- **Official source:** https://github.com/rspeer/wordfreq
- **License:** Code Apache-2.0 (LICENSE.txt verified); data CC BY-SA 4.0 (NOTICE.md verified 2026-12-23; 1,789 stars) · **Commercial rights:** Code Apache-2.0; DATA is CC BY-SA 4.0 share-alike: shipping data inside a commercial app triggers share-alike on the data - legal review before in-app bundling; internal ranking use is fine with attribution · **Output rights:** Derived rankings carry CC BY-SA obligations if redistributed
- **License layers:** code=Code Apache-2.0 (LICENSE.txt verified); data CC BY-SA 4.0 (NOTICE.md verified 2026-12-23; 1,789 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local data files
- **Platforms:** Linux, Python 3 · **Hardware:** CPU trivial, data files tens of MB
- **Install:** UNKNOWN - not installed yet; pin version + audit data files first
- **Recommended for:** rank German vocabulary by frequency for repetition order; filter rare words from datasets
- **Avoid when:** bundling data in a shipped app without share-alike review
- **Known limitations:** CC BY-SA data share-alike; frequency sources mixed (books/subtitles/web) - register bias for learner vocab; maintenance slowing (2022 copyright)
- **Alternatives:** primary=wiktextract/Wiktionary data · secondary=SUBTLEX-DE direct (license check needed) · offline=UNKNOWN
- **Fallback:** Keep current method (py-fsrs custom repetition / wiktextract data); remove installed copy to roll back. · **Rollback:** Remove isolated install / pin previous version; library never auto-updates production.
- **Test results:** Not tested. Next: isolated install, German top-1000 sanity vs CEFR lists, Arabic coverage check. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** UNKNOWN · **Example:** word_frequency(word, lang) / top_n_list(lang, n)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
