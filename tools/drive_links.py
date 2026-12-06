"""List every Google Drive file or folder the hub links to, with where it is used.

Usage: python3 tools/drive_links.py [index.html]   -> prints JSON to stdout

Each entry: {"id", "kind": "folder|doc|file|sheet|slides", "line", "context"}
"context" is the nearest label on that line (course name, year, title), so the
daily resource check can tell what each link is for and what should replace it.
Used by the daily "resources up to date" scheduled task.
"""
import json, re, sys

CALL = re.compile(r'g(Folder|Doc|File|Sheet|Slides)\("([\w-]{20,})"\)')
LABEL = re.compile(r'(?:name|title|label|y):\s*("?)([^",}]+)\1')


def main(path="index.html"):
    out = []
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        hits = list(CALL.finditer(line))
        if not hits:
            continue
        labels = [m.group(2).strip() for m in LABEL.finditer(line)]
        ctx = " · ".join(labels[:2]) or line.strip()[:80]
        for m in hits:
            # the key right before the call, e.g. assess: / outline: / calendar: / folder:
            key = re.search(r'(\w+)\s*[:,]\s*\[?\s*["\w ]*$', line[: m.start()])
            out.append({"id": m.group(2), "kind": m.group(1).lower(), "line": n,
                        "field": key.group(1) if key else "", "context": ctx})
    json.dump(out, sys.stdout, indent=1)
    print(f"\n{len(out)} links, {len({x['id'] for x in out})} unique", file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:2])
