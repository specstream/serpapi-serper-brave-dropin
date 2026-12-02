"""Every search and page API SpecStream answers in its own shape, read live from GET /v1/search-dialects.
No key needed, nothing charged.

    python python/list_dropins.py            all of them
    python python/list_dropins.py serp       only those whose name or address holds "serp"
"""

import json
import sys
import urllib.request

with urllib.request.urlopen("https://api.specstream.ai/v1/search-dialects", timeout=30) as reply:
    dialects = json.load(reply)["data"]["dialects"]

needle = (sys.argv[1] if len(sys.argv) > 1 else "").lower()
seen = set()
for d in dialects:
    base = next((line["value"] for line in d["lines"] if line["label"] == "Base address"), "")
    if (d["name"], base) in seen or needle not in f"{d['name']} {d['replaces']} {base}".lower():
        continue
    seen.add((d["name"], base))
    print(f"{d['name']:<34} {d['kind']:<8} {d['replaces']:<36} -> {base}")
print(f"\n{len({d['id'] for d in dialects if d['kind'] in ('search', 'both')})} search APIs, {len({d['id'] for d in dialects})} APIs in all.")
