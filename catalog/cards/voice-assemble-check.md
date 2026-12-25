# Voice assemble (trimmed clips, exact gaps, honest voice-times) — rank #52 overall

- **ID:** `voice-assemble-check` · **Type:** Tool · **Status:** TESTED · **Score:** 80
- **Domains:** voice-generation, reels, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-25
- **What it solves:** مجمّعنا: قص صمت رأس/ذيل كل مقطع جملة TTS ثم فجوة دقيقة وأزمنة بداية/نهاية صوت حقيقية — يمنع صمتاً فعلياً 0.41s متنكراً كفجوة 0.24s وانحراف كابشن حتى 0.21s
- **Official source:** https://github.com/moaz76943-creator/Saleem-AI-Capabilities-Hub
- **License:** MIT (ours) · **Commercial rights:** MIT, commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python) · **Hardware:** CPU trivial
- **Install:** none - script in repo
- **Recommended for:** every per-sentence TTS assembly in reel_factory before captions/render
- **Avoid when:** single-clip narration with no sentence timing needs
- **Known limitations:** -40dBFS threshold: very quiet fricative onsets could trim up to pad+window; verify with ASR WER after assembly; speed must be re-solved per script after trimming (total drops ~2.4s on honey); probe 3 sentences before full synth
- **Alternatives:** primary=raw clips + declared gaps (rejected by measurement: silence sum 3.68s vs declared 2.16s) · secondary=ffmpeg silenceremove per clip (documented: same idea, no voice-times emission) · offline=manual trim in editor (rejected: unmeasurable, drifts captions)
- **Fallback:** fall back to raw assembly only with effective-gap measurement reported. · **Rollback:** Delete voice_assemble.py; no state.
- **Test results:** benchmarks/RESULTS-2026-12-25-voice-assemble.md: same 10 honey clips am_fenrir 0.88, effective gaps mean 0.408/max 0.482/sum 3.68s -> exact 0.11/sum 0.99s; caption boundary error max 0.212s -> <=0.010s; honest total 23.41s/182WPM exposes speed 0.88 outside GOLDEN, probe speed 0.80 est 27.3s/156WPM inside · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-25 · **Example:** assemble(clips, texts, gap_s=0.11, head_s=0.04, tail_s=0.25) -> (audio, voice_times)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
