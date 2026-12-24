# whisper.cpp (local Whisper ASR, C/C++) — rank #110 overall

- **ID:** `whisper-cpp` · **Type:** Library · **Status:** TESTED · **Score:** 58
- **Domains:** audio, reels, language, quality-gates, video-reverse-engineering, ai-models, reels-critique-repair · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** C/C++ port of OpenAI Whisper for fast local transcription/timestamps on CPU; lighter alternative to torch-based whisperx for Arabic caption-sync QA.
- **Official source:** https://github.com/ggml-org/whisper.cpp
- **License:** MIT code (LICENSE verified 2026-12-23; 56,376 stars); ggml Whisper model weights keep upstream Whisper MIT terms - verify exact model file before commercial use · **Commercial rights:** allowed (MIT code); verify pinned model file license/hash · **Output rights:** yours (transcribed audio keeps its own rights)
- **License layers:** code=MIT code (LICENSE verified 2026-12-23; 56,376 stars); ggml Whisper model weights keep upstream Whisper MIT terms - verify exact model file before commercial use · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (model downloads from Hugging Face)
- **Platforms:** Linux · **Hardware:** CPU-first by design; model size choice drives RAM/speed - Arabic accuracy per size unmeasured locally
- **Install:** UNKNOWN - build pinned release from audited source or verify release checksums; never curl|bash or unpinned binaries
- **Recommended for:** lightweight local Arabic transcription QA if accuracy proves out
- **Avoid when:** trusting timestamps for karaoke sync without A/B against known timing
- **Known limitations:** Arabic WER/timestamp quality per model size unknown locally; word-level alignment less precise than forced aligners; build toolchain or binary provenance must be audited; 2026-12-23: not installed/run in this CPU env during critique test; no intelligence score claimed; بطيء جداً على CPU المشترك هنا ويهلوس على غير الكلام بلا VAD؛ لا بوابة نطق قبل A/B كلام عربي حقيقي
- **Alternatives:** primary=whisperx (UNDER_REVIEW, torch-heavy) · secondary=current edge-tts WordBoundary captions · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-24-transition-guard.md: isolated pywhispercpp 1.5.1 + ggml-tiny (74.1MB MIT): load 2.0s, 2s tone 67s on shared 1.5 CPU, hallucinated [مجال] on non-speech; slower/less safe than faster-whisper 72 here · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** tried 2026-12-24 isolated: pywhispercpp Model(tiny).transcribe(tone.wav, language=ar) -> 67s + hallucination; do not use as gate without VAD/Arabic A/B

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
