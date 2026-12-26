# Kenney Impact Sounds — rank #106 overall

- **ID:** `kenney-impact-sounds` · **Type:** Dataset · **Status:** TESTED · **Score:** 73
- **Domains:** sfx-clean, audio, arabic-assets · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-26
- **What it solves:** 130 مؤثر ارتطام/foley فيزيائي CC0 (خشب/ناعم/خطوات)؛ زجاج/معدن/جرس مستبعد رنين نغمي
- **Official source:** https://kenney.nl/assets/impact-sounds
- **License:** CC0-1.0 · **Commercial rights:** CC0 commercial allowed, attribution optional · **Output rights:** UNKNOWN
- **License layers:** code=n/a · weights=n/a · data=n/a · audio=CC0-1.0 (kenney.nl pack page, commercial explicit, credit optional) · fonts=n/a · service=n/a - local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU trivial; 130 short ogg
- **Install:** Selective single files only (raw.githubusercontent Mcamento8/open-game-sfx-index audio/impact-sounds/) or kenney.nl zip; verify CC0 at kenney.nl; never commit audio here
- **Recommended for:** ارتطام فيزيائي CC0 تجاري صريح: خشب/ناعم/خطوات فقط
- **Avoid when:** glass/metal/bell ringing; whoosh/water (not in pack); raw level without -23dB gain
- **Known limitations:** OGG lossy, no sync metadata; raw peaks hot -1dB: gain -23dB before mixing; glass/metal/bell tonal ring excluded (music-like); no whoosh/water/stretch
- **Alternatives:** primary=sfx-kit · secondary=kenney-ui-audio · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-26-kenney-impact-sfx.md: 6 files measured, onset 0ms, endpoints -39..-50dBrel clean, raw peak -0.9..-1.2dB hot; glass conc0.182/metal conc0.117 ringing excluded · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2027-01-02
- **Last activity:** 2026-12-26 · **Example:** gain -23dB before mix under -14 LUFS voice; max 1 per shot on physical contact only; wood/soft/footstep/generic only

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
