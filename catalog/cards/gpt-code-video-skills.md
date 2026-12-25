# GPT-code-video-skills (catalog + reverse probe) — rank #123 overall

- **ID:** `gpt-code-video-skills` · **Type:** Skill · **Status:** TESTED · **Score:** 68
- **Domains:** video-reverse-engineering, top-discovery, agent-skills · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** حزمة مهارة MIT: كتالوج 662 مهارة فيديو بالكود قابل للاستعلام دون اتصال + مسبار هندسة عكسية صفر تبعيات ينتج storyboard وتقرير VIDEO.md.
- **Official source:** https://github.com/zhenbai123/GPT-code-video-skills
- **License:** MIT (LICENSE verified in repo 2026-12-24; catalog from awesome-claude-video-skills, method derived from rea-video Apache-2.0) · **Commercial rights:** allowed (MIT) for scripts/catalog; catalogued third-party skills keep own licenses · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT · weights=n/a · data=catalog snapshot third-party · audio=n/a · fonts=n/a · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU; python3 + ffmpeg/ffprobe; 1.5MB clone measured
- **Install:** Isolated clone, read scripts before run (tested 2026-12-24, removed after test); never auto-run caution-rated catalog skills
- **Recommended for:** offline discovery of code-video skills; quick first-pass storyboard/report before V2 analysis
- **Avoid when:** quality judgment or scheduling decisions; auto-running caution-rated skills
- **Known limitations:** catalog snapshot 2026-12-11 goes stale; Chinese docs/output headings; probe slower than ai-director-kit (~143s vs ~100s) same 1-shot verdict; semantic layer needs multimodal model - not a quality judge
- **Alternatives:** primary=rea-video UNDER_REVIEW (method source) · secondary=our reverse-teacher V2 method (deeper, primary) · offline=itself
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-24-medhachimofficial-candidates.md (isolated catalog query + probe on magnet-v2 2026-12-24) · **Security:** REVIEWED narrow: local scripts, subprocess ffmpeg only, no network in scripts; catalog caution items excluded · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** query_skills.py --stats -> 662 skills (640 safe/22 caution) in 0.37s; reverse_video_probe decompose magnet-v2 -> 1 shot, static 100%, -13.7dB, BPM 113 in 143s (measured)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
