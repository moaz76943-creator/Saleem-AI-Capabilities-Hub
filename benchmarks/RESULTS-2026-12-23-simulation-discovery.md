# Simulation discovery A/B — 2026-12-23 18:26 cycle

Capability served: (5) real retention measurement groundwork + (4) meaning
change every ~2s. Effect measured: discovery relevance and a resolved
pending candidate, not views.

## github_stars relevance (same query shape, stars>1000, pushed<1y)
- Before: domain simulation -> topics[0]="simulation" only (extra topics
  were dead config): 0/15 relevant (physics engines, games, mouse macro).
  With benchmarking merged: top-10 dominated by HTTP load tools.
- After: topics video-analysis/shot-analysis/scene-detection, all queried,
  merged, deduped by repo: 6/6 relevant (rea-video, PySceneDetect,
  VideoPipe, claude-real-video, claude-video-vision, reelbench-skills).
- Regression test: GithubStarsTopics now asserts simulation topics and
  parse() dedupe keeping max stars.

## Candidate verdicts (source-verified 2026-12-23, stars = signal only)
- reelbench-skills: Apache-2.0, 1,299 stars, node>=18+ffmpeg, no npm deps,
  no API keys; shot table + 15 quality gates + motion curve. Added
  UNDER_REVIEW unscored. Paid Reelbench Studio excluded.
- VideoPipe (Apache-2.0, 3,016): CV+mLLM framework, heavier, overlaps
  rea-video/pyscenedetect; not added.
- claude-real-video / claude-video-vision (MIT): need LLM vision session;
  overlaps our critique+aHash; not added.

## Pending resolved before adding: transformers TESTED 70 (narrow)
Isolated /tmp venv, transformers==4.57.3, 237MB, no torch (models
unavailable). AutoTokenizer multilingual-e5-small (MIT weights), 4 Arabic
hooks: 13-15 tokens/5-word hook, ~0.5ms/hook encode, RAM 432MB, first
load+download 29.4s. Our onnxruntime e5 path (TESTED 74) stays primary.
Env deleted. Oldest pending audar-tts remains an excellent candidate
(human listening gate), not removed for non-use.

## Card defect fixed
moneyprinterturbo/transformers known_limitations/recommended_uses were
copy-pasted from hyperframes (Node/Chrome). Corrected from original
source: MoneyPrinterTurbo free path = custom script/Ollama + local
materials + no BGM; sponsored paid providers excluded.
