# Voice (English commercial): GPL-free G2P + homograph resolver TESTED_NARROW 78 (2026-12-26)

## Candidate
northlight-ai/gpl-free-multilingual-g2p-onnx (HF, rev 2df88f5, 2026-11-28,
Apache-2.0 LICENSE/NOTICE/LICENSES read; provenance CMUdict BSD, SLR34
Apache, WikipediaHomographData Apache, ELECTRA-small Apache; no GPL/CC-BY-SA
training data claimed). 3 int8 ONNX = 24.25MB total, sha256 pinned in test
dir. Publisher new/unknown (0 downloads at check) — isolated ONNX only, no
code executed beyond onnxruntime, factory lock unchanged.

## Why (gap)
phoneme_guard (2026-12-25) catches espeak heteronym defects only when a human
declares intended phonemes for 21 listed words. This model resolves 162
homographs from sentence context and emits Kokoro-alphabet phonemes directly,
and its word G2P is a GPL-free espeak replacement candidate.

## Head-to-head (same planted sentences as phoneme_guard defect class)
- Homograph context: 16/16 correct senses (read past/present, lead metal/verb,
  close verb/adj, bass fish/instrument, minute tiny/time, content adj/noun,
  record verb/noun, wind noun/verb) with correct Kokoro phonemes
  (read_past ɹˈɛd, lead_nou lˈɛd, close_vrb klˈOz...). espeak measured wrong
  on the non-default senses (read-past, lead-metal, close-verb, bass-fish,
  minute-adj, content-adj) in the 2026-12-25 benchmark.
- Word G2P: honey/nectar/evaporates/thickens/hexagon/temperature all correct
  US IPA; 0.09-0.18 s/word CPU here (vendor claims 3.6ms/word — not reproduced,
  still trivial vs render). Word-level heteronyms default to one sense
  (read ɹˈid) — context model is required, not optional.
- Vendor benchmarks (unverified): homograph macro 96.93% vs espeak 73.80 /
  misaki 90.51; EN OOV PER 14.72 vs espeak 16.04.

## Verdict
TESTED_NARROW 78 as heteronym auto-resolver feeding phoneme_guard declarations
(second opinion / auto-fill, human declaration still wins on conflict).
Not yet a full espeak replacement: sentence-level G2P assembly, numbers/units,
and OOV science terms untested; new publisher trust risk. Next: wire as
optional resolver in pre-check QA, measure on real reel scripts.
Artifacts: goal hidden_files/reels-tools-research/2026-12-26-0944-voice/
(test_g2p_homograph.py, pinned ONNX+JSON, README/LICENSE).
