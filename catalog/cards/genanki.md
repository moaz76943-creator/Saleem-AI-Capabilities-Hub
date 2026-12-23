# genanki — rank #101 overall

- **ID:** `genanki` · **Type:** Library · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** language-learning, applications · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Python library generating Anki .apkg decks programmatically from structured vocabulary data.
- **Official source:** https://github.com/kerrickstaley/genanki
- **License:** MIT (setup.py license field verified 2026-12-23; 2,845 stars, updated 2026-12-21) · **Commercial rights:** MIT allows commercial use · **Output rights:** Decks are user content
- **License layers:** code=MIT (setup.py license field verified 2026-12-23; 2,845 stars, updated 2026-12-21) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local library, no service limits
- **Platforms:** Linux, Python 3 · **Hardware:** CPU trivial
- **Install:** pip install genanki==0.13.1 in isolated venv (tested)
- **Recommended for:** export vocabulary datasets as Anki decks; shareable German/Arabic starter decks
- **Avoid when:** as a scheduler or learner app itself
- **Known limitations:** deck generation only, no scheduling (py-fsrs covers that); stable model/deck IDs must be managed by caller
- **Alternatives:** primary=py-fsrs based custom repetition · secondary=manual Anki import (TSV) · offline=TSV import
- **Fallback:** Keep current method (py-fsrs custom repetition / wiktextract data); remove installed copy to roll back. · **Rollback:** Remove isolated install / pin previous version; library never auto-updates production.
- **Test results:** TESTED 2026-12-23 isolated venv: genanki 0.13.1 generated valid .apkg (collection.anki2+media) from 1 synthetic German/Arabic note. Not yet tested: media/audio fields, large decks, Anki import on device. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** UNKNOWN · **Example:** Model+Deck+Note -> Package.write_to_file(apkg)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
