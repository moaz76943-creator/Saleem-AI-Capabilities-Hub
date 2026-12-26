# RESULTS 2026-12-26 — top-discovery / watermark+card+waitlist gate, shlink

Capability served: (1) topic/tool research that earns a test slot — the
exceptional list must never spend the one test slot on a tool that is not
truly free now, watermark-free and card-free in our use.

- Defect (planted sample, same 5 items before/after): a watermarked-export
  editor, a credit-card-required editor, a waitlist/closed-beta tool and a
  proprietary/all-rights-reserved editor (all MIT SPDX) passed
  `daily_top_tools.filter_candidates` as exceptional. Before: 4/4 noise
  kept beside the clean "no watermark" control.
- Fix: BAD phrases watermarked / a watermark / with watermark / credit
  card / waitlist / closed beta / proprietary / all rights reserved —
  phrases, not bare "watermark", so "no watermark" still passes. After:
  only the clean control kept (bad_keyword=4). Locked by
  `DailyTopGate.test_watermark_card_waitlist_proprietary_filtered`.
  Limit: phrase gate only — clean wording over a watermarked/card funnel
  still needs the license-layers + install audit before any adoption.
- Simulation this cycle: simulate.py 1 round workers=2, 16 trials in
  91.6s, best proxy variant (motion+scene_change, hook_delay 0, silence 0)
  capped 40 by repeated-shot on the synthetic proxy — current ffmpeg line
  stays primary, no production claim. Accumulated 162 trials.
- Pending resolved before any addition: shlink UNDER_REVIEW →
  EXPERIMENTAL unscored (oldest resolvable; audar-tts stays on its human
  listening gate). Connector audit only, no code executed: 5,499 stars,
  MIT (verified 2026-12-23), HEAD 010f459 "Drop support for PHP 8.4"
  2026-12-20. No PHP in this VM, so redirect/stats/external-calls
  unmeasured; plain full URLs with UTM stay primary (short links risk
  spam flags in outreach, visitor stats are personal data). Retest with
  pinned PHP 8.5+ isolated. Excellent tool, kept not removed for non-use.
  Pending 38→37, WIP cap 38→37.
- Discovery: github_stars top-discovery = awesome lists only, no
  candidate serving the five capabilities; daily_top_tools: nothing
  exceptional (known=11, documented_no_add=4, bad_keyword=2). No new
  UNDER_REVIEW.
