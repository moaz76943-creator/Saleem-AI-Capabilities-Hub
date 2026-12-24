#!/usr/bin/env python3
"""Search registry/capabilities.json with SQLite FTS5 + hard word-boundary filter.

History:
- Pre-2026-12-23 substring search matched "voice" inside "invoiceplane".
- 2026-12-23 token-subset search fixed that but was unranked and rescanned
  every entry's tokens for every query (kept here as --engine legacy).
- 2026-12-24 FTS5 engine (default): in-memory SQLite FTS5 index over
  id/name/description/category/domains/domain_notes, bm25-ranked with
  id/name weighted highest, then quality_score as tie-break.

Word-boundary guarantee (both engines): a hit must contain every query
token as a WHOLE token (hyphen/dot/slash split, underscore kept) after
normalisation (case-fold, Latin accent fold, Arabic harakat/tatweel
stripped). So "voice" never returns invoiceplane/lago/btcpay-server, and
"invoice" does not return "invoicing" entries. Recall is opt-in only:
--prefix matches token prefixes ("invoic" -> invoiceplane + invoicing).
Hard filters (--domain/--type/--status/--min-score) are exact-match and
applied after retrieval; unscored entries never pass --min-score.
Multi-token queries are AND. A query with no tokens matches everything
(same as legacy). If this Python's sqlite3 lacks FTS5, the legacy engine
runs instead with a warning on stderr.
"""
import argparse, json, os, re, sqlite3, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_TOKEN_RE = re.compile(r"[\w\u0600-\u06FF]+")
_AR_MARKS = re.compile(r"[\u0640\u064b-\u065f\u0670]")


_ACCENTED = re.compile(r"[\u00c0-\u024f\u1e00-\u1eff]")


def normalize(text):
    """Case-fold, strip Arabic harakat/tatweel, fold Latin accents."""
    text = str(text).lower()
    if text.isascii():
        return text
    text = _AR_MARKS.sub("", text)
    if _ACCENTED.search(text):  # else NFKD would be an identity pass
        text = "".join(ch for ch in unicodedata.normalize("NFKD", text)
                       if not unicodedata.combining(ch))
    return text


def tokens(text):
    return set(_TOKEN_RE.findall(normalize(text)))


def _fields(c):
    return [c["id"], c["name"], c["description"], c.get("category", ""),
            " ".join(c.get("domains", [])),
            " ".join((c.get("domain_notes") or {}).values())]


def cap_tokens(c):
    out = set()
    for p in _fields(c):
        out |= tokens(p)
    return out


def matches(c, query):
    """Legacy exact-token AND match (word-boundary hard filter)."""
    q = tokens(query)
    return q.issubset(cap_tokens(c)) if q else True


def _passes_hard_filters(c, domain=None, type_=None, status=None, min_score=None):
    if domain and domain not in c.get("domains", []):
        return False
    if type_ and c["type"].lower() != type_.lower():
        return False
    if status and c["current_status"] != status:
        return False
    if min_score is not None and (c["quality_score"] is None
                                  or c["quality_score"] < min_score):
        return False
    return True


def _fts5_search(caps, query_tokens, prefix):
    """Return [(cap, bm25_rank)] for FTS5 hits, best first.

    Raises sqlite3.Error if FTS5 is unavailable. Query tokens are quoted
    (exact token, no implicit prefix) unless prefix=True appends '*'.
    """
    con = sqlite3.connect(":memory:")
    try:
        con.execute(
            "CREATE VIRTUAL TABLE caps USING fts5("
            "cap_id UNINDEXED, id_text, name, description, category, "
            "domains, domain_notes, tokenize='unicode61 remove_diacritics 2')")
        con.executemany(
            "INSERT INTO caps VALUES (?,?,?,?,?,?,?)",
            [(c["id"], *[normalize(p) for p in _fields(c)]) for c in caps])
        match = " AND ".join(
            '"%s"%s' % (t.replace('"', '""'), "*" if prefix else "")
            for t in query_tokens)
        # bm25 column weights: cap_id ignored, id/name dominate.
        rows = con.execute(
            "SELECT cap_id, bm25(caps, 0, 10.0, 8.0, 1.0, 2.0, 3.0, 1.0) "
            "FROM caps WHERE caps MATCH ? ORDER BY 2", (match,)).fetchall()
    finally:
        con.close()
    by_id = {c["id"]: c for c in caps}
    return [(by_id[i], rank) for i, rank in rows if i in by_id]


def search(caps, query="", domain=None, type_=None, status=None,
           min_score=None, engine="fts5", prefix=False, limit=None):
    """Return matching caps. FTS5: bm25 order; legacy: registry order."""
    q = sorted(tokens(query)) if query else []
    if q and engine == "fts5":
        try:
            ranked = _fts5_search(caps, q, prefix)
        except sqlite3.Error as exc:  # no FTS5 in this sqlite build
            print(f"warning: FTS5 unavailable ({exc}); using legacy engine",
                  file=sys.stderr)
            ranked = [(c, 0.0) for c in caps]
            engine = "legacy"
    else:
        ranked = [(c, 0.0) for c in caps]
        if q:
            engine = "legacy"
    # Post-filter every hit with the exact whole-token check: FTS5's
    # unicode61 splits on '_' (tokens() keeps it), so FTS5 alone would
    # return text_to_speech for "text". This check is the hard guarantee.
    need_post = bool(q)
    hits = []
    for c, rank in ranked:
        if need_post:
            ct = cap_tokens(c)
            if prefix:
                if not all(any(t.startswith(qt) for t in ct) for qt in q):
                    continue
            elif not set(q).issubset(ct):
                continue
        if not _passes_hard_filters(c, domain, type_, status, min_score):
            continue
        hits.append((rank, -(c["quality_score"] or -1), c))
    if engine == "fts5" and q:
        exact = "-".join(q)
        hits.sort(key=lambda h: (h[2]["id"] != exact, h[0], h[1]))
    out = [c for _, _, c in hits]
    return out[:limit] if limit else out


def load_caps(path=None):
    path = path or os.path.join(ROOT, "registry/capabilities.json")
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)["capabilities"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--query", default="")
    ap.add_argument("--domain")
    ap.add_argument("--type")
    ap.add_argument("--status")
    ap.add_argument("--min-score", type=float)
    ap.add_argument("--engine", choices=["fts5", "legacy"], default="fts5",
                    help="fts5 = ranked (default); legacy = registry order")
    ap.add_argument("--prefix", action="store_true",
                    help="opt-in token-prefix matching (default: whole token)")
    ap.add_argument("--limit", type=int, help="max results to print")
    a = ap.parse_args(argv)
    caps = load_caps()
    all_hits = search(caps, a.query, a.domain, a.type, a.status, a.min_score,
                      engine=a.engine, prefix=a.prefix)
    hits = all_hits[:a.limit] if a.limit else all_hits
    for c in hits:
        score = c["quality_score"] if c["quality_score"] is not None else "unscored"
        print(f"- {c['id']} [{c['type']}/{c['current_status']}/{score}] {c['description']}")
        print(f"  license={c['license']} cost={c['cost_classification']} "
              f"evidence={c['evidence_level']} url={c['official_url']}")
        if c["known_limitations"]:
            print(f"  limits: {'; '.join(c['known_limitations'])}")
    shown = f", showing {len(hits)}" if len(hits) < len(all_hits) else ""
    print(f"{len(all_hits)} result(s) of {len(caps)} registered{shown}")


if __name__ == "__main__":
    main()
