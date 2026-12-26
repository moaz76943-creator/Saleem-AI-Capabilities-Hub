# RESULTS 2026-12-26 hook-payoff closure (hook/retention axis)

Live search: chaladshop/hookbench (MIT, 0 stars, created 2026-12-21,
pushed 2026-12-24) already documented 2026-12-25, verdict stands.
Capafy Shorts Hook & Retention QA ($9.99) and SkillHQ
shorts-hook-retention-audit-v3 (EUR5) rejected paid; Hooklayer
score_hook rejected credits/paid API; youtube-transcript-hook MCP
(remote server, pattern score on uploaded URL) documented no-add --
remote custody + score vs our defect-only local gates;
oyi77/short-form-hook-lab documented no-add (five text heuristics
overlap hook_text_defects, no script/payoff view). WIP cap 44/44
full anyway; no registry addition.

Gap: every hook gate saw the opening only. A script could pass all
of them while abandoning the hook's subject (promise never closed =
bait, kills loop/share) or while sentence 2 merely restated the
hook (2-5s value window wasted). metadata_guard checks title<->hook
overlap, not hook<->script closure.

Applied independently in templates/hook-2s/hook_check.py
(hook_payoff_defects, wired into --script):
- Defect: zero hook content stems reappear in the script's second
  half (narrow by design: synonyms/pronouns cannot false-fire --
  one returning stem passes).
- Defect: sentence 2 content overlap with hook >=80% (restatement).
- Metrics: hook_payoff_closure, hook_sentence2_overlap.

Head-to-head (same scripts, before vs after):
- Planted bait (honey hook, bee-colony body): old 0 defects blind
  -> new FAIL closure 0.00.
- Planted restatement line 2: old 0 -> new FAIL overlap 100%.
- Real GOLDEN honey script: 0 defects, closure 0.67, overlap 0.33.
- Synonym payoff (ice/bottle, payoff via "frozen bottle"): PASS,
  closure 0.25. Short script (<4 sentences): skipped, no verdict.
Registry 307 unchanged, validate OK, 55 tests OK. Factory lock
unchanged. Limits: English stems only (Arabic scripts skipped by
the <2-stem guard); closure proves the subject returns, not that
the answer is satisfying -- that stays the Gemini/human gate.
