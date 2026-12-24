# MoneyPrinterTurbo — rank #111 overall

- **ID:** `moneyprinterturbo` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** viral-reels-makers, top-discovery, simulation · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** Topic/keyword to HD short video automated workflow; LLM/TTS providers may be paid - local/free path only, Arabic quality unmeasured, no virality guarantee.
- **Official source:** https://github.com/harry0703/MoneyPrinterTurbo
- **License:** MIT (GitHub API 2026-12-23, ~150k stars signal) · **Commercial rights:** MIT code; output rights depend on script/materials/voice used - paid providers and BGM excluded from our path · **Output rights:** UNKNOWN
- **License layers:** code=MIT (GitHub API 2026-12-24, 150,635 stars signal, pushed 2026-12-23) · weights=per provider; local Ollama model own license · data=stock Pexels/Pixabay/Coverr own licenses, commercial with restrictions (no standalone redistribution/endorsement/people/brands) · audio=bundled 29 songs from YouTube videos, copyright UNKNOWN - excluded; edge-tts voice commercial UNKNOWN · fonts=bundled MicrosoftYaHei/STHeiti proprietary - excluded; use Cairo/Tajawal ours · service=local; default Moonshot LLM + sponsored paid APIs excluded; free path = custom script/Ollama + local materials + bgm off
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** git clone + pip install -r requirements.txt in isolated env (NOT run yet); free path = custom script/Ollama + local materials + no BGM; paid providers excluded
- **Recommended for:** مرشح صانع ريلز يُختبر بمساره المحلي المجاني فقط على عينة موحدة
- **Avoid when:** بأي مزود API مدفوع أو BGM مجهول الحقوق; بديلاً عن خط ffmpeg الحالي قبل محاكاة عينة موحدة
- **Known limitations:** الافتراضي ليس مجانياً ولا آمناً لخطوطنا: llm_provider=moonshot (مفتاح مدفوع)، video_source=pexels (مفتاح مجاني لكن تسجيل)، bgm_type=random من 29 أغنية مضمنة مصدرها فيديوهات YouTube باعتراف README مع تحذير حقوق — موسيقى محظورة عندنا أصلاً; خطوط مضمنة MicrosoftYaHei/STHeiti ملكية غير حرة؛ لا تُشحن ولا تُستخدم تجارياً; listen_host=0.0.0.0 افتراضياً (API بلا مفتاح افتراضياً) — يُضبط 127.0.0.1 + api_key قبل أي تشغيل; صوت edge-tts حقوقه التجارية UNKNOWN عندنا؛ لا اعتماد صوتي منه; عربي: تشكيل كابشن أُضيف v1.3.10 عبر khatt (HarfBuzz) لكن جودة RTL/النطق غير مقاسة عندنا؛ لقطات stock قد تحمل وجوهاً/نساء/علامات ضد خطوطنا وتحتاج فرزاً بشرياً لكل لقطة; حجم ثقيل: repo ‏545MB وحزمة PyPI ‏97.5MB وتبعيات streamlit/fastapi/faster-whisper/litellm؛ اختبار CPU معزول لم يُنفذ (حزمة منزلة أوقفها فحص أمان التنفيذ) فلا درجة
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Source-audited 2026-12-24 (config.example.toml/README-en/requirements at main, v1.3.13): defaults paid LLM + Pexels key + random copyright-unknown BGM + proprietary fonts + 0.0.0.0 listen. Isolated CPU run NOT executed: downloaded wheel stopped by execution-risk security check, so no score. Comparison vs our pipeline in benchmarks/RESULTS-2026-12-24-moneyprinterturbo.md · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN - not tested yet

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
