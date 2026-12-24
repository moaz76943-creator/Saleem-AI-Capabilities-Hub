# GitIngest (repo to LLM digest, local CLI) — rank #103 overall

- **ID:** `gitingest` · **Type:** Tool · **Status:** TESTED · **Score:** 74
- **Domains:** engineering, research, quota-tokens · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** يحول repo أو مجلداً محلياً إلى ملف نص واحد (شجرة+محتوى+تقدير توكن) جاهز لنموذج بلا وصول للمستودع. CLI محلي فقط عندنا.
- **Official source:** https://github.com/coderamp-labs/gitingest
- **License:** MIT (LICENSE verified in clone 2026-12-24) · **Commercial rights:** allowed (MIT); digested code keeps own license · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT · weights=n/a · data=digested repo keeps own license · audio=n/a · fonts=n/a · service=hosted gitingest.com third-party - excluded for private
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local CLI; hosted site sends code/token to third party - forbidden for private
- **Platforms:** Linux, macOS, Windows · **Hardware:** CPU only; digest size is the limit (100k tokens for click/src measured)
- **Install:** pip install gitingest pinned in isolated venv (tested from source clone 2026-12-24)
- **Recommended for:** hand small public repo to external LLM in one file; token-size estimate before sending code
- **Avoid when:** private code via hosted site; daily code search (rg); sending digest without human secret review
- **Known limitations:** digest huge: 100.1k tokens for click/src - rg wins daily search; source quiet since 2025-08-16; token count estimate; hosted site = code to third party, never private
- **Alternatives:** primary=rg/ast-grep/tokei local (faster, targeted) · secondary=repomix (DEPRECATED, wider secretlint/compression, untested) · offline=itself local CLI
- **Fallback:** Keep clone+rg discipline; digest only for external-model handoff. · **Rollback:** Remove isolated venv install.
- **Test results:** benchmarks/RESULTS-2026-12-24-github-tricks.md (isolated venv; rg 0.018s vs digest 100.1k tokens same question; synthetic .env/gitignored leak 0/0) · **Security:** REVIEWED narrow: MIT, local CLI, gitignore/.env exclusion measured 0/0 synthetic; hosted route excluded; human review digest before sending · **Next review:** 2026-12-31
- **Last activity:** 2025-08-16 ⏳خاملة (لا تحديث >12 شهراً) · **Example:** gitingest path/to/repo -o digest.txt (tested click/src: 8.4s, 18 files, 444830 chars, est 100.1k tokens)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
