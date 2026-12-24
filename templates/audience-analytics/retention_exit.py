#!/usr/bin/env python3
"""Retention-curve exit-point analyzer (stdlib only, MIT, ours).

Input CSV: second,retention  (retention 0..1 or 0..100, header optional)
Usage: retention_exit.py curve.csv [curveB.csv]
Reports hook retention at 2s, completion, mean retention (AUC/duration),
largest 1-step drop and largest 3s-window drop (= viewer exit point to fix),
and A/B winner by mean retention + completion. Platform exports only;
no scraping, no account access. Synthetic validation in benchmarks/.
"""
import csv, json, sys

def load(path):
    pts=[]
    with open(path, newline='', encoding='utf-8-sig') as f:
        for row in csv.reader(f):
            if len(row)<2: continue
            try: s=float(row[0]); r=float(row[1])
            except ValueError: continue
            if r>1.5: r/=100.0
            pts.append((s,min(max(r,0.0),1.5)))
    pts.sort()
    if len(pts)<3: raise SystemExit(f"need >=3 points, got {len(pts)}")
    return pts

def at(pts,t):
    if t<=pts[0][0]: return pts[0][1]
    for (s0,r0),(s1,r1) in zip(pts,pts[1:]):
        if s0<=t<=s1:
            return r0 if s1==s0 else r0+(r1-r0)*(t-s0)/(s1-s0)
    return pts[-1][1]

def analyze(pts):
    dur=pts[-1][0]-pts[0][0]
    auc=sum((r0+r1)/2*(s1-s0) for (s0,r0),(s1,r1) in zip(pts,pts[1:]))
    drops=[(r0-r1,s0,s1) for (s0,r0),(s1,r1) in zip(pts,pts[1:])]
    big=max(drops)
    win=max(((at(pts,s)-at(pts,s+3),s) for s,_ in pts if s+3<=pts[-1][0]),default=(0,pts[0][0]))
    gaps=sorted(s1-s0 for (s0,_),(s1,_) in zip(pts,pts[1:]))
    warn="sparse points: export per-second retention; exit window is interpolated" if gaps[len(gaps)//2]>2 else None
    return {"warning":warn,"duration_s":round(dur,2),"hook_2s_retention":round(at(pts,pts[0][0]+2),4),
      "completion_retention":round(pts[-1][1],4),"mean_retention":round(auc/dur,4) if dur else 0,
      "biggest_step_drop":{"drop":round(big[0],4),"from_s":big[1],"to_s":big[2]},
      "exit_window_3s":{"drop":round(win[0],4),"starts_s":win[1]},
      "fix_first": f"scene at {win[1]:.0f}-{win[1]+3:.0f}s loses {win[0]*100:.1f}pts; change meaning/hook there, retest"}

def main(argv):
    if not argv: raise SystemExit(__doc__)
    out={p:analyze(load(p)) for p in argv}
    if len(argv)==2:
        a,b=(out[p] for p in argv)
        sa=a["mean_retention"]+a["completion_retention"]; sb=b["mean_retention"]+b["completion_retention"]
        out["winner"]=argv[0] if sa>sb else argv[1] if sb>sa else "tie"
        out["winner_margin"]=round(abs(sa-sb),4)
    print(json.dumps(out,ensure_ascii=False,indent=1))

if __name__=="__main__": main(sys.argv[1:])
