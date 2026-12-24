# Model guard + Pandoc resolution — 2026-12-24 (15:26 cycle, ai-models)

Capability 3 (licensed Arabic voice/model) + 1 (topic research models):
no model enters Reels/app before its weights license, size and Arabic
support are checked; previously this was manual card reading only.

## New: templates/ai-models/model_guard.py (ours, MIT, stdlib)
Manifest check before download/adoption: weights license separate layer
(UNKNOWN = no commercial/in-app approval, NC = defect), commercial must
be explicit, GPL/AGPL code in-app = defect, size >80% RAM = defect,
bytes/param inconsistency, gpu_required on CPU-only, Arabic required but
undeclared, stale/no-source warnings.
Simulation: 300 clean manifests 0 false positives; 9 planted defect
types (weights UNKNOWN/NC, no commercial explicit, GPL in-app, too big
for RAM, size/params inconsistent, GPU-on-CPU, no Arabic, missing name)
caught 50/50 each. Limit: synthetic; checks the declared card, not its
truth; model quality is a separate test.

## Resolved pending: pandoc TESTED 74 narrow
llama-cpp-python has no wheel for this platform and whisper.cpp release
lookup hit the unauthenticated GitHub API rate limit, so the oldest
lightly-testable pending was resolved instead (no excellent tool removed;
both stay UNDER_REVIEW). Isolated venv pypandoc-binary (170MB, deleted):
pandoc 3.9, Arabic Markdown -> HTML/plain/LaTeX preserved Arabic text,
0.018-0.041s each. GPL-2.0-or-later: external tool only, never bundle
in a sold app; Arabic RTL DOCX/PDF shaping still unmeasured.
Pending 68 -> 67, cap 68 -> 67.

## Discovery
github_stars ai-models: bare topic `llm` returned agent harnesses
(ECC/hermes-agent/firecrawl, 0/10 models) — topics fixed to
local-llm/gguf/text-to-speech; new top is registered
(MoneyPrinterTurbo/VoiceStudio/OpenMontage/llmfit) or voice-cloning
(GPT-SoVITS/VoxCPM/ChatTTS) — waitlist only, no addition.
daily_top_tools already updated today. Registry 239 -> 240.
