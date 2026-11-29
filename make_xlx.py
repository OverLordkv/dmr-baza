#!/usr/bin/env python3
# Pravi xlx.json iz liste XLX reflektora: python3 make_xlx.py xlx.csv xlx.json
# Format ulaza nije fiksan (CSV sa , ; ili tab): u svakom redu trazi se ime XLXnnn i IPv4 adresa ili DNS ime.
import csv, io, json, re, sys
src, dst = sys.argv[1], sys.argv[2]
txt = open(src, encoding="utf-8", errors="replace").read()
head = txt[:4000]
if head.count(";") > head.count(","):
    class dialect(csv.excel):
        delimiter = ";"
else:
    try:
        dialect = csv.Sniffer().sniff(head, delimiters=",;\t|")
    except Exception:
        dialect = csv.excel
re_name = re.compile(r"^XLX[_\- ]?(\d{3})$", re.I)
re_num = re.compile(r"^\d{3}$")
re_ip = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")
re_host = re.compile(r"^[a-z0-9]([a-z0-9\-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9\-]*[a-z0-9])?)+$", re.I)
out, seen = [], set()
for row in csv.reader(io.StringIO(txt), dialect):
    cells = [c.strip().strip('"') for c in row]
    if not cells or cells[0].startswith("#"):
        continue
    name = None
    for i, c in enumerate(cells):
        m = re_name.match(c) or re.match(r"^XLX[_\- ]?(\d{3})\b", c, re.I)
        if m:
            name = "XLX" + m.group(1); break
    if not name and cells and re_num.match(cells[0]):
        name = "XLX" + cells[0]          # format "004;host;port" (samo broj)
    if not name or name in seen:
        continue
    host = next((c for c in cells if re_ip.match(c)), None)
    if not host:
        host = next((c for c in cells if re_host.match(c) and not re_name.match(c) and not re_num.match(c) and "@" not in c), None)
    if not host:
        continue
    desc = []
    for c in cells:
        if not c or c == host or re_name.match(c) or re_num.match(c) or re_ip.match(c) or re.fullmatch(r"[\d.:/\- ]+", c) or c.lower().startswith("http"):
            continue
        if re_host.match(c):
            continue
        desc.append(c)
        if len(desc) == 2:
            break
    seen.add(name)
    out.append({"id": name[3:], "name": name, "desc": " / ".join(desc)[:40], "host": host, "port": "30051"})
if len(out) < 20:
    sys.exit("premalo XLX reflektora: %d (proveri format ulaza)" % len(out))
out.sort(key=lambda e: e["id"])
json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("XLX reflektora:", len(out))
