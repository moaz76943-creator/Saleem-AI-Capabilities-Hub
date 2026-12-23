#!/usr/bin/env python3
"""Append one real-usage record: log_usage.py <capability-id> <result> [note]
result: success|failure|partial. Only log actual use, never planned use."""
import datetime,json,os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv)<3 or sys.argv[2] not in ("success","failure","partial"):
    print(__doc__); sys.exit(2)
caps={c["id"] for c in json.load(open(os.path.join(ROOT,"registry/capabilities.json")))["capabilities"]}
if sys.argv[1] not in caps: print("unknown capability id"); sys.exit(2)
rec={"date":datetime.date.today().isoformat(),"id":sys.argv[1],"result":sys.argv[2],
     "note":" ".join(sys.argv[3:])}
with open(os.path.join(ROOT,"registry/usage_log.jsonl"),"a",encoding="utf-8") as f:
    f.write(json.dumps(rec,ensure_ascii=False)+"\n")
print(json.dumps(rec,ensure_ascii=False))
