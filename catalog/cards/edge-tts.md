# edge-tts (Microsoft Edge online TTS client) — rank #125 overall

- **ID:** `edge-tts` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** audio, arabic-voice, reels, voice-generation · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** CURRENT Arabic voice route (Hamed) documented honestly: unofficial client for Microsoft Edge online TTS, no API key. 12,908 stars 2026-12-23. Sends script text to Microsoft servers; service terms/commercial rights for monetized Reels UNVERIFIED; SSL failures observed in this environment.
- **Official source:** https://github.com/rany2/edge-tts
- **License:** LGPLv3 client (LICENSE verified 2026-12-23; srt.py MIT); Microsoft service/voices NOT open source · **Commercial rights:** UNKNOWN - unofficial endpoint, no documented commercial license for generated audio; do not assume monetization rights · **Output rights:** UNKNOWN for commercial use
- **License layers:** code=LGPLv3 client · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=commercial rights UNKNOWN/unverified · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=Microsoft Edge TTS unofficial endpoint; not open source
- **Cost:** FREE_LIMITED · **Limits:** undocumented service limits; rate/block risk
- **Platforms:** Linux · **Hardware:** network required; tiny local client
- **Install:** pip pinned edge-tts==7.4.2 isolated; never send private text
- **Recommended for:** current voice only while a licensed local fallback is tested
- **Avoid when:** private/confidential text; assuming monetization rights; sole production dependency without fallback
- **Known limitations:** unofficial endpoint can break/block anytime; commercial rights unverified; SSL failures observed here; not offline
- **Alternatives:** primary=habibi-tts specialized MSA weights Apache-2.0 candidate (registered, untested) · secondary=audar-tts (registered) · offline=habibi-tts local candidate (registered)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** NOT TESTED this cycle (no text sent to the service); prior environment evidence: SSL failures. No score. Next: verify Microsoft terms from official source; test Habibi MSA local fallback. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** Arabic neural voiceover (Hamed) - current method, rights gate open

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
