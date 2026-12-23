# multilingual-e5-small qint8 — Arabic topic dedupe A/B (2026-12-23, cycle 17:26)

Capability 1 (topic research) + 5 (measurement). Question: can a free local
embedding flag duplicate Arabic Reel topics reworded, better than keyword overlap?

## Setup (isolated, pinned)
- Model: intfloat/multilingual-e5-small, MIT weights (HF card), file
  `onnx/model_qint8_avx512_vnni.onnx` 118,346,824 B sha256 dd476dd0c2514e9b…,
  `onnx/tokenizer.json` 17,082,730 B. CPU here has AVX512 VNNI.
- venv /tmp only: onnxruntime==1.23.2, tokenizers==0.22.1, numpy==1.26.4 (267MB).
  Mean pooling + L2 normalize, max_len 128. Deleted after test; no production install.
- Sample: 10 Arabic hook pairs = 4 same-topic paraphrases + 6 different-topic
  (4 hard negatives sharing object/question words, 2 unrelated). Same sample both methods.
- Baseline (current method): char-3gram + word cosine, stdlib.

## Results
| method | paraphrase mean | different mean | margin | AUC | best-threshold acc |
|---|---|---|---|---|---|
| char3gram+word | 0.246 | 0.364 | -0.117 | 0.292 | 0.60 |
| e5 qint8 `query:` both | 0.896 | 0.847 | +0.049 | 0.833 | 0.80 @0.89 |

- Misuse check before verdict: no prefix AUC 0.667, `passage:` AUC 0.542 —
  `query:`/`query:` is the correct setting for symmetric dedupe.
- Speed: load 1.54s, embed 14 texts 0.38s (~27ms/text), dim 384, peak RAM ~550MB.
- Failure mode (measured): hard negative "لماذا يتمدد الحديد عند تسخينه؟" vs
  "لماذا يصدأ الحديد في الهواء الرطب؟" scored 0.906 — same-object different-question
  looks like a paraphrase. Semantic closeness ≠ same topic.

## Verdict
TESTED 74/100 narrow scope: duplicate *flagger* for human/model review at
threshold 0.89 (`templates/ai-models/topic_dedupe.py`), never auto-reject.
Beats keyword baseline decisively on reworded duplicates (AUC 0.833 vs 0.292),
MIT weights allow commercial/in-app use, CPU-cheap. Limits: 10-pair sample only,
hard negatives need review, AVX512-VNNI file (other CPUs: fp32 onnx 470MB untested),
training-data license UNKNOWN (weights MIT is the operative layer for use).
Next: larger labeled hook set from real published/scheduled topics + retention
correlation (capability 5) before any threshold hardening.
