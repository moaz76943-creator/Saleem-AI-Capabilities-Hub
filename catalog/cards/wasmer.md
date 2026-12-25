# Wasmer (WebAssembly runtime) — rank #112 overall

- **ID:** `wasmer` · **Type:** Tool · **Status:** TESTED · **Score:** 72
- **Domains:** engineering, automation, quality-gates · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** مشغّل WebAssembly محلي MIT: يشغّل وحدات وحزم Wasm/WASIX معزولة بلا صلاحيات نظام إلا ما يُمنح صراحة؛ بديل عزل للأدوات بصيغة Wasm فقط.
- **Official source:** https://wasmer.io/
- **License:** MIT (LICENSE verified inside official 7.6.0 tarball 2026-12-24) · **Commercial rights:** allowed (MIT) for local runtime; Wasmer Edge hosted Hobby is non-commercial only - excluded, never used · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT · weights=n/a · data=n/a · audio=n/a · fonts=n/a · service=Edge excluded (Hobby non-commercial, Pro paid)
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU only; binary 218MB measured, tarball 316MB - heavy; python wasmer package NOT available on this platform (measured ImportError)
- **Install:** Official pinned tarball in isolated dir only (tested 2026-12-24, removed after test); never curl|sh
- **Recommended for:** running untrusted Wasm-packaged tools with zero host imports; portable wasm utilities where native install is risky
- **Avoid when:** general tool sandboxing; Wasmer Edge hosting for commercial work; unaudited registry packages
- **Known limitations:** 218MB binary heavy vs purpose; only Wasm workloads - does not sandbox general Python/Node tools (our run-sandboxed stays primary); python package unavailable on this platform; Edge hosted free tier non-commercial - banned for us
- **Alternatives:** primary=run-sandboxed local isolation (current, general files, narrower) · secondary=subprocess + timeout + isolated venv (current) · offline=itself after download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-24-ahmedyahia6-candidates.md (isolated binary run + isolation probe 2026-12-24) · **Security:** REVIEWED narrow: MIT, official release, pure-module isolation measured; WASIX/registry surface unaudited - excluded until per-package audit · **Next review:** 2026-12-31
- **Last activity:** 2026-12-04 · **Example:** wasmer run add.wat --invoke add 40 2 -> 42 in 0.196s (measured); module importing env.system blocked: unknown import, exit 1 (measured)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
