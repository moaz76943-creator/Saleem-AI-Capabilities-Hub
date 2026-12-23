# py-fsrs (FSRS scheduler) — rank #10 overall

- **ID:** `py-fsrs` · **Type:** Library · **Status:** TESTED · **Score:** 85
- **Domains:** language-learning, productivity, applications · **Evidence:** TESTED · **Last verified:** 2026-12-22
- **What it solves:** Python implementation of FSRS (Free Spaced Repetition Scheduler): schedules flashcard reviews from stability/difficulty memory model; same algorithm family Anki adopted.
- **Official source:** https://github.com/open-spaced-repetition/py-fsrs
- **License:** MIT (LICENSE file verified 2026-12-22; 550 stars, repo updated 2026-12-20) · **Commercial rights:** allowed (MIT) · **Output rights:** yours
- **License layers:** code=MIT (LICENSE file verified 2026-12-22; 550 stars, repo updated 2026-12-20) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS, Android (via port/embedding - verify) · **Hardware:** CPU-only, tiny (16MB venv incl. Python deps)
- **Install:** pip install fsrs==6.3.4 in isolated venv (tested); pin version + hash for production
- **Recommended for:** adaptive repetition scheduling for language apps/datasets; replacing fixed-interval repetition after A/B test
- **Avoid when:** claiming learning gains without measured retention A/B
- **Known limitations:** default parameters not personalized without review-history optimizer; Python only - Android needs port (fsrs-rs / Kotlin ports exist, unverified here); schedules reviews only; no content/TTS/UI
- **Alternatives:** primary=fsrs4anki / Anki built-in FSRS (same algorithm, app-bound) · secondary=SM-2 style fixed intervals (simpler, less adaptive) · offline=itself (fully offline)
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** 2026-12-22 isolated venv: fsrs 6.3.4 installed and run. Sequence Good,Good,Again,Good,Easy,Good gave intervals 0.007d,2d,0.007d,1d,4d,10d (Again correctly resets, Easy extends); stability 11.821, difficulty 6.479. 10k fresh-card reviews in 24.2s (~2.4ms each). No A/B against current in-app repetition yet, hence TESTED not APPROVED. · **Security:** SECURITY_REVIEWED (small pure-Python scheduler; still pin version) · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** from fsrs import Scheduler,Card,Rating; Scheduler().review_card(Card(),Rating.Good) (مجرّب venv معزول 2026-12-22)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
