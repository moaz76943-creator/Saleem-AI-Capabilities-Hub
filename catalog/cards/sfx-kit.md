# SFX Kit (wyzowl) — rank #65 overall

- **ID:** `sfx-kit` · **Type:** Asset Library · **Status:** TESTED · **Score:** 78
- **Domains:** sfx-clean, reels, audio · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** 320 مؤثر CC0 أصلي مولّد بالكود (whoosh/pop/foley/shape-changes) مع sync/level/sha256 لكل ملف؛ مختبر انتقائياً 7 ملفات
- **Official source:** https://github.com/wyzowl/sfx-kit
- **License:** CC0-1.0 · **Commercial rights:** CC0 commercial allowed, no attribution · **Output rights:** CC0
- **License layers:** code=n/a · weights=n/a · data=CC0-1.0 · audio=CC0-1.0 · fonts=n/a · service=n/a-local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** 67MB total; selective download only; 48kHz/24-bit WAV
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU trivial; short wavs
- **Install:** Selective raw download of needed category files + sounds.json; verify sha256 per file; never whole-repo into production; never commit audio here
- **Recommended for:** whooshes/pops/swishes/foley/shape-changes انتقائياً بعد تطبيع وحارس لكل ملف; مؤثرات ظواهر (مطّ/نفخ/ورق/فقاعة) لا يملكها make_sfx
- **Avoid when:** tones/logo-stings/celebration/notifications/shimmers (تُقرأ موسيقى); أي ملف لم يجتز sfx_guard بعد التطبيع
- **Known limitations:** raw peaks -7.6..-18dBFS: peak-normalize -12 mandatory before placing; sync.at semantics split by category (whoosh=peak, transform/foley=start): blind placement misplaces up to ~0.48s; tones/logo-stings/celebration/notifications/shimmers tuned pentatonic = music risk, excluded; pops/stretch pitch_strength 0.70-0.87 tonal-ish: human ear final judge; young repo v1.0.0 single release
- **Alternatives:** primary=sfx-guard-check · secondary=kenney-ui-audio · offline=templates/sfx-clean make_sfx.py
- **Fallback:** Keep make_sfx.py seeded takes primary for transitions; sfx-kit selective for phenomenon sounds (stretch/inflate/paper/bubble) we lack. · **Rollback:** Delete downloaded files; pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-25-sfx-kit.md: 7 selective files, sha256 7/7 vs sounds.json, sfx_guard 6/7 raw (inflate 0.89s fail), 7/7 after normalize -12 + cap; whoosh sync.at=peak accurate, transform sync.at=start (peak +0.26-0.48s trap) · **Security:** REVIEWED: static CC0 audio only, sha256 verified, no code executed in test · **Next review:** 2026-12-31
- **Last activity:** 2026-10-20 · **Example:** peak-normalize -12dBFS + cap 0.75s, then python3 templates/sfx-clean/sfx_guard.py file.wav; peak-align whoosh/pop at moment-sync.at, start-align transforms/foley

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
