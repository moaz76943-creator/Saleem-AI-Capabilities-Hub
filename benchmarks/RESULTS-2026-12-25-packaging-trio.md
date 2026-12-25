# hook/retention: packaging trio gate — title+cover+hook (2026-12-25)

## Live search (axis: hook/retention)
- ShahzaibAnwar/cliffhanger (MIT, 0 stars, created 2026-11-13, commit
  73b481a 2026-12-22): full faceless-explainer studio skill — scored
  hooks (17 formulas), title+cover pair check (package.mjs),
  scene-by-scene retention read (analytics.mjs), outlier ranking.
  Clone failed the execution-risk check, deleted unrun, documented
  no-add (UNDER_REVIEW cap 52/52 full). Defaults also conflict with
  our rules: music moods, flat hand-drawn look, ElevenLabs paid
  voice, GPU-first render. Head-to-head vs what we already run:
  youtube-agent-skill TESTED 76 (hook formulas + title/thumbnail
  lint + retention CSV), retention-exit-analyzer TESTED 78,
  hook_check (text+pixels+audio+beats, wider). Cliffhanger adds no
  measured advantage we can verify without running it; ONE lesson
  transfers: title+cover checked as a pair, not title alone.
- hookline (glama, Node niche research/outlier/hooks library):
  documented no-add — overlaps youtube-agent-skill outlier+hooks,
  platform data-source risk, no rendered-file gate.
- Virlo-AI/openshortform (MIT): free audit overlaps ours; the 17
  niche skills are paid per call — fails truly-free gate.
- udaysrinu/viral-video-analyzer (MIT): yt-dlp+Whisper+keyframes
  duplicate of our reverse-engineering pipeline, LLM-judged.
- genpark hook-retention scorer (glama): cannot deploy, synthetic
  telemetry score, no source artifact to test.
- 0xyz-exe/clipforge-ai (MIT): long-to-short clipper, not our
  production path; hook score = word-density heuristic.
- hsnmzhrr/hook-analyzer: already rejected 2026-12-25 07:14
  (license/window), no new evidence.

## Gap measured before fix
metadata_guard checked the title alone (empty/length/language/
hashtags/banned/duplicate). It never saw cover_text or hook: a cover
repeating the title verbatim, a 12-word cover, a vague-stacked
title and an ALL-CAPS title all PASSED (planted 6/6 blind). No real
card in the scheduling ledger or publisher queue carries cover_text
yet — packaging was never recorded, so the trio was never gated.

## Fix: metadata_guard packaging trio (templates/publishing-scheduling)
When the card carries cover_text/hook (legacy cards unchanged):
- cover >6 words = defect (unreadable at grid size).
- cover with no concrete word = defect.
- title/cover content-word overlap >=0.60 = defect (cover must add
  angle/number/contrast, not repeat the title).
- >=2 vague words (amazing/incredible/shocking/secret/trick...) and
  <2 concrete title words = defect.
- title ALL-CAPS ratio >0.6 (>=4 words) = defect.
- title sharing no concrete word with hook = warning.
Metrics: cover_words, title_cover_overlap, vague_words, caps_ratio.

## Head-to-head, same planted sample (test_packaging.py, goal
## hidden_files reels-tools-research/2026-12-25-1614-hook)
- 6 defect cards: old PASS 6/6 blind -> new FAIL 6/6 named
  (overlap 1.00 x3, cover 12 words, vague x5/0 concrete, caps 1.00).
- 4 good cards (number cover, legacy no-cover, domino declarative,
  Arabic trio): PASS both, no false fire.
- Real example title from reels-auto-publisher README ("Why does
  honey fold like a rope?"): PASS, vague 0, caps 0.
- Registry 302 validate OK; golden 9 pass; unit tests 47/48 with 1
  pre-existing unrelated failure (3d-motion domain missing from
  github_stars TOPICS) — fixed same cycle, that test now passes.

Factory lock unchanged; gate runs pre-scheduling on the card.
Next axis: editing/transitions.
