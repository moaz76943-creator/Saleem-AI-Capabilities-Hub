# SFX Kit (wyzowl) — candidate

- **ID:** `sfx-kit` · **Type:** Asset Library · **Status:** UNDER_REVIEW · **Score:** unscored (audio not tested yet - no invented score)
- **Domains:** sfx-clean, reels, audio · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** 320 مؤثر CC0 أصلي مولّد بالكود (whoosh/pop/interface/impact) مع بيانات مزامنة ومستوى وحجب صوت لكل ملف
- **Official source:** https://github.com/wyzowl/sfx-kit
- **License:** CC0-1.0 (verified in repo LICENSE 2026-12-24) · **Commercial rights:** CC0 commercial allowed, no attribution · **Output rights:** CC0
- **License layers:** code=n/a · weights=n/a · data=CC0-1.0 · audio=CC0-1.0 · fonts=n/a · service=n/a - local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** 67MB sounds, 48kHz/24-bit WAV; tuned categories C-major pentatonic
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU only
- **Install:** selective download of needed categories only; never whole-repo into production
- **Recommended for:** whooshes/pops/interface/swishes بعد اختبار صوتي وsfx_guard لكل ملف؛ بيانات sync.at/under_voiceover_db جاهزة للمزج تحت الصوت العربي
- **Avoid when:** tones/logo-stings/celebration/notifications المضبوطة نغمياً (تُقرأ موسيقى — ممنوع عندنا)؛ أي ملف لم يجتز sfx_guard
- **Known limitations:** repo فتي v1.0.0 (2026-10-20)؛ الصوت غير مختبر عندنا — النسخة المستنسخة فشلت فحص مخاطر التنفيذ فلم يُعالج أي ملف
- **Alternatives:** primary=sonniss-gdc-sfx TESTED 74 · secondary=templates/sfx-clean make_sfx.py · offline=make_sfx.py
- **Fallback:** Keep make_sfx.py + Sonniss selective; candidate is optional. · **Rollback:** Delete downloaded files; pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-24-sfx-sync.md (license/metadata verified by reading; audio test pending Saleem approval) · **Security:** REVIEWED narrow: text/metadata read only, audio unprocessed · **Next review:** 2026-12-31
- **Last activity:** 2026-10-20 · **Example:** place at moment - sync.at from sounds.json, then sfx_guard.py file.wav --voice voice.wav --at <start>

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
