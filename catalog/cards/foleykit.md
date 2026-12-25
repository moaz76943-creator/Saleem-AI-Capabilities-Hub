# foleykit (rudqlsdla) — rank #67 overall

- **ID:** `foleykit` · **Type:** Asset Library · **Status:** TESTED · **Score:** 77
- **Domains:** sfx-clean, reels, audio · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** 1000 مؤثر CC0 مولّد بالكود (props/nature/trailer/ui) مع onset/peak/end وLUFS لكل صوت؛ مختبر انتقائياً 7 ملفات
- **Official source:** https://github.com/rudqlsdla/foleykit
- **License:** MIT (code) / CC0-1.0 (rendered sounds) · **Commercial rights:** CC0 rendered sounds, commercial allowed, no attribution; code MIT · **Output rights:** CC0
- **License layers:** code=MIT · weights=n/a · data=CC0-1.0 · audio=CC0-1.0 · fonts=n/a · service=n/a-local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** site audio mp3 lossy; WAV via render/export code (untested); selective download only
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU trivial; short wavs
- **Install:** Selective mp3 from official site catalog.json + decode, or render CLI after code audit; never commit audio here
- **Recommended for:** props material drops/bounces + nature one-shots انتقائياً بعد قصّ وتطبيع وحارس
- **Avoid when:** ui success/notification, game magic, mecha alarms, animal calls; any file failing sfx_guard after repair
- **Known limitations:** raw peaks -1.43..-3.12dBFS (LUFS -16 norm): trim+normalize -12 mandatory; site audio lossy mp3; no sha256 manifest; bounce/land/bubble pitch 0.73-0.88 tonal-ish: human ear final; ui success/notification + game magic + animal calls excluded (music/red-line risk); young repo, render CLI untested
- **Alternatives:** primary=sfx-kit · secondary=kenney-ui-audio · offline=templates/sfx-clean make_sfx.py
- **Fallback:** sfx-kit preferred; foleykit selective for props/nature phenomenon sounds sfx-kit lacks. · **Rollback:** Delete downloaded files; pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-25-foleykit-sfx.md: 7 selective, guard 1/7 raw (peaks -1.43..-3.12) vs sfx-kit 6/7, 7/7 after repair; catalog peak error 1-5ms 7/7 · **Security:** REVIEWED narrow: static catalog+mp3 only, no code executed in test · **Next review:** 2027-01-01
- **Last activity:** 2026-12-23 · **Example:** trim to end+0.05 cap 0.75s + peak-normalize -12dBFS, sfx_guard.py, place at cut-peak

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
