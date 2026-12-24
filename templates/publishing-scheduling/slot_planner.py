#!/usr/bin/env python3
"""Slot planner for approved Reels (ours, MIT, stdlib only).

schedule_gate.py validates ONE card; metadata_guard.py validates its text.
Nothing assigned the queue: which approved Reel gets which 12:00/20:00
Asia/Amman slot, highest «الصور» score first, per identity, without
colliding with the scheduling ledger. Manual FIFO assignment put a 86
before a 94, reused a slot still occupied by a cancellation-pending
<85 Reel, and cross-scheduled an English Reel into the Arabic queue.

Input JSON: {"now": iso, "lead_minutes": 60, "horizon_days": 14,
  "reels": [{"reel_id","identity","language","score","zero_defects",
             "judge","platforms":[...]}],
  "ledger": [rows like SCHEDULING-LEDGER.jsonl: reel_id, identity,
             scheduled_slot, platforms:{p:{status}}}]}
Identity -> language is fixed: haltaalam_ar=ar, curious_en=en.
Occupying ledger statuses block their slot for that identity+platform.
A reel is assigned ONE slot shared by all its platforms (same moment
everywhere, per standing rule); the slot must be free on every platform.
Output JSON: assignments (highest first), rejected with reasons, blocked
slots. Exit 1 if any input reel was rejected (fail-closed reporting),
0 only when every reel was assigned cleanly.
"""
import json, sys
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

AMMAN = ZoneInfo("Asia/Amman")
IDENTITY_LANG = {"haltaalam_ar": "ar", "curious_en": "en"}
OCCUPYING = {"scheduled", "scheduled_cancellation_pending", "proof_recorded"}
JUDGES = {"الصور", "الصور 2"}
SLOT_HOURS = (12, 20)


def parse_dt(v):
    if not isinstance(v, str):
        return None
    s = v.strip().replace("Asia/Amman", "").strip()
    try:
        d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=AMMAN)
    return d.astimezone(AMMAN)


def occupied(ledger):
    """{(identity, platform, slot_iso): (reel_id, status)} + already-scheduled reels."""
    occ, done = {}, set()
    for row in ledger or []:
        slot = parse_dt(row.get("scheduled_slot") or row.get("scheduled_at"))
        if slot is None:
            continue
        for plat, info in (row.get("platforms") or {}).items():
            status = (info or {}).get("status", "")
            if status in OCCUPYING:
                occ[(row.get("identity"), plat.lower(), slot.isoformat())] = (
                    row.get("reel_id"), status)
                done.add((row.get("reel_id"), plat.lower()))
    return occ, done


def plan(data):
    now = parse_dt(data.get("now")) or datetime.now(AMMAN)
    lead = timedelta(minutes=int(data.get("lead_minutes", 60)))
    horizon = now + timedelta(days=int(data.get("horizon_days", 14)))
    occ, done = occupied(data.get("ledger"))
    rejected, eligible, seen = [], [], {}
    for r in data.get("reels") or []:
        rid, ident = r.get("reel_id"), r.get("identity")
        why = []
        if not rid or ident not in IDENTITY_LANG:
            why.append(f"unknown identity {ident!r}")
        elif r.get("language") != IDENTITY_LANG[ident]:
            why.append(f"language {r.get('language')!r} != identity {ident} "
                       f"({IDENTITY_LANG[ident]}) cross-schedule")
        if r.get("judge") not in JUDGES:
            why.append(f"judge {r.get('judge')!r} is not «الصور»")
        if not isinstance(r.get("score"), (int, float)) or r["score"] < 85:
            why.append(f"score {r.get('score')!r} < 85")
        if r.get("zero_defects") is not True:
            why.append("zero_defects is not true")
        if rid in seen and seen[rid] != ident:
            why.append(f"same reel under two identities ({seen[rid]} + {ident})")
        elif rid in seen:
            why.append("duplicate reel_id in queue")
        seen.setdefault(rid, ident)
        plats = [str(p).lower() for p in (r.get("platforms") or [])]
        if not plats:
            why.append("no platforms")
        already = [p for p in plats if (rid, p) in done]
        if already:
            why.append(f"already scheduled on {','.join(already)} (ledger)")
        (rejected if why else eligible).append(
            {"reel_id": rid, "identity": ident, "reasons": why} if why
            else {**r, "platforms": plats})
    # Highest score first; tie-break reel_id for determinism.
    eligible.sort(key=lambda r: (-r["score"], str(r["reel_id"])))
    assignments, taken = [], dict(occ)
    day = now.date()
    slots = []
    while datetime(day.year, day.month, day.day, tzinfo=AMMAN) <= horizon:
        for h in SLOT_HOURS:
            s = datetime(day.year, day.month, day.day, h, tzinfo=AMMAN)
            if now + lead <= s <= horizon:
                slots.append(s)
        day += timedelta(days=1)
    for r in eligible:
        chosen = None
        for s in slots:
            if all((r["identity"], p, s.isoformat()) not in taken
                   for p in r["platforms"]):
                chosen = s
                break
        if chosen is None:
            rejected.append({"reel_id": r["reel_id"], "identity": r["identity"],
                             "reasons": ["no free slot within horizon"]})
            continue
        for p in r["platforms"]:
            taken[(r["identity"], p, chosen.isoformat())] = (r["reel_id"], "planned")
        assignments.append({"reel_id": r["reel_id"], "identity": r["identity"],
                            "score": r["score"], "platforms": r["platforms"],
                            "slot_amman": chosen.isoformat()})
    blocked = [{"identity": k[0], "platform": k[1], "slot_amman": k[2],
                "reel_id": v[0], "status": v[1]}
               for k, v in sorted(occ.items()) if v[1] == "scheduled_cancellation_pending"]
    return {"now_amman": now.isoformat(), "assignments": assignments,
            "rejected": rejected, "cancellation_pending_blocking": blocked}


def main(argv):
    raw = open(argv[1], encoding="utf-8").read() if len(argv) > 1 else sys.stdin.read()
    out = plan(json.loads(raw))
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 1 if out["rejected"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
