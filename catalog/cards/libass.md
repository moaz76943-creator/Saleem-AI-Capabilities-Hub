# libass — rank #33 overall

- **ID:** `libass` · **Type:** Programming Library · **Status:** TESTED · **Score:** 80
- **Domains:** reels, video, editing, arabic-assets · **Evidence:** TESTED · **Last verified:** 2026-12-22
- **What it solves:** توقيت ترجمة عربية وحرقها على الفيديو · Arabic subtitles ASS/SRT via FFmpeg
- **Official source:** https://github.com/libass/libass
- **License:** ISC · **Commercial rights:** Tool use allowed under ISC · **Output rights:** Check rights to source assets, fonts and content independently.
- **License layers:** code=ISC · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=ISC · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Local hardware
- **Platforms:** Linux · **Hardware:** CPU tested on Linux
- **Install:** See https://github.com/libass/libass for FFmpeg with --enable-libass and DejaVu Sans
- **Recommended for:** توقيت ترجمة عربية وحرقها على الفيديو · Arabic subtitles ASS/SRT via FFmpeg
- **Avoid when:** Checked on/off timing only. Review shaping and line breaks visually.
- **Known limitations:** Checked on/off timing only. Review shaping and line breaks visually.
- **Alternatives:** primary=Pillow with RAQM and timed overlays · secondary=UNKNOWN · offline=Pillow with RAQM and timed overlays
- **Fallback:** Keep original; use Pillow with RAQM and timed overlays · **Rollback:** Discard temporary output and keep prior pipeline.
- **Test results:** benchmarks/VIDEO_CPU.md · **Security:** No independent security audit · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** ffmpeg -i input.mp4 -vf subtitles=ar.srt captioned.mp4 (مجرّب: benchmarks/VIDEO_CPU.md)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
