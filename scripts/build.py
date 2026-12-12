"""Build data/ from Ofcom's UK Frequency Allocation Table data (archive/fatMapping.json).

Run from the repo root: python3 scripts/build.py
"""
import csv
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
d = json.loads((root / "archive/fatMapping.json").read_text(encoding="utf-8"))


def human(hz):
    for unit, f in (("GHz", 1e9), ("MHz", 1e6), ("kHz", 1e3)):
        if hz >= f:
            v = hz / f
            return f"{v:.10g} {unit}"
    return f"{hz:g} Hz"


def num(v):
    return str(round(v))  # Hz; the source has float noise such as 8175000000.000001


CAT = {"p": "primary", "s": "secondary"}
rows = []
for b in d["bands"]:
    rows.append([b["id"], num(b["lf"]), num(b["uf"]), human(b["lf"]), human(b["uf"]), b["s"].strip(), CAT[b["cat"]]])
rows.sort(key=lambda r: (float(r[1]), float(r[2]), r[6], r[5]))

with open(root / "data/allocations.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["allocation_id", "lower_hz", "upper_hz", "lower", "upper", "service", "status"])
    w.writerows(rows)

texts, links = {}, set()
for fn in d["footnotes"]:
    texts[fn["cid"]] = fn["t"].strip()
    links.add((fn["id"], fn["cid"]))

def code_key(c):
    parts = re.findall(r"\d+|\D+", c)
    return (c.startswith("UK"), [(0, int(x), "") if x.isdigit() else (1, 0, x) for x in parts])

def origin(c):
    if c.startswith("UK"):
        return "UK"
    if c.startswith("EU"):
        return "European (CEPT)"
    if re.fullmatch(r"5\.\d+[A-Za-z]*", c):
        return "ITU Radio Regulations"
    return "unclassified"


with open(root / "data/footnotes.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["footnote", "source", "text"])
    for c in sorted(texts, key=code_key):
        w.writerow([c, origin(c), texts[c]])

with open(root / "data/allocation-footnotes.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["allocation_id", "footnote"])
    w.writerows(sorted(links))

print(len(rows), "allocations;", len(texts), "footnotes;", len(links), "links; updated", d["date_updated"])
