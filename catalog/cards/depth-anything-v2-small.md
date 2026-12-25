# Depth Anything V2 Small (ONNX depth parallax) — rank #58 overall

- **ID:** `depth-anything-v2-small` · **Type:** AI Model · **Status:** TESTED · **Score:** 78
- **Domains:** 3d-motion, reels, ai-models · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** عمق أحادي من صورة واحدة لبارالاكس 2.5D مستمر: على صورة عسل GOLDEN فصل نظيف (موضوع 0.918 مقابل خلفية 0.455)، حركة داخل الموضوع std 0.63px مقابل 0 لطبقتَي rembg، وخ seam أنعم (max grad 11.5 مقابل 19.6)؛ كلفة 99MB و6-7s/صورة CPU وسقف إدخال 308 (518 OOM).
- **Official source:** https://huggingface.co/onnx-community/depth-anything-v2-small
- **License:** Apache-2.0 Small code+weights ONLY (Base/Large/Giant CC-BY-NC-4.0 - never use) · **Commercial rights:** allowed for Small checkpoint (Apache-2.0); larger checkpoints non-commercial · **Output rights:** yours (depth maps of your own images)
- **License layers:** code=Apache-2.0 · weights=Apache-2.0, commercial yes · data=LibriSpeech MFA times + FLEURS, CC BY 4.0 per model card · audio=none (your audio) · fonts=none · service=local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local after pinned model download; cap input short side <=308 on this VM (518 OOM-killed)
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
