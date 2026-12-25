# Pro Video Compressor — rank #265 overall

- **ID:** `pro-video-compressor` · **Type:** Tool · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** video, editing · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** اسم عام لضاغط فيديو H.264/CRF بالمتصفح (ffmpeg.wasm) بلا مصدر أصلي واحد مؤكد؛ نتائج البحث منتجات متفرقة غير مرتبطة.
- **Official source:** 
- **License:** UNKNOWN - no confirmed original source · **Commercial rights:** UNKNOWN · **Output rights:** UNKNOWN
- **License layers:** code=UNKNOWN · weights=n/a · data=UNKNOWN · audio=n/a · fonts=n/a · service=UNKNOWN
- **Cost:** UNKNOWN · **Limits:** UNKNOWN
- **Platforms:** Linux · **Hardware:** browser WASM (slow, memory-limited)
- **Install:** DO NOT INSTALL: unidentified source; documented rejection 2026-12-24
- **Recommended for:** UNKNOWN
- **Avoid when:** uploading video to unidentified compressor sites
- **Known limitations:** narrower than ffmpeg TESTED 90 (native CRF/codec control already ours); WASM encoding slower + browser memory limits vs native; presets only in documented variants
- **Alternatives:** primary=ffmpeg TESTED 90 (native, current) · secondary=auto-editor TESTED 84 (current) · offline=ffmpeg local (current)
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-24-ahmedyahia6-candidates.md (documented comparison, no install) · **Security:** REJECTED: no confirmed original source/license to audit · **Next review:** 2026-12-31
- **Last activity:** UNKNOWN · **Example:** UNKNOWN - not installed; comparison vs ffmpeg TESTED 90 in benchmark

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
