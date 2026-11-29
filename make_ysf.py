#!/usr/bin/env python3
# Pravi ysf.json iz YSFHosts liste: python3 make_ysf.py ysf.csv ysf.json
# Format reda: id;ime;opis;host;port;...
import json, sys, re
src, dst = sys.argv[1], sys.argv[2]
out, seen = [], set()
for line in open(src, encoding="utf-8", errors="replace"):
    f = [x.strip() for x in line.rstrip("\r\n").split(";")]
    if len(f) < 5 or not f[3] or not re.fullmatch(r"\d+", f[4] or ""):
        continue
    key = (f[3], f[4])
    if key in seen:
        continue
    seen.add(key)
    out.append({"id": f[0], "name": f[1], "desc": f[2][:30], "host": f[3], "port": f[4]})
if len(out) < 20:
    sys.exit("premalo reflektora: %d" % len(out))
out.sort(key=lambda e: (int(e["id"]) if e["id"].isdigit() else 10**9, e["name"]))
json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("reflektora:", len(out))
