#!/usr/bin/env python3
# Pravi masters.json iz BrandMeister API-ja: python3 make_masters.py master.json masters.json [port]
import json, sys
src, dst = sys.argv[1], sys.argv[2]
port = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] else None
data = json.load(open(src, encoding="utf-8"))
out = []
for e in data:
    if not e.get("address") or not e.get("id"):
        continue
    item = {"id": e["id"], "country": e.get("country", ""), "address": e["address"]}
    if port:
        item["port"] = port
    out.append(item)
out.sort(key=lambda x: x["id"])
if len(out) < 10:
    sys.exit("premalo servera u listi: %d" % len(out))
json.dump(out, open(dst, "w", encoding="utf-8"), separators=(",", ":"))
print("servera:", len(out))
