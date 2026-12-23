# eSpeak NG (formant speech synthesizer) — rank #110 overall

- **ID:** `espeak-ng` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** audio, arabic-voice, reels, quality-gates, voice-generation · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Open-source formant TTS, 100+ languages incl. Arabic; robotic quality, not a Reel voice. Value: offline phoneme transcription for pronunciation QA. 7,134 stars 2026-12-23.
- **Official source:** https://github.com/espeak-ng/espeak-ng
- **License:** GPL-3.0 (COPYING verified 2026-12-23) · **Commercial rights:** GPL-3.0 copyleft: use as external tool; do not embed/link into a shipped app without license review · **Output rights:** yours
- **License layers:** code=GPL-3.0 (COPYING verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** tiny CPU, no GPU
- **Install:** UNKNOWN - distro package or pinned release binary with checksum, isolated
- **Recommended for:** pronunciation QA phoneme reference
- **Avoid when:** final voiceover; embedding in commercial app without GPL review
- **Known limitations:** robotic voice, never final Reel audio; Arabic phoneme accuracy unmeasured
- **Alternatives:** primary=human listening + ASR WER gate · secondary=camel-tools morphology · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** NOT TESTED 2026-12-23: not installed in this environment, no score. Next: pinned binary, Arabic diacritized sentence IPA output vs expected phonemes. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** Arabic phoneme output (--ipa) to sanity-check diacritized script before TTS

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
