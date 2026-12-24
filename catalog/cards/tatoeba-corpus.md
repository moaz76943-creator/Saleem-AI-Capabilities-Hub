# Tatoeba Corpus (sentence pairs) — rank #118 overall

- **ID:** `tatoeba-corpus` · **Type:** Dataset · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** language-learning, localization · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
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
- **Test results:** Not tested. Next: download deu+ara subsets, count de-ar pairs, quality sample (dialect/MSA mix, errors). · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** UNKNOWN · **Example:** join sentences + links on IDs for de-ar pairs

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
