# Slot planner (highest-first 12:00/20:00 queue assignment) — rank #43 overall

- **ID:** `slot-planner-check` · **Type:** Tool · **Status:** TESTED · **Score:** 80
- **Domains:** reels, publishing-scheduling · **Evidence:** TESTED · **Last verified:** 2026-12-25
- **What it solves:** Assigns «الصور» >80 zero-defect English (Curious Every Day) Reels to 12:00/20:00 Asia/Amman slots, highest score first, skipping ledger-occupied and cancellation-pending slots, lead-time aware. Rejects <=80, non-«الصور» judge, defects, cross-language identity, paused Arabic identity (English-only order 2026-12-24, explicit paused_identities override only on reopening), same reel under two identities, already-scheduled. 85+ is the target, not the floor. schedule_gate validates one card, metadata_guard its text; this assigns the queue.
- **Official source:** https://github.com/moaz76943-creator/Saleem-AI-Capabilities-Hub
- **License:** MIT (ours) · **Commercial rights:** MIT, commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python) · **Hardware:** CPU trivial
- **Install:** none - stdlib script in repo
- **Recommended for:** before every scheduling run: plan queue, then schedule_gate per card, then native scheduling + proof
- **Avoid when:** as proof of scheduling - assignment is a plan, never a scheduled state
- **Known limitations:** planner only: does not schedule or publish; native platform scheduling + schedule_gate proof still required; identity map fixed to haltaalam_ar (paused by default, English-only 2026-12-24)/curious_en; reopening needs explicit paused_identities in input on owner order; new identity needs code change; ledger quality bounds it: unrecorded platform scheduling is invisible
- **Alternatives:** primary=manual FIFO slot picking (rejected: inverted priority, no defect filter) · secondary=postiz (UNDER_REVIEW; TikTok internal-tool audit rejection documented 2026-12-24) · offline=manual FIFO slot picking
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-slot-planner.md: planted sample 4/4 defects rejected (70/defects, cross-language, self-judge 95, same reel two identities); 94 before 86 (FIFO inverted); 20:00 same-day skipped inside 60m lead; instagram reel pushed off cancellation-pending slot; separate identity queues share clock slot; clean queue exit 0 | 2026-12-25 v1.1.0 head-to-head same 6 planted: old assigned paused ar94 + rejected eligible en82 (<85 stale floor); new 6/6 (en91 12:00, en82 20:00, en80/ar94-paused/en84-defect/en95-self rejected with reasons), clean queue exit 0, explicit reopen override exit 0 (benchmarks/RESULTS-2026-12-25-slot-planner-english80.md) | 2026-12-25 v1.2.0 accounts-registry gate head-to-head same planted queue+real accounts.json: old assigned blocked tiktok/pinterest, no-entry instagram/snapchat, unknown myspace, exit 0, clean reel pushed off 12:00 (1/4); new 4/4 (en88 12:00 verified, en90/en86/en84 rejected named reasons), no-registry plans marked unverified, 00:14 regression unchanged (benchmarks/RESULTS-2026-12-25-slot-planner-accounts.md) · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/publishing-scheduling/slot_planner.py queue.json -> assignments/rejected JSON (exit 1 if any rejected)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
