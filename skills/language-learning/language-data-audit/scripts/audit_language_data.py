#!/usr/bin/env python3
"""Read-only audit of language-learning records. Never writes to the source."""
import argparse, csv, hashlib, json, os, sys
from collections import Counter

def load(path):
    if path.endswith(".jsonl"):
        return [json.loads(l) for l in open(path,encoding="utf-8") if l.strip()]
    if path.endswith(".csv"):
        return list(csv.DictReader(open(path,encoding="utf-8")))
    data=json.load(open(path,encoding="utf-8"))
    if isinstance(data,dict):
        for v in data.values():
            if isinstance(v,list): return v
        return [data]
    return data

def audit(path, images_dir=None, banned=(), id_f="id", word_f="word",
          trans_f="translation", image_f="image", rel_f="related_ids"):
    before=hashlib.sha256(open(path,"rb").read()).hexdigest()
    recs=load(path); issues=[]
    def add(kind,rid,detail): issues.append({"kind":kind,"id":rid,"detail":detail})
    ids=[str(r.get(id_f,"")) for r in recs]
    for rid,c in Counter(ids).items():
        if rid and c>1: add("duplicate_id",rid,f"appears {c} times")
    idset=set(ids)
    words=Counter()
    for r in recs:
        rid=str(r.get(id_f,"?"))
        for f in (id_f,word_f,trans_f):
            if not str(r.get(f,"")).strip(): add("missing_field",rid,f)
        w=str(r.get(word_f,"")).strip().lower(); t=str(r.get(trans_f,"")).strip()
        if w: words[(str(r.get("language","")),w)]+=1
        if w and t and w==t.lower(): add("translation_equals_source",rid,w)
        img=str(r.get(image_f,"")).strip()
        if img and images_dir and not os.path.exists(os.path.join(images_dir,img)):
            add("broken_image_ref",rid,img)
        if "image_id" in r and not str(r.get("image_id","")).strip():
            add("missing_field",rid,"image_id")
        if r.get("related_id") not in (None,"") and str(r.get("related_id")) not in idset:
            add("broken_relation_ref",rid,str(r.get("related_id")))
        rel=r.get(rel_f) or []
        if isinstance(rel,str): rel=[x.strip() for x in rel.split(";") if x.strip()]
        for target in rel:
            if str(target) not in idset: add("broken_relation_ref",rid,str(target))
        blob=" ".join(str(v) for v in r.values()).lower()
        for term in banned:
            if term.lower() in blob: add("banned_term",rid,term)
    for (lang,w),c in words.items():
        if c>1: add("duplicate_word",w,f"language={lang} appears {c} times")
    after=hashlib.sha256(open(path,"rb").read()).hexdigest()
    return {"records":len(recs),"issues":issues,
            "issue_counts":dict(Counter(i["kind"] for i in issues)),
            "source_unchanged":before==after}

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("data")
    ap.add_argument("--images-dir"); ap.add_argument("--banned",default="")
    a=ap.parse_args()
    r=audit(a.data,a.images_dir,[b for b in a.banned.split(",") if b])
    print(json.dumps(r,ensure_ascii=False,indent=1))
    sys.exit(0 if r["source_unchanged"] else 2)
