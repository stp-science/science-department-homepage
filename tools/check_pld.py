"""Check a daily opportunities list before committing it.

Usage: python3 tools/check_pld.py [path]
  pld-opportunities.json (default)  cat: teaching | science
  enrichment-opportunities.json      competitions staff can enter students in; cat: general | biology | chemistry | physics | earth  (plus "years")
Drops finished events, removes duplicate URLs, sorts by date, rewrites the file,
and exits non-zero if the file is not in the shape the PLD page expects.
"""
import datetime as dt, json, re, sys
from zoneinfo import ZoneInfo

DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FIELDS = ("cat", "title", "provider", "years", "date", "end", "where", "cost", "closes", "url", "desc")
CATS = {"pld": ("teaching", "science"), "enrichment": ("general", "biology", "chemistry", "physics", "earth")}


def main(path="pld-opportunities.json"):
    data = json.load(open(path, encoding="utf-8"))
    items = data.get("items") if isinstance(data, dict) else None
    if not isinstance(items, list):
        sys.exit("expected {\"updated\": ..., \"items\": [...]}")
    cats = CATS["enrichment" if "enrichment" in path else "pld"]
    today = dt.datetime.now(ZoneInfo("Pacific/Auckland")).date().isoformat()
    out, seen, errors = [], set(), []
    for i, x in enumerate(items):
        if not isinstance(x, dict):
            errors.append(f"item {i}: not an object"); continue
        row = {k: str(x.get(k) or "").strip() for k in FIELDS}
        if row["cat"] not in cats: errors.append(f"item {i}: cat must be one of {', '.join(cats)}")
        if not row["years"]: row.pop("years")
        if not row["title"]: errors.append(f"item {i}: missing title")
        if not row["url"].startswith("https://"): errors.append(f"item {i}: url must start with https://")
        for k in ("date", "end", "closes"):
            if row[k] and not DAY.match(row[k]): errors.append(f"item {i}: {k} must be YYYY-MM-DD or empty")
        row["title"], row["desc"] = row["title"][:160], row["desc"][:200]
        last = row["end"] or row["date"]
        if last and last < today: continue  # finished
        if row["url"] in seen: continue
        seen.add(row["url"]); out.append(row)
    if errors:
        sys.exit("\n".join(errors))
    out.sort(key=lambda r: (r["date"] or "9999", r["title"]))
    data = {"updated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "items": out}
    json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"ok: {len(out)} items: " + ", ".join(f"{c} {sum(r['cat'] == c for r in out)}" for c in cats))


if __name__ == "__main__":
    main(*sys.argv[1:2])
