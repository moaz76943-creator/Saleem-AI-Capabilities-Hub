# OpenWhispr — rank #142 overall

- **ID:** `openwhispr` · **Type:** Application · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** productivity, audio · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Local voice-to-text dictation (Parakeet/Whisper) + meeting transcription; BYOK cloud optional
- **Official source:** https://github.com/OpenWhispr/openwhispr
- **License:** MIT · **Commercial rights:** per license_layers · **Output rights:** per license_layers
- **License layers:** code=MIT · weights=per Whisper/Parakeet model; check each · data=UNKNOWN · audio=your audio · fonts=UNKNOWN · service=local/self-hosted only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** see known_limitations
- **Platforms:** Linux · **Hardware:** desktop CPU; model RAM unmeasured
- **Install:** isolated install, local model only, Arabic WER test on 10 sentences
- **Recommended for:** t; r; i; a; l;  ; A; r; a; b; i; c; /; E; n; g; l; i; s; h;  ; d; i; c; t; a; t; i; o; n;  ; f; o; r;  ; S; a; l; e; e; m;  ; n; o; t; e; s;  ; a; n; d;  ; s; c; r; i; p; t; s; ,;  ; l; o; c; a; l;  ; m; o; d; e; l; s;  ; o; n; l; y
- **Avoid when:** s; e; n; d; i; n; g;  ; p; r; i; v; a; t; e;  ; a; u; d; i; o;  ; t; o;  ; p; a; i; d;  ; c; l; o; u; d; ;;  ; r; e; p; l; a; c; i; n; g;  ; A; S; R;  ; g; a; t; e; s;  ; u; n; t; e; s; t; e; d
- **Known limitations:** desktop app; Arabic dictation quality unmeasured; paid cloud exists; local free only; microphone/hotkey permissions
- **Alternatives:** primary=current approved Arabic voice (edge-tts Hamed / Gemini Charon free quota) · secondary=audar-tts (UNDER_REVIEW) · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not run locally yet; verified from original GitHub source 2026-12-23 (license/stars/pushed_at via GitHub API + README/LICENSE). UNDER_REVIEW/REJECTED unscored. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
