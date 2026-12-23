# Pillow — rank #9 overall

- **ID:** `pillow` · **Type:** Programming Library · **Status:** TESTED · **Score:** 85
- **Domains:** images, applications, reels, language-learning · **Evidence:** TESTED · **Last verified:** 2026-12-22
- **What it solves:** تحويل الصور للتطبيق وضبط المقاسات · lossless WebP thumbnails 256/512
- **Official source:** https://pillow.readthedocs.io/en/stable/about.html
- **License:** MIT-CMU · **Commercial rights:** Tool use allowed under MIT-CMU · **Output rights:** Check rights to source assets, fonts and content independently.
- **License layers:** code=MIT-CMU · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Local hardware
- **Platforms:** Linux · **Hardware:** CPU tested on Linux
- **Install:** See https://pillow.readthedocs.io/en/stable/about.html for Python 3 with Pillow and WebP support
- **Recommended for:** تحويل الصور للتطبيق وضبط المقاسات · lossless WebP thumbnails 256/512
- **Avoid when:** Lossless WebP tested on RGB. No claim of smaller files.
- **Known limitations:** Lossless WebP tested on RGB. No claim of smaller files.
- **Alternatives:** primary=ImageMagick with WebP support · secondary=UNKNOWN · offline=ImageMagick with WebP support
- **Fallback:** Keep original; use ImageMagick with WebP support · **Rollback:** Discard temporary output and keep prior pipeline.
- **Test results:** benchmarks/VIDEO_CPU.md · **Security:** No independent security audit · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** python3 -c "from PIL import Image,ImageDraw; im=Image.new('RGB',(270,480)); im.save('out.png')" (مجرّب محلياً 2026-12-23 Pillow 10.2.0)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
