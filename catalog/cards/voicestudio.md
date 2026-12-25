# VoiceStudio (debpalash) — rank #251 overall

- **ID:** `voicestudio` · **Type:** Application · **Status:** QUARANTINED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** voice-generation, audio, reels · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** Fully-local voice studio: cloning, design, dubbing, dictation, transcription; 646 languages claimed
- **Official source:** https://github.com/debpalash/VoiceStudio
- **License:** AGPL-3.0 app; default OmniVoice weights CC-BY-NC · **Commercial rights:** per license_layers · **Output rights:** per license_layers
- **License layers:** code=AGPL-3.0 · weights=default OmniVoice CC-BY-NC non-commercial (official LICENSE-NOTICE 2026-12-25); alternatives each separate gate · data=UNKNOWN · audio=default engine output non-commercial; per-engine · fonts=UNKNOWN · service=local/self-hosted only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** see known_limitations
- **Platforms:** Linux · **Hardware:** Electron desktop; CPU unmeasured on 4vCPU/8GB
- **Install:** audit release/installer + model manager licenses in isolated env; pin version; disable default NC engine for monetized work
- **Recommended for:** t; r; i; a; l;  ; d; u; b; b; i; n; g; /; c; l; o; n; i; n; g;  ; w; o; r; k; f; l; o; w;  ; O; N; L; Y;  ; w; i; t; h;  ; s; e; p; a; r; a; t; e; l; y;  ; l; i; c; e; n; s; e; d;  ; c; o; m; m; e; r; c; i; a; l;  ; e; n; g; i; n; e; s;  ; (; e; .; g; .;  ; S; I; L; M; A; /; H; a; b; i; b; i;  ; M; S; A; )
- **Avoid when:** m; o; n; e; t; i; z; e; d;  ; R; e; e; l; s;  ; w; i; t; h;  ; d; e; f; a; u; l; t;  ; O; m; n; i; V; o; i; c; e;  ; w; e; i; g; h; t; s; ;;  ; e; m; b; e; d; d; i; n; g;  ; i; n;  ; a; p; p
- **Known limitations:** DEFAULT OmniVoice weights CC-BY-NC: monetized output FORBIDDEN; AGPL app: external only, never embed closed app; CPU speed/RAM unmeasured; Electron+FastAPI heavy; paid Pro/Cloud exist; free AGPL app only
- **Alternatives:** primary=current approved Arabic voice (edge-tts Hamed / Gemini Charon free quota) · secondary=audar-tts (UNDER_REVIEW) · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** 2026-12-25 source audit (no code executed): official LICENSE-NOTICE.md confirms default k2-fsa/OmniVoice pretrained weights CC-BY-NC (non-commercial) + separate Boson Higgs/Llama terms in audio_tokenizer; monetized Reel output on default path forbidden. QUARANTINED, not deleted: re-review only with a named commercially-cleared weight set verified per layer. · **Security:** QUARANTINED 2026-12-25: default weights non-commercial; voice-cloning centric (consent rules); audit scripts/deps before any isolated run · **Next review:** 2026-12-31
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
