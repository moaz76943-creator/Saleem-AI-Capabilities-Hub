# A/B decision guard + espeak-ng — 2026-12-24 (audience-analytics, capability 5)

Gap: retention_exit.py crowned an A/B winner by mean retention with no
sample size; at ~1 view that repeats noise. `templates/audience-analytics/ab_decision.py`
(stdlib, MIT ours): Wilson CI + two-proportion z-test; WINNER only p<0.05
and >=5% relative lift, else INCONCLUSIVE + views/variant needed (80% power).

Simulation (seed 7, 2000 trials/scenario): null 30% vs 30% false-winner
5.6% (n=100), 5.0% (n=1000) — equals alpha, stated not hidden. Real
30%->36%: power 81.6% at n=1000/variant, 24.3% at n=200. Tiny 3-vs-4
views (33% vs 75%) correctly INCONCLUSIVE. Limit: binary outcome only;
platform distribution bias not modeled; synthetic, not viewer proof.

Pending resolved: espeak-ng TESTED_NARROW 62 — isolated espeakng-loader
0.2.4 wheel, Arabic IPA via ctypes, instant. Diacritized text mostly
honored; shadda+vowel dropped after sun-letter ال (الشَّمْسُ -> ʔaʃʃmsu);
undiacritized loses vowels. Pronunciation-QA flag only, GPL external only.
Pending 67 -> 66. Registry 257.

Discovery: github_stars audience-analytics top = PostHog (NOASSERTION),
umami (registered DEPRECATED), plausible/matomo/rybbit (AGPL server),
goaccess (MIT log analyzer, no server logs here) — waitlist only, no add.
