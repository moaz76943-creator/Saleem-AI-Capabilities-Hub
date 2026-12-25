# Fairforth Align (20M CPU forced aligner) — rank #60 overall

- **ID:** `fairforth-align` · **Type:** AI Model · **Status:** TESTED · **Score:** 78
- **Domains:** captions-rtl, reels, ai-models, quality-gates · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** محاذاة قسرية خفيفة 20M على CPU: توقيت كلمات من نص معروف وصوت محلي (Kokoro) — MAE ‏47ms و100% ضمن 100ms مقابل تقدير نسبي 246ms؛ يغلق فجوة كاراوكي الصوت المحلي.
- **Official source:** https://pypi.org/project/fairforth-align/
- **License:** Apache-2.0 code and weights (PyPI + model card verified 2026-12-25) · **Commercial rights:** allowed (Apache-2.0 code+weights; training LibriSpeech/FLEURS CC BY 4.0 per model card) · **Output rights:** yours (timings of your own audio/script)
- **License layers:** code=Apache-2.0 · weights=Apache-2.0, commercial yes · data=LibriSpeech MFA times + FLEURS, CC BY 4.0 per model card · audio=none (your audio) · fonts=none · service=local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local after pinned model download; HF anonymous quota warning seen - cache blob
- **Platforms:** Linux · **Hardware:** CPU only, no torch/GPU; venv 201MB, model 27MB; load 4.1s warm, align ~2.7s per 25.8s voice (shared CPU)
- **Install:** Isolated venv pip fairforth-align==0.2.0, tested 2026-12-25; delete venv+HF cache to roll back
- **Recommended for:** Word-highlight karaoke timing for local-voice (Kokoro) English Reels: align script to final voice wav, chunk from measured starts, break at sentence gaps
- **Avoid when:** proportional/estimated timing substitute claims beyond measured sample; Arabic captions before an Arabic A/B test; live model download during render
- **Known limitations:** English sample only; 60-language/Arabic claims untested (Arabic production paused); reference was edge WordBoundary, not human marks; vendor 66%-within-20ms NOT reproduced (8% here); 201MB venv (onnxruntime stack) vs 27MB model; HF download needed once - pin/cache blob, never live-download mid-render
- **Alternatives:** primary=edge-tts WordBoundary when edge voice used (exact by construction) · secondary=chunk-only captions (no word highlight) if aligner unavailable · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-25-fairforth-align.md (kite 62w START MAE 47ms 100% within 100ms vs proportional 246ms/31%; honey karaoke lag max 280ms exposed) · **Security:** REVIEWED narrow: Apache wheel+ONNX data model, isolated venv, no repo code run, local audio only · **Next review:** 2027-01-01
- **Last activity:** 2026-12-25 · **Example:** Aligner()(voice.wav, script) -> 71/71 honey words; sentence starts MAE 19ms vs Kokoro segment boundaries

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
