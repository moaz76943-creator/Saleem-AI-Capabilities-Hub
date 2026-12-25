# MiniMax H3 / Seedance (paid video APIs) — rank #279 overall

- **ID:** `minimax-h3-seedance` · **Type:** AI Model · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** video-generation, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** نماذج فيديو مدفوعة بالثانية (H3 ‏$0.08/ث 768P، Seedance 2.5 ‏$0.231/ث 720P) بلا طبقة مجانية API؛ مرفوضة، وأوزان H3-Base GPU وترخيصها غير مثبت عندنا.
- **Official source:** https://platform.minimax.io/
- **License:** API proprietary; H3-Base open weights license UNKNOWN at our side · **Commercial rights:** paid API terms; open-weight commercial UNKNOWN · **Output rights:** UNKNOWN
- **License layers:** code=proprietary API · weights=H3-Base UNKNOWN, Seedance closed · data=provider terms · audio=native audio, music risk · fonts=n/a · service=paid per second, no free API tier
- **Cost:** PAID · **Limits:** UNKNOWN
- **Platforms:** Web · **Hardware:** cloud API; self-host H3-Base GPU-class, CPU untested/infeasible
- **Install:** DO NOT USE paid; documented rejection 2026-12-24
- **Recommended for:** UNKNOWN
- **Avoid when:** paid generation; native-audio clips without music check
- **Known limitations:** 5s clip: H3 $0.40 vs Seedance $1.156 vs our local $0; no free API tier listed either provider; native audio may include music - red line; H3-Base revisit only if weights license commercial explicit + GPU path proven
- **Alternatives:** primary=Wan 2.2 TI2V 5B DISCOVERED + programmatic scenes (current) · secondary=ffmpeg/Manim motion (current) · offline=programmatic scenes
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-24-moujtaba-for3on-candidates.md · **Security:** REJECTED: paid per-second, native audio/music risk, no free tier · **Next review:** 2026-12-31
- **Last activity:** UNKNOWN · **Example:** UNKNOWN - no paid calls; official pricing comparison in benchmark

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
