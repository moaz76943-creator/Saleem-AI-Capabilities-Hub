# Critique hard-fail score caps on a real Reel + llmlingua license audit (2026-12-25, 09:26 cycle)

Capability served: (5) real measurement / fix at the viewer's exit point,
and (2) a first-2s hook that is actually seen. Question: what do I need
for a million-view Reel? A pre-schedule gate whose score can never reward
the exact defects that kill the hook.

## Gap measured before fix (real content, not synthetic proxy)
First 6s of today's real Reel `soda-shake-en-v1.mp4` (1080x1920, 29.63s)
plus three planted-defect variants of the same 6s, scored by
`scripts/reels_critique.py`:

| variant | defects found | score_proxy before |
|---|---|---|
| original 6s | static hook (distance 5), dead zone 0-6.07s, too few semantic changes | 40 |
| black first 0.5s | black first frame, dead zone 2.0-6.07s | **55** |
| no audio stream | no audio + original's defects | 25 |
| frozen first 2s | freeze from 0s + original's defects | 20 |

The black-hook variant outscored the original by 15: black->scene is a
huge aHash distance, so hook_motion jumped 5->31 and a fake semantic
change appeared at 2.0s, erasing the static-hook and too-few-changes
defects. The defect was listed, but the score rewarded it — any ranking
or threshold on score_proxy alone would prefer the broken file.

## Fix + after (same sample)
Hard-fail caps in `reels_critique.py`, reported as `score_caps`:
no audio stream <=20, black/near-black first frame (mean<12) <=20,
freeze starting <0.5s <=20, true-peak clipping >-1.0 dBTP <=40.
After: original 40 (no cap, no false fire), black 55->20, silent 25->20,
frozen 20. Locked by assertions in
`tests/test_skills.py::CritiqueSilentClipBlackHook`.
Limit: score_proxy is still a defect-count proxy, not retention; caps
only stop hard defects from winning. The original's own verdict stands:
static hook + 6s dead zone on a real Reel is the production gap.

## Pending resolution: llmlingua UNDER_REVIEW -> EXPERIMENTAL (unscored)
Oldest resolvable pending audited: code MIT (verified 2026-12-23);
weights license was the open gate. Verified 2026-12-25 on the official
Hugging Face model cards: `microsoft/llmlingua-2-xlm-roberta-large-
meetingbank` (559M params, 2.2GB) is MIT, commercial use allowed;
the bert-base-multilingual variant card declares Apache-2.0.
Local test honestly blocked: no torch/onnxruntime in this environment
and ~1.7GB RAM available vs 2.2GB weights. EXPERIMENTAL with no score
and no adoption claim, same precedent as maestro/mcp-inspector.
Revisit only via the bert-base variant in an isolated env, with a
numbers/diacritics diff check (compression may drop critical details).

## rea-video audit (deferred from 08:26 cycle, connector read-only)
@f5226ae: ~55 Python modules under `rea_video/` (cli.py 78KB,
generation.py 96KB, packaging.py 115KB), `scripts/install_skill.sh`
shell installer, and `vlm.py`/`gemini.py`/`claude_reader.py` vision-LLM
modules. Apache-2.0, pushed 2026-12-24, 21,709 stars (discovery only).
Not executed: unaudited code volume + vision-LLM dependence means no
deterministic standalone test here. Stays UNDER_REVIEW unscored;
limitations updated in the registry card.

## Live discovery (simulation domain)
`github_stars.py --domain simulation`: rea-video / PySceneDetect /
reelbench-skills registered; VideoPipe / claude-real-video /
claude-video-vision documented no-add since 2026-12-23 (heavy or
LLM-vision duplicates of our critic). No addition.
`daily_top_tools.py`: nothing exceptional; filtered
duplicate=2 known=11 bad_keyword=2 unclear_license=1 documented_no_add=4.

Registry 293; UNDER_REVIEW 57->56, cap 57->56.
