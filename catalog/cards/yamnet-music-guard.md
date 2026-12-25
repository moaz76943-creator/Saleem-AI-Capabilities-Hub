# YAMNet zero-music guard (Google Apache-2.0 ONNX) — rank #55 overall

- **ID:** `yamnet-music-guard` · **Type:** Model · **Status:** TESTED · **Score:** 80
- **Domains:** reels, audio, measurement · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** كاشف موسيقى YAMNet على الموجة الخام: بوابة صفر-موسيقى مقاسة، تلتقط فراشاً مدفوناً ‎-25dB تحت الصوت
- **Official source:** https://huggingface.co/audiomagic/yamnet-onnx
- **License:** Apache-2.0 · **Commercial rights:** allowed (Apache-2.0 model+code; AudioSet labels CC-BY-4.0) · **Output rights:** yours (scores)
- **License layers:** code=MIT · weights=n/a · data=CC0-1.0 · audio=CC0-1.0 · fonts=n/a · service=n/a-local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** 16MB model download; CPU onnxruntime; 16kHz mono
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU trivial; 16MB model
- **Install:** Download yamnet.onnx from audiomagic/yamnet-onnx (HF), verify sha256 d3835ffb...; never commit model here
- **Recommended for:** بوابة صفر-موسيقى أخيرة على الملف النهائي قبل الجدولة
- **Avoid when:** as quality/beauty score; detecting singing/women voice (untested classes)
- **Known limitations:** synthetic bed only; real recorded music untested; bed below ~-30dB likely passes (inaudible); tonal Foley near threshold: human ear final; scores uncalibrated; Music class only
- **Alternatives:** primary=none (zero-music was unmeasured) · secondary=PANNs CNN14 (323MB, documented) · offline=human listening checklist
- **Fallback:** If model unavailable, human ear check; never skip zero-music check silently. · **Rollback:** Delete model+script; pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-25-yamnet-music-guard.md: clean max<=0.024 (5 real + dings), music bed mean 0.905, voice+bed -25dB max 0.107 caught; old no-detector 0/3 · **Security:** REVIEWED narrow: model file only, sha256 pinned, run in existing onnxruntime · **Next review:** 2027-01-08
- **Last activity:** 2026-12-23 · **Example:** music_guard.py final_reel.mp4 -> PASS/FAIL exit 0/1 (Music max>0.08 or mean>0.03 = FAIL)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
