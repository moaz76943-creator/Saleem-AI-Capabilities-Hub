# Slot planner (highest-first 12:00/20:00 queue assignment) — rank #43 overall

- **ID:** `slot-planner-check` · **Type:** Tool · **Status:** TESTED · **Score:** 80
- **Domains:** reels, publishing-scheduling · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Assigns «الصور» >=85 zero-defect Reels to 12:00/20:00 Asia/Amman slots, highest score first, separate Arabic/English identity queues, skipping ledger-occupied and cancellation-pending slots, lead-time aware. Rejects <85, non-«الصور» judge, defects, cross-language identity, same reel under two identities, already-scheduled. schedule_gate validates one card, metadata_guard its text; this assigns the queue.
- **Official source:** https://github.com/moaz76943-creator/Saleem-AI-Capabilities-Hub
- **License:** MIT (ours) · **Commercial rights:** MIT, commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python) · **Hardware:** CPU trivial
- **Install:** none - stdlib script in repo
- **Recommended for:** before every scheduling run: plan queue, then schedule_gate per card, then native scheduling + proof
- **Avoid when:** as proof of scheduling - assignment is a plan, never a scheduled state
- **Known limitations:** planner only: does not schedule or publish; native platform scheduling + schedule_gate proof still required; identity map fixed to haltaalam_ar/curious_en; new identity needs code change; ledger quality bounds it: unrecorded platform scheduling is invisible
- **Alternatives:** primary=manual FIFO slot picking (rejected: inverted priority, no defect filter) · secondary=postiz (UNDER_REVIEW; TikTok internal-tool audit rejection documented 2026-12-24) · offline=manual FIFO slot picking
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-slot-planner.md: planted sample 4/4 defects rejected (70/defects, cross-language, self-judge 95, same reel two identities); 94 before 86 (FIFO inverted); 20:00 same-day skipped inside 60m lead; instagram reel pushed off cancellation-pending slot; separate identity queues share clock slot; clean queue exit 0 · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/publishing-scheduling/slot_planner.py queue.json -> assignments/rejected JSON (exit 1 if any rejected)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
