# captions-rtl
`caption_guard.py` — حارس كابشن عربي كاراوكي SRT/ASS (2-3 كلمات) قبل الحرق: تداخل/مدة/سرعة قراءة (التشكيل لا يُحسب حروفاً)/فجوات/بداية متأخرة/لاتيني/بيدي/عالق + في ASS: مجموع وسوم `\k` مقابل مدة السطر (تمييز عالق/كلمات لا تُمَيَّز أبداً) وتحذير PlayRes غير 1080x1920. stdlib، MIT.
`python3 caption_guard.py captions.ass --duration 32`
v2 (2026-12-25): English word-highlight chunks grouped, language auto-detect (`--lang en|ar`), bottom safe zone MarginV>=380 defect, English Fontsize>=64, line-width estimate vs margin box. Production default: MarginV 480, Fontsize 80-88, chunk <=20 chars at 84px. Evidence: `benchmarks/RESULTS-2026-12-25-caption-guard-en.md`.
