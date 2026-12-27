"""Hash-chained event log. hash = SHA-256(prev_hash + canonical JSON of the row without hash fields)."""
import hashlib, json

GENESIS = "0" * 64
FRAME_ORDER = {"weekly": 0, "daily": 1, "hourly": 2, "m15": 3}


def canon(row):
    body = {k: v for k, v in row.items() if k not in ("hash", "prev_hash")}
    return json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(",", ":"), default=float)


def seal(rows):
    rows = sorted(rows, key=lambda r: (r["issue_time"], r["symbol"], FRAME_ORDER[r["frame"]], r["_n"]))
    prev, out = GENESIS, []
    for seq, r in enumerate(rows):
        r = {k: v for k, v in r.items() if k != "_n"}
        r["seq"] = seq
        r["prev_hash"] = prev
        r["hash"] = hashlib.sha256((prev + canon(r)).encode("utf-8")).hexdigest()
        prev = r["hash"]
        out.append(r)
    return out


def write(rows, path):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, separators=(",", ":"), default=float) + "\n")


def read(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]


def verify(rows):
    prev = GENESIS
    for i, r in enumerate(rows):
        if r["prev_hash"] != prev or r["seq"] != i:
            return False, i
        if hashlib.sha256((prev + canon(r)).encode("utf-8")).hexdigest() != r["hash"]:
            return False, i
        prev = r["hash"]
    return True, len(rows)


def is_prefix(old, new):
    """The daily update may only append: every old row must reappear unchanged, in place."""
    if len(new) < len(old):
        return False, len(new)
    for i, (a, b) in enumerate(zip(old, new)):
        if a["hash"] != b["hash"]:
            return False, i
    return True, len(old)
