#!/usr/bin/env python3
"""Signal calibration gate (stdlib only, MIT, ours).

Question it answers: does a pre-publish signal we trust (hook syllables,
content words, first-frame fill, peer score, cuts/min...) actually predict
a real outcome on OUR published Reels (hook 2s retention, completion,
views)? Priors and rule scores are not proof; this backtests them.

Input CSV with header: id,age_days,outcome,<signal1>,<signal2>,...
  outcome  = real measured result per Reel (one column, name via --outcome)
  age_days = days since publish; rows younger than --min-age (default 14)
             are excluded as immature (reach still moving)
Every other numeric column is tested as a signal.
Per signal: Spearman rho vs outcome, two-sided permutation p-value
(seeded, deterministic), Benjamini-Hochberg q across signals.
Verdicts (fail-closed):
  INSUFFICIENT  n < --min-n (default 12 mature Reels) - no claim either way
  PREDICTIVE    q < 0.05 and |rho| >= 0.40 - keep using, direction shown
  UNPROVEN      anything else - do not gate production on this signal
No AI score, no scraping, no account access; platform exports only.
"""
import argparse, csv, json, math, random, sys

def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs); i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r

def pearson(a, b):
    n = len(a); ma = sum(a) / n; mb = sum(b) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return num / den if den else None

def spearman(x, y):
    return pearson(ranks(x), ranks(y))

def perm_p(x, y, rho, reps=2000, seed=42):
    rng = random.Random(seed); yr = ranks(y); xr = ranks(x)
    hits = 0
    for _ in range(reps):
        rng.shuffle(yr)
        r = pearson(xr, yr)
        if r is not None and abs(r) >= abs(rho):
            hits += 1
    return (hits + 1) / (reps + 1)

def bh(pvals):
    m = len(pvals); order = sorted(range(m), key=lambda i: pvals[i])
    q = [1.0] * m; prev = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        prev = min(prev, pvals[i] * m / rank)
        q[i] = prev
    return q

def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--outcome", default="outcome")
    ap.add_argument("--min-age", type=float, default=14)
    ap.add_argument("--min-n", type=int, default=12)
    a = ap.parse_args(argv)
    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows or a.outcome not in rows[0]:
        raise SystemExit(f"need header with '{a.outcome}' column")
    signals = [c for c in rows[0] if c not in ("id", "age_days", a.outcome)]
    mature, immature = [], 0
    for row in rows:
        try:
            age = float(row.get("age_days") or 0)
        except ValueError:
            age = 0
        if age < a.min_age:
            immature += 1
        else:
            mature.append(row)
    results = []
    for sig in signals:
        pairs = []
        for row in mature:
            try:
                pairs.append((float(row[sig]), float(row[a.outcome])))
            except (TypeError, ValueError):
                pass
        entry = {"signal": sig, "n": len(pairs)}
        if len(pairs) < a.min_n:
            entry.update(rho=None, p=None, verdict="INSUFFICIENT",
                         fix=f"need {a.min_n - len(pairs)} more mature Reels; claim nothing yet")
        else:
            x = [p[0] for p in pairs]; y = [p[1] for p in pairs]
            rho = spearman(x, y)
            if rho is None:
                entry.update(rho=None, p=None, verdict="UNPROVEN",
                             fix="constant signal or outcome; cannot predict anything")
            else:
                entry.update(rho=round(rho, 4), p=round(perm_p(x, y, rho), 4))
        results.append(entry)
    tested = [r for r in results if r.get("p") is not None]
    for r, q in zip(tested, bh([r["p"] for r in tested])):
        r["q_bh"] = round(q, 4)
        if q < 0.05 and abs(r["rho"]) >= 0.40:
            r["verdict"] = "PREDICTIVE"
            r["fix"] = "keep gating on it; direction " + ("higher=better" if r["rho"] > 0 else "lower=better")
        else:
            r["verdict"] = "UNPROVEN"
            r["fix"] = "do not gate production on this signal until it earns PREDICTIVE"
    print(json.dumps({"outcome": a.outcome, "mature_reels": len(mature),
                      "immature_excluded": immature, "min_n": a.min_n,
                      "signals": results}, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main(sys.argv[1:])
