#!/usr/bin/env python3
"""Arabic topic/hook dedupe flagger (capability 1: topic research).

Measured 2026-12-23 (benchmarks/RESULTS-2026-12-23-e5-topic-dedupe.md):
multilingual-e5-small qint8 ONNX, `query: ` prefix both sides, AUC 0.833
on 4 paraphrase vs 6 different-topic Arabic hook pairs; char-3gram+word
baseline AUC 0.292 (shared question words fool it). Hard negative warning:
same-object different-question scored 0.906 = paraphrase level, so this
tool only FLAGS pairs >= threshold for human/model review - it never
auto-rejects a topic. Without model files it falls back to the baseline
and says so (weaker; do not trust its silence).

Usage:
  python3 topic_dedupe.py "لماذا يطفو الزيت؟" "سبب بقاء الزيت فوق الماء" \
      --model model_qint8.onnx --tokenizer tokenizer.json
Model: intfloat/multilingual-e5-small (MIT weights), onnx/model_qint8_avx512_vnni.onnx
sha256 dd476dd0c2514e9b... (118,346,824 B) + onnx/tokenizer.json.
Deps for model path only: onnxruntime==1.23.2 tokenizers==0.22.1 numpy.
"""
import argparse, collections, math, re, sys

THRESHOLD = 0.89  # best accuracy 0.80 on the 2026-12-23 sample; review flag only


def char_sim(a, b):
    def vec(s):
        s = re.sub(r"[^\w ]", "", s)
        return collections.Counter([s[i:i + 3] for i in range(len(s) - 2)] + s.split())
    va, vb = vec(a), vec(b)
    num = sum(va[k] * vb[k] for k in set(va) & set(vb))
    den = math.sqrt(sum(v * v for v in va.values()) * sum(v * v for v in vb.values())) or 1
    return num / den


def e5_sim(a, b, model, tokenizer):
    import numpy as np, onnxruntime as ort
    from tokenizers import Tokenizer
    tok = Tokenizer.from_file(tokenizer)
    tok.enable_padding(); tok.enable_truncation(128)
    enc = tok.encode_batch(["query: " + a, "query: " + b])  # query/query measured best
    ids = np.array([e.ids for e in enc], dtype=np.int64)
    mask = np.array([e.attention_mask for e in enc], dtype=np.int64)
    sess = ort.InferenceSession(model, providers=["CPUExecutionProvider"])
    feeds = {"input_ids": ids, "attention_mask": mask}
    if "token_type_ids" in [i.name for i in sess.get_inputs()]:
        feeds["token_type_ids"] = np.zeros_like(ids)
    out = sess.run(None, feeds)[0]
    m = mask[:, :, None].astype(np.float32)
    emb = (out * m).sum(1) / np.clip(m.sum(1), 1, None)
    emb = emb / np.linalg.norm(emb, axis=1, keepdims=True)
    return float(emb[0] @ emb[1])


def verdict(sim, threshold=THRESHOLD):
    return "REVIEW_DUPLICATE" if sim >= threshold else "DISTINCT"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a"); ap.add_argument("b")
    ap.add_argument("--model"); ap.add_argument("--tokenizer")
    ap.add_argument("--threshold", type=float, default=THRESHOLD)
    args = ap.parse_args()
    if args.model and args.tokenizer:
        sim, method = e5_sim(args.a, args.b, args.model, args.tokenizer), "e5-qint8"
    else:
        sim, method = char_sim(args.a, args.b), "char-baseline(fallback,weak)"
    print(f"sim={sim:.3f} method={method} verdict={verdict(sim, args.threshold)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
