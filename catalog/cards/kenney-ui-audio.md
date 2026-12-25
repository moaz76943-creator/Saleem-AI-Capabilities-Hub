# Kenney UI Audio — rank #67 overall

- **ID:** `kenney-ui-audio` · **Type:** Dataset · **Status:** TESTED · **Score:** 76
- **Domains:** sfx-clean, audio, arabic-assets · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** 50 مؤثر صوتي واجهة CC0 نظيف بلا موسيقى، تجاري صريح
- **Official source:** https://kenney.nl/assets/ui-audio
- **License:** CC0-1.0 · **Commercial rights:** CC0 commercial allowed, attribution optional · **Output rights:** UNKNOWN
- **License layers:** code=CC0-1.0 · weights=n/a · data=n/a · audio=CC0-1.0 (LICENSE.txt in pack, commercial explicit, credit optional) · fonts=n/a · service=n/a - local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU trivial; 51 short wavs
- **Install:** Download from kenney.nl or mirror Calinou/kenney-ui-audio tarball sha256 917c61ff26e8f4f5d5d51d8a65e33f2f83db9b368e781726345220b15edc1697; verify LICENSE.txt CC0; never commit audio here
- **Recommended for:** 50 مؤثر صوتي واجهة CC0 نظيف بلا موسيقى، تجاري صريح
- **Avoid when:** مؤثرات واجهة قصيرة فقط؛ لا whoosh سينمائي; تحقق License.txt داخل الحزمة قبل الشحن
- **Known limitations:** مؤثرات واجهة قصيرة فقط؛ لا whoosh سينمائي; raw files too hot (peak to 0dBFS) + head silence to 141ms: trim+normalize -12 before placing, measured 2026-12-24; تحقق License.txt داخل الحزمة قبل الشحن
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-24-sfx-stereo-kenney.md: LICENSE.txt CC0 commercial explicit; 51 stereo 44.1kHz wavs, 1/51 pass sfx_guard raw (hot peaks/head silence), 51/51 after trim+normalize -12dBFS · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-24 · **Example:** trim head/tail + normalize peak -12dBFS, then python3 templates/sfx-clean/sfx_guard.py click.wav (مجرّب: 51/51 pass 2026-12-24)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
