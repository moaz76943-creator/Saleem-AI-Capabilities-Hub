# ImageMagick — rank #10 overall

- **ID:** `imagemagick` · **Type:** Tool · **Status:** TESTED · **Score:** 84
- **Domains:** reels, video, images, applications · **Evidence:** TESTED · **Last verified:** 2026-12-22
- **What it solves:** تركيب الصور ومعاينة الهاتف · composite and resize a phone preview
- **Official source:** https://imagemagick.org/license/
- **License:** ImageMagick License · **Commercial rights:** Tool use allowed under ImageMagick License · **Output rights:** Check rights to source assets, fonts and content independently.
- **License layers:** code=ImageMagick License · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Local hardware
- **Platforms:** Linux · **Hardware:** CPU tested on Linux
- **Install:** See https://imagemagick.org/license/ for ImageMagick 7 CLI
- **Recommended for:** تركيب الصور ومعاينة الهاتف · composite and resize a phone preview
- **Avoid when:** Tested PNG only. Review crop and contrast separately.
- **Known limitations:** Tested PNG only. Review crop and contrast separately.
- **Alternatives:** primary=Pillow alpha_composite and thumbnail · secondary=UNKNOWN · offline=Pillow alpha_composite and thumbnail
- **Fallback:** Keep original; use Pillow alpha_composite and thumbnail · **Rollback:** Discard temporary output and keep prior pipeline.
- **Test results:** benchmarks/VIDEO_CPU.md · **Security:** No independent security audit · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** magick source.png overlay.png -composite -resize 270x480 phone.png (موثق مجرّب 2026-12-22؛ CLI غير مثبت هنا)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
