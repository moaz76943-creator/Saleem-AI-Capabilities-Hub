# Tatoeba Corpus (sentence pairs) — rank #105 overall

- **ID:** `tatoeba-corpus` · **Type:** Dataset · **Status:** TESTED · **Score:** 74
- **Domains:** language-learning, localization · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Community example sentences with translations (German/Arabic pairs available), weekly downloadable exports.
- **Official source:** https://tatoeba.org/en/downloads
- **License:** Sentences CC BY 2.0 FR (official downloads page verified 2026-12-23), subset CC0; AUDIO licenses vary per contributor - excluded unless individually verified · **Commercial rights:** CC BY allows commercial use with attribution; CC0 subset unrestricted · **Output rights:** Attribution required for CC BY sentences
- **License layers:** code=Sentences CC BY 2.0 FR (official downloads page verified 2026-12-23), subset CC0; AUDIO licenses vary per contributor - excluded unless individually verified · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** weekly export files, large; filter by language pair locally
- **Platforms:** any (TSV) · **Hardware:** disk for exports; stream-filter
- **Install:** download sentences/links exports from official page, filter deu/ara locally
- **Recommended for:** example sentences for German vocabulary cards; sentence-mining datasets with attribution
- **Avoid when:** audio without per-file license check; unfiltered bulk import into learner app
- **Known limitations:** community quality varies, some unnatural translations; Arabic may mix MSA/dialects; attribution bookkeeping per sentence
- **Alternatives:** primary=wiktextract example sentences · secondary=OPUS corpora (per-corpus license check) · offline=CC0 subset
- **Fallback:** Keep current method (py-fsrs custom repetition / wiktextract data); remove installed copy to roll back. · **Rollback:** Remove isolated install / pin previous version; library never auto-updates production.
- **Test results:** 2026-12-24 official per-language exports (ara 69,020 sentences 757KB, deu 789,831 12MB, deu-ara links 19KB, deleted after test): 3,063 de-ara pairs joined, 2,830 unique German / 2,857 unique Arabic, median German 5 words, 2,735 pairs <=8 words, Arabic-script 99.97%, 0 exact duplicate pairs. Sample pairs natural MSA. Attribution bookkeeping per CC BY sentence still required; quality varies, native review not done. · **Security:** REVIEWED · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** Download per_language deu/ara sentences + deu-ara_links TSV.bz2 from downloads.tatoeba.org, join on IDs, keep <=8-word German pairs with attribution.

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
