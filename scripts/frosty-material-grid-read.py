"""Compare the site's headshot, limb and collateral table values with a build's captured material grids.

  python scripts/frosty-material-grid-read.py --build "<datamining>/builds/<build>" --site "<Analyzer repo>" [--write]

Needs no Frosty and no closed game: the grids in reference-data/frosty/material-grid-reads.json must already be
captured raw (frosty-update-run.py window does it). Only a captured grid of the size the build's catalog gives is used.

  hit zones    the site's scripts/frosty-hit-zones.py runs into a temporary folder on the build's raw files and
               these grids; every weapon and ammunition value must equal data/hit_zones.json
  collateral   the collateral row of every weapon's base projectile material, against the soldier's three hit
               materials, must equal the ten-row table behind COLLATERAL_MULT_OVERRIDE

Which row each weapon uses is not read here (the Stage 6 index-bounds scan gives it). --write records the read in
material-grid-reads.json, which the update gate's grids check reads; it is refused when anything differs. Site data
is never written. Exit 1 on a difference.
"""
import argparse, datetime, importlib.util, json, struct, subprocess, sys, tempfile
from pathlib import Path

import buildpaths

RES = Path(__file__).resolve().parent.parent
READS = RES / "reference-data/frosty/material-grid-reads.json"
TABLE = RES / "reference-data/provenance/frosty-global-compiled-trace-2026-09-13.json"
IDENTITIES = RES / "reference-data/provenance/frosty-weapon-identities.json"
COLLATERAL_TYPE, COLLATERAL_OFFSET = "6aa794ef", 24   # Class_6aa794ef.Field_c52d90b8


def captured_grid(build, route, size):
    """The captured raw file of one grid: same route, and the size the build's catalog gives."""
    tail = route.lower() + ".ebx"
    for folder in (build / "capture", build / "reports"):
        for path in sorted(folder.rglob("materialgrid_win32.ebx"), reverse=True):
            if path.as_posix().lower().endswith(tail) and path.stat().st_size == size:
                return path
    sys.exit(f"{route} of this build is not captured: python scripts/frosty-capture.py material-grids-<date> "
             f"--build {build.name} {route}   (raw capture only; the game must be closed)")


def collateral_rows(grid, source, target):
    row, _, _ = grid.array(grid.rows_offset + 8 * grid.index_map[source])
    cell, found = row + 16 * grid.index_map[target], []
    for side in (0, 8):
        groups, count, _ = grid.array(cell + side)
        for i in range(count):
            items, item_count, _ = grid.array(groups + 8 * i)
            for j in range(item_count):
                offset, kind = grid.pointer(items + 16 * j)
                if kind and kind["hash"] == COLLATERAL_TYPE:
                    values, n, _ = grid.array(offset + COLLATERAL_OFFSET)
                    found.append(struct.unpack_from(f"<{n}f", grid.data, grid.data_start + values))
    return found


def compare(site, made):
    """(values equal, differences) between two hit-zone weapon tables."""
    equal, different = 0, []
    for weapon in sorted(site.keys() | made.keys()):
        a, b = site.get(weapon), made.get(weapon)
        if not a or not b:
            different.append(f"{weapon}: only in the {'site' if a else 'generated'} file")
            continue
        pairs = [(k, a[k], b[k]) for k in ("protectionIndex", "projectileMaterial", "headshot", "limb")]
        for ammo in sorted(a["ammo"].keys() | b["ammo"].keys()):
            pairs += [(f"{ammo} {k}", a["ammo"].get(ammo, {}).get(k), b["ammo"].get(ammo, {}).get(k)) for k in ("headshot", "limb")]
        for what, x, y in pairs:
            if x is not None and y is not None and abs(x - y) < 1e-6:
                equal += 1
            else:
                different.append(f"{weapon} {what}: site {x} grid {y}")
    return equal, different


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--build", type=Path, required=True)
    ap.add_argument("--site", type=Path, required=True)
    ap.add_argument("--write", action="store_true", help="record the read when everything matches")
    a = ap.parse_args()
    reads = json.loads(READS.read_text(encoding="utf-8"))
    catalog = {x["path"].lower(): x for x in json.loads(
        (a.build / "capture/collection/asset-catalog.json").read_text(encoding="utf-8"))["assets"]}
    grids = {route: captured_grid(a.build, route, catalog[route]["originalBytes"]) for route in reads["grids"]}
    descriptors = buildpaths.descriptors(a.build)
    with tempfile.TemporaryDirectory() as tmp:
        out, evidence = Path(tmp) / "hit-zones.json", Path(tmp) / "evidence.json"
        cmd = [sys.executable, "-B", "scripts/frosty-hit-zones.py", "--site", ".", "--identities", str(IDENTITIES),
               "--out", str(out), "--evidence", str(evidence), "--build-label", a.build.name, "--descriptors", str(descriptors)]
        cmd += [x for f in buildpaths.raw_roots(a.build) for x in ("--raw", str(f))]
        cmd += [x for f in buildpaths.catalogs(a.build) for x in ("--catalog", str(f))]
        cmd += [x for path in grids.values() for x in ("--grid", str(path))]
        done = subprocess.run(cmd, cwd=a.site, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if done.returncode or not out.exists():
            sys.exit("the hit-zone generator failed: " + (done.stderr or done.stdout)[-800:])
        made, soldier = json.loads(out.read_text(encoding="utf-8")), json.loads(evidence.read_text(encoding="utf-8"))["soldierMaterials"]
    site = json.loads((a.site / "data/hit_zones.json").read_text(encoding="utf-8"))["weapons"]
    equal, different = compare(site, made["weapons"])
    print(f"hit zones: {len(site)} weapons, {equal} values equal, {len(different)} different")

    spec = importlib.util.spec_from_file_location("hit_zones", a.site / "scripts/frosty-hit-zones.py")
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    types, _ = reader.type_descriptors(descriptors)
    table = json.loads(TABLE.read_text(encoding="utf-8"))["collateralTable"]["values"]
    materials, rows = sorted({w["projectileMaterial"] for w in site.values()}), 0
    for route, path in grids.items():
        grid = reader.MaterialGrid(path, types)
        for source in materials:
            for target in (v for v in soldier.values() if isinstance(v, int)):
                found = collateral_rows(grid, source, target)
                if len(found) == 1 and len(found[0]) == len(table) and all(abs(x - y) < 2e-6 for x, y in zip(found[0], table)):
                    rows += 1
                else:
                    different.append(f"collateral row, {route.split('/')[-2]} material {source} on {target}: {found}")
    print(f"collateral: {rows} of {len(grids) * len(materials) * 3} rows equal the ten-row table")
    for line in different:
        print("DIFFERENT", line)
    if different or not equal or not rows:
        sys.exit(1)
    if a.write:
        reads.update(build=a.build.name, readOn=datetime.date.today().isoformat(),
                     grids={route: catalog[route]["sha1"] for route in grids},
                     result=f"{len(site)} weapons ({equal} hit-zone values) and {rows} collateral rows equal the site.",
                     evidence="; ".join(p.relative_to(a.build.parent.parent).as_posix() for p in grids.values()))
        READS.write_text(json.dumps(reads, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(f"recorded in {READS.name}")


if __name__ == "__main__":
    main()
