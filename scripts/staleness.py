#!/usr/bin/env python3
"""Staleness mechanism (owner order 2026-12-23): a capability whose
last_activity is >12 months old is marked خاملة (stale) and demoted in
rankings. last_activity is an ISO date or the explicit string UNKNOWN
(unknown is never treated as stale; it is reported for verification)."""
import datetime, re
STALE_DAYS = 365
def parse_activity(cap):
    v = str(cap.get("last_activity") or "UNKNOWN").strip()
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", v)
    if not m:
        return None
    try:
        return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None
def is_stale(cap, today=None):
    d = parse_activity(cap)
    if d is None:
        return False
    today = today or datetime.date.today()
    return (today - d).days > STALE_DAYS
def stale_label(cap, today=None):
    return " ⏳خاملة (لا تحديث >12 شهراً)" if is_stale(cap, today) else ""
