#!/usr/bin/env python3
"""Model card guard (ours, MIT, stdlib): check a model manifest BEFORE
downloading/adopting it. Owner rules encoded: weights license is a
separate layer from code; non-commercial or UNKNOWN weights never get
commercial/in-app approval; size must fit available RAM on CPU; Arabic
must be explicit when required; stale/no-source = warning.
Usage: python3 model_guard.py manifest.json -> JSON, exit 1 on defect.
Manifest fields: name,type,params_b,size_gb,ram_gb,languages[],
license{code,weights,data},commercial_explicit,use(in_app|reels|external),
gpu_required,cpu_only,require_arabic,last_activity(YYYY-MM-DD),source_url
"""
import json, sys, datetime

NC = ("non-commercial", "noncommercial", "cc-by-nc", "cc by-nc", "-nc", "research only")
UNKNOWN = ("", "unknown", "noassertion", "none", "unstated", "tbd")

def check(m, today=None):
    today = today or datetime.date.today()
    defects, warnings = [], []
    lic = m.get("license") or {}
    weights = str(lic.get("weights", "")).strip().lower()
    code = str(lic.get("code", "")).strip().lower()
    use = m.get("use", "external")
    commercial_use = use in ("in_app", "reels")
    if not m.get("name"): defects.append("missing name")
    if not m.get("source_url"): warnings.append("no source_url (unverifiable origin)")
    if weights in UNKNOWN:
        (defects if commercial_use else warnings).append(
            "weights license UNKNOWN: no commercial/in-app approval")
    if any(x in weights for x in NC):
        defects.append(f"weights non-commercial ({lic.get('weights')}): rejected for our use")
    if commercial_use and not m.get("commercial_explicit"):
        defects.append("commercial use not explicitly allowed for weights")
    if use == "in_app" and any(x in code for x in ("gpl", "agpl")):
        defects.append("copyleft code shipped in app (external tool only)")
    size, ram = m.get("size_gb"), m.get("ram_gb")
    if size is None: warnings.append("size_gb unknown: cannot check CPU fit")
    elif ram and size > ram * 0.8:
        defects.append(f"size {size}GB > 80% of RAM {ram}GB: will swap/OOM on CPU")
    params = m.get("params_b")
    if params and size:
        bpp = size / params  # GB per 1B params ~ bytes/param
        if bpp > 2.2: warnings.append(f"{bpp:.1f} bytes/param: unquantized, prefer GGUF Q4/Q8")
        if bpp < 0.2: defects.append(f"{bpp:.2f} bytes/param: size/params inconsistent, verify manifest")
    if m.get("gpu_required") and m.get("cpu_only", True):
        defects.append("gpu_required but environment is CPU-only")
    if m.get("require_arabic"):
        langs = [str(x).lower() for x in m.get("languages", [])]
        if not any(x in ("ar", "ara", "arabic", "العربية") for x in langs):
            defects.append("Arabic required but not in declared languages")
    la = m.get("last_activity")
    if la:
        try:
            age = (today - datetime.date.fromisoformat(la)).days
            if age > 730: warnings.append(f"last activity {la} ({age}d): possibly abandoned")
        except ValueError:
            warnings.append(f"last_activity unparseable: {la}")
    else:
        warnings.append("last_activity unknown")
    return {"name": m.get("name"), "pass": not defects,
            "defects": defects, "warnings": warnings}

if __name__ == "__main__":
    m = json.load(open(sys.argv[1], encoding="utf-8"))
    r = check(m)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r["pass"] else 1)
