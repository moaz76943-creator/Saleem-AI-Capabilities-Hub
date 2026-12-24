# Best in ai-models — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[Model Card Guard Checker (ours)](../../catalog/cards/model-guard-check.md)** (`model-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: بوابة ترخيص أوزان وحجم قبل التنزيل
2. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** (`silero-vad`) [TESTED/80] ترخيص: MIT — وظيفته هنا: VAD كشف كلام خفيف MIT CPU
3. **[llmfit (local LLM hardware fit)](../../catalog/cards/llmfit.md)** (`llmfit`) [TESTED/76] ترخيص: MIT — وظيفته هنا: يرتب 16400 نموذج محلي حسب عتادك قبل التنزيل (مختبر 2.4ث).
4. **[multilingual-e5-small](../../catalog/cards/multilingual-e5-small.md)** (`multilingual-e5-small`) [TESTED/74] ترخيص: MIT — وظيفته هنا: تضمين 118M عربي/ألماني 384d MIT أوزان؛ TESTED 74 ديدوب مواضيع AUC 0.833 مقابل 0.292 أساس، علم مراجعة لا رفض
5. **[faster-whisper (CTranslate2 Whisper ASR)](../../catalog/cards/faster-whisper.md)** (`faster-whisper`) [TESTED/72] ترخيص: MIT code — وظيفته هنا: ASR Whisper int8 CPU MIT، أوزان Whisper MIT
6. **[sherpa-onnx (offline speech runtime)](../../catalog/cards/sherpa-onnx.md)** (`sherpa-onnx`) [TESTED/70] ترخيص: Apache-2.0 — وظيفته هنا: محرك ASR/TTS/VAD ONNX CPU Apache، أوزان كل نموذج منفصلة
7. **[Hugging Face Transformers](../../catalog/cards/transformers.md)** (`transformers`) [TESTED/70] ترخيص: Apache-2.0 — وظيفته هنا: إطار نماذج نص/رؤية/صوت
8. **[Piper (piper1-gpl)](../../catalog/cards/piper-tts.md)** (`piper-tts`) [TESTED/64] ترخيص: GPL-3.0 engine — وظيفته هنا: TTS محرك GPL وأصوات بتراخيص منفصلة، commercial=UNKNOWN لكل صوت
9. **[SILMA TTS v1](../../catalog/cards/silma-tts.md)** (`silma-tts`) [UNDER_REVIEW/unscored] ترخيص: MIT code — وظيفته هنا: TTS عربي تشكيل+استنساخ ~336M/1.3GB CPU، MIT كود/Apache أوزان
10. **[llama.cpp](../../catalog/cards/llama-cpp.md)** (`llama-cpp`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: محرك تشغيل نماذج GGUF على CPU، MIT؛ ترخيص النموذج منفصل دائماً
11. **[Qwen3-4B](../../catalog/cards/qwen3-4b.md)** (`qwen3-4b`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: LLM 4B عربي/ألماني/إنجليزي، Q4 ~2.5GB CPU عبر llama.cpp، Apache أوزان
12. **[Habibi-TTS (Arabic dialectal TTS, MSA specialized model)](../../catalog/cards/habibi-tts.md)** (`habibi-tts`) [UNDER_REVIEW/unscored] ترخيص: MIT code — وظيفته هنا: TTS عربي MSA ~336M CPU، MIT كود/Apache أوزان MSA فقط
13. **[ComfyUI](../../catalog/cards/comfyui.md)** (`comfyui`) [UNDER_REVIEW/unscored] ترخيص: GPL-3.0 code — وظيفته هنا: واجهة توليد صورة GPL GPU-class، أوزان منفصلة
14. **[whisper.cpp (local Whisper ASR, C/C++)](../../catalog/cards/whisper-cpp.md)** (`whisper-cpp`) [UNDER_REVIEW/unscored] ترخيص: MIT code — وظيفته هنا: ASR Whisper CPU MIT ~56k نجمة، حجم النموذج يحدد RAM
15. **[FLUX.1 schnell](../../catalog/cards/flux1-schnell.md)** (`flux1-schnell`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: توليد صورة Apache أوزان، GPU-class
16. **[Wan 2.2 TI2V 5B](../../catalog/cards/wan22-ti2v-5b.md)** (`wan22-ti2v-5b`) [DISCOVERED/unscored] ترخيص: Apache-2.0 — وظيفته هنا: توليد فيديو 5B Apache، مثال رسمي 24GB VRAM
17. **[Audar-TTS-V1-Flash](../../catalog/cards/audar-tts.md)** (`audar-tts`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 code; AudarAI Open License v1.0 weights — وظيفته هنا: TTS عربي GGUF CPU، ترخيص مخصص يقرأ قبل تجاري
18. **[Qwen-Image](../../catalog/cards/qwen-image.md)** (`qwen-image`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: توليد صورة Apache أوزان، GPU-class
19. **[Wan 2.1](../../catalog/cards/wan21.md)** (`wan21`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: توليد فيديو Apache أوزان، GPU-class
20. **[Qwen3-TTS](../../catalog/cards/qwen3-tts.md)** (`qwen3-tts`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: TTS متعدد لغات Apache، حجم/عربي غير مقاس عندنا
21. **[Z-Image-Turbo](../../catalog/cards/z-image-turbo.md)** (`z-image-turbo`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: توليد صورة Apache أوزان، GPU-class
22. **[CogVideoX-2B](../../catalog/cards/cogvideox-2b.md)** (`cogvideox-2b`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: توليد فيديو 2B Apache فقط، GPU-class
23. **[Kokoro-82M](../../catalog/cards/kokoro-tts.md)** (`kokoro-tts`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: TTS إنجليزي 82M Apache، لا عربي/ألماني
24. **[Tesseract OCR (on-screen text extraction)](../../catalog/cards/tesseract-ocr.md)** (`tesseract-ocr`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 code and tessdata models — وظيفته هنا: OCR عربي/ألماني Apache CPU خفيف
25. **[Mochi 1](../../catalog/cards/mochi1.md)** (`mochi1`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: توليد فيديو Apache، GPU-class
26. **[Open-Sora](../../catalog/cards/open-sora.md)** (`open-sora`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: توليد فيديو Apache ثقيل، GPU-class
27. **[DeepFilterNet (speech enhancement)](../../catalog/cards/deepfilternet.md)** (`deepfilternet`) [UNDER_REVIEW/unscored] ترخيص: MIT OR Apache-2.0 dual — وظيفته هنا: إزالة ضجيج صوت MIT/Apache CPU غير مقاس
28. **[rembg (background removal)](../../catalog/cards/rembg.md)** (`rembg`) [EXPERIMENTAL/unscored] ترخيص: MIT code — وظيفته هنا: إزالة خلفية ONNX MIT كود، أوزان كل نموذج منفصلة وبعضها NC
29. **[Stable Diffusion XL 1.0](../../catalog/cards/sdxl.md)** (`sdxl`) [UNDER_REVIEW/unscored] ترخيص: CreativeML OpenRAIL++-M — وظيفته هنا: توليد صورة OpenRAIL بقيود، GPU-class
30. **[LTX-Video](../../catalog/cards/ltx-video.md)** (`ltx-video`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 code — وظيفته هنا: توليد فيديو مشروط بسقف إيراد، GPU-class
31. **[WhisperX (word-level ASR timestamps)](../../catalog/cards/whisperx.md)** (`whisperx`) [DEPRECATED/unscored] ترخيص: BSD-2-Clause code — وظيفته هنا: محاذاة كلمات BSD، torch ثقيل CPU غير مقاس — السبب: torch dependency weight; Arabic forced-alignment quality unknown; model weight licenses separate; Resolved 2026-12-23: heavy torch duplicate of tested faster-whisper 72 + whisper-cpp; reversible if Arabic alignment A/B proves superiority
32. **[Fasih](../../catalog/cards/fasih.md)** (`fasih`) [REJECTED/unscored] ترخيص: GPL-3.0 code; some voice packs personal/non-commercial only — وظيفته هنا: TTS غير تجاري — مرفوض — السبب: per-voice terms differ - commercial use blocked for some voices; Linux path unknown
33. **[FLUX.1 dev](../../catalog/cards/flux1-dev.md)** (`flux1-dev`) [REJECTED/unscored] ترخيص: FLUX.1 dev Non-Commercial License — وظيفته هنا: توليد صورة غير تجاري صريح — مرفوض — السبب: أوزان غير تجارية
34. **[HunyuanVideo](../../catalog/cards/hunyuan-video.md)** (`hunyuan-video`) [REJECTED/unscored] ترخيص: Tencent Hunyuan Community License — وظيفته هنا: توليد فيديو ترخيص مخصص/مناطق — مرفوض — السبب: ترخيص Tencent مخصص يستبعد EU/UK/KR وسقف مستخدمين
35. **[MiniMax H3 / Seedance (paid video APIs)](../../catalog/cards/minimax-h3-seedance.md)** (`minimax-h3-seedance`) [REJECTED/unscored] ترخيص: API proprietary; H3-Base open weights license UNKNOWN at our side — وظيفته هنا: أوزان H3-Base ترخيصها غير مثبت وGPU فقط — السبب: 5s clip: H3 $0.40 vs Seedance $1.156 vs our local $0; no free API tier listed either provider; native audio may include music - red line; H3-Base revisit only if weights license commercial explicit + GPU path proven
36. **[nipponjo tts_arabic (Arabic ONNX TTS) - REJECTED non-commercial weights](../../catalog/cards/nipponjo-tts-arabic.md)** (`nipponjo-tts-arabic`) [REJECTED/unscored] ترخيص: MIT code — وظيفته هنا: TTS أوزان CC-BY-NC — مرفوض — السبب: non-commercial weights; multi-speaker data partly XTTS-v2-synthesized (provenance caution)
37. **[Stable Diffusion 3.5](../../catalog/cards/sd35.md)** (`sd35`) [REJECTED/unscored] ترخيص: Stability AI Community License — وظيفته هنا: توليد صورة سقف إيراد+تسجيل — مرفوض — السبب: سقف إيراد $1M + تسجيل؛ ليست مفتوحة نظيفة
38. **[Tiny Voca](../../catalog/cards/tiny-voca.md)** (`tiny-voca`) [REJECTED/unscored] ترخيص: Apache-2.0 — وظيفته هنا: TTS عربي جودة مرفوضة بسماع — السبب: owner-rejected for Reels; do not re-propose without new evidence
39. **[VoiceTut-TTS](../../catalog/cards/voicetut-tts.md)** (`voicetut-tts`) [REJECTED/unscored] ترخيص: Apache-2.0 — وظيفته هنا: TTS أوزان NC مقنعة — مرفوض — السبب: Egyptian dialect focus; training-data rights to verify separately
40. **[FreeLLM API](../../catalog/cards/freellmapi.md)** (`freellmapi`) [REJECTED/unscored] ترخيص: MIT — وظيفته هنا: مرفوض خطر شروط — السبب: خطر شروط مزودين وإغلاق حساب; مفاتيح كثيرة سطح هجوم
