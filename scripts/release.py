#!/usr/bin/env python3
"""Stable/development release manifests + instant rollback (dry-run default).
stable = manifest of registry hash/count/statuses; rollback restores registry from a saved snapshot copy."""
import argparse,hashlib,json,pathlib,shutil,sys
root=pathlib.Path(__file__).resolve().parent.parent
def manifest():
 p=root/'registry/capabilities.json'; d=json.loads(p.read_text()); caps=d['capabilities']
 import collections
 return {'channel':'stable','date':'2026-12-23','registry_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
 'capabilities':len(caps),'statuses':dict(collections.Counter(c['current_status'] for c in caps)),
 'approved':sorted(c['id'] for c in caps if c['current_status']=='APPROVED')}
if __name__=='__main__':
 ap=argparse.ArgumentParser(); ap.add_argument('cmd',choices=['snapshot','check','rollback']); ap.add_argument('--apply',action='store_true'); a=ap.parse_args()
 rel=root/'releases'; rel.mkdir(exist_ok=True)
 if a.cmd=='snapshot':
  m=manifest(); (rel/'stable-manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=1))
  shutil.copy(root/'registry/capabilities.json',rel/'stable-capabilities.json'); print(json.dumps(m,ensure_ascii=False))
 elif a.cmd=='check':
  m=json.loads((rel/'stable-manifest.json').read_text()); cur=manifest()
  print('stable',m['registry_sha256'][:12],m['capabilities'],'current',cur['registry_sha256'][:12],cur['capabilities'],'same' if m['registry_sha256']==cur['registry_sha256'] else 'DIFFERS (development ahead)')
 else:
  src=rel/'stable-capabilities.json'
  if not a.apply: print('DRY-RUN rollback: would restore registry/capabilities.json from releases/stable-capabilities.json; rerun with --apply'); sys.exit(0)
  shutil.copy(root/'registry/capabilities.json',rel/'pre-rollback-capabilities.json'); shutil.copy(src,root/'registry/capabilities.json')
  print('rolled back; previous saved releases/pre-rollback-capabilities.json; now run generate+validate+tests')
