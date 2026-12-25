# RESULTS 2026-12-25 — scheduling floor raised to >=85 in all three gates

Saleem 2026-12-25 22:15 (autonomous override) raised the queueing bar to
judge >=85 + zero Sev-0 + deterministic gate on the same hash. Audit found
all three scheduling gates still enforcing the old >80 floor, so a Reel
scored 81-84 by «الصور» would have passed every gate and been queued —
directly against the latest order.

Live search (github_stars publishing-scheduling): mixpost (registered,
DEPRECATED) plus trypost/postiz-cheap/openpost/brightbean — all the same
self-hosted token-custody class as Postiz with the same OAuth/audit wall,
narrower than our proven official-API publisher, none with a judge/hash
gate. Documented no-add in discovery_seen; no new candidate adopted.

Fix, same planted sample before/after
(hidden_files/reels-tools-research/2026-12-25-2314-scheduling/test_score_floor85.py):
- publisher validate_meta: 81 PASS, 84 PASS (defect) -> both rejected; 85/90 pass.
- slot_planner plan(): 81/84/84.5 assigned-eligible -> rejected; 85 assigned.
  MIN_SCORE_EXCLUSIVE=80 replaced by MIN_SCORE=85 exact bound.
- schedule_gate: score <85 rejected; boundary test updated 84 fail / 85 pass;
  full suite 11 tests OK.
Registry unchanged; no publishing attempted.
