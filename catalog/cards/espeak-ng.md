# eSpeak NG (formant speech synthesizer) — rank #109 overall

- **ID:** `espeak-ng` · **Type:** Tool · **Status:** TESTED · **Score:** 62
- **Domains:** audio, arabic-voice, reels, quality-gates, voice-generation · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** Open-source formant TTS, 100+ languages incl. Arabic; robotic quality, not a Reel voice. Value: offline phoneme transcription for pronunciation QA. 7,134 stars 2026-12-23.
- **Official source:** https://github.com/espeak-ng/espeak-ng
- **License:** GPL-3.0 (COPYING verified 2026-12-23) · **Commercial rights:** GPL-3.0 copyleft: use as external tool; do not embed/link into a shipped app without license review · **Output rights:** yours
- **License layers:** code=GPL-3.0 (COPYING verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** tiny CPU, no GPU
- **Install:** UNKNOWN - distro package or pinned release binary with checksum, isolated
- **Recommended for:** pronunciation QA phoneme reference
- **Avoid when:** final voiceover; embedding in commercial app without GPL review
- **Known limitations:** robotic voice, never final Reel audio; shadda+vowel dropped after sun-letter ال in IPA (measured); undiacritized text loses vowels; GPL-3.0 external tool only, do not embed in shipped app
- **Alternatives:** primary=human listening + ASR WER gate · secondary=camel-tools morphology · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** TESTED_NARROW 2026-12-24: isolated espeakng-loader 0.2.4 wheel (libespeak-ng, data bundled), Arabic voice IPA via ctypes: diacritized hook mostly honored (hal taʕlamu ʔanna almaːʔa) but shadda+vowel dropped after sun-letter ال (الشَّمْسُ -> ʔaʃʃmsu, الشَّرْقِ -> ʔaʃʃrqi) and undiacritized يتجمد -> jtdʒmd. Instant (<0.01s). Pronunciation-QA flag only, never Reel voice. benchmarks/RESULTS-2026-12-24-ab-decision.md · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** Arabic phoneme output (--ipa) to sanity-check diacritized script before TTS

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
