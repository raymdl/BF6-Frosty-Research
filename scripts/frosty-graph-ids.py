r"""Write a build's expression-graph resource IDs file from its own capture.

  python scripts/frosty-graph-ids.py <out ids file> --descriptors <SharedTypeDescriptors.ebx> <raw folder> [<raw folder> ...]

Decodes the graph sources listed in scripts/update-graph-sources.txt (the 319 routes of L4057 plus
the scope shader manager and SimEx_RootLayerLogic) from the raw folders, the first folder holding
a route winning, and writes every $resourceRef, one 16-digit ID per line, for
frosty-capture.py --resource-ids-file. A re-baked body gets a new ID, so a new build needs its own
file. Prints the sources that no folder holds. The out file must not exist.
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("out")
ap.add_argument("raw", nargs="+")
ap.add_argument("--descriptors", required=True)
ap.add_argument("--sources", default=str(SCRIPTS / "update-graph-sources.txt"))
a = ap.parse_args()
out = Path(a.out)
if out.exists():
    sys.exit(f"STOP: {out} exists.")
routes = [l.strip() for l in open(a.sources, encoding="utf-8-sig") if l.strip()]
found, missing = [], []
for route in routes:
    for root in a.raw:
        path = Path(root) / (route + ".ebx")
        if path.is_file():
            found.append(str(path))
            break
    else:
        missing.append(route)

def walk(node, ids):
    if isinstance(node, dict):
        if isinstance(node.get("$resourceRef"), str):
            ids.add(node["$resourceRef"])
        for value in node.values():
            walk(value, ids)
    elif isinstance(node, list):
        for value in node:
            walk(value, ids)

with tempfile.TemporaryDirectory() as tmp:
    listing, decoded = Path(tmp) / "sources.txt", Path(tmp) / "decoded.json"
    listing.write_text("\n".join(found) + "\n", encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(SCRIPTS.parent / "site-scripts" / "frosty-ebx-decode.py"), "--descriptors", a.descriptors,
                    "--ebx-list", str(listing), "--out", str(decoded)], check=True, capture_output=True)
    ids = set()
    walk(json.load(open(decoded, encoding="utf-8-sig"))["assets"], ids)
out.write_text("\n".join(sorted(ids)) + "\n", encoding="ascii", newline="\n")
print(f"{len(found)} of {len(routes)} sources decoded, {len(ids)} resource IDs -> {out}")
for route in missing:
    print(f"  source not in the capture: {route}")
