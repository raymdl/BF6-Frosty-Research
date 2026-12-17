"""Compare the site's headshot, limb and collateral table values with a build's captured material grids.

  python scripts/frosty-material-grid-read.py --build "<datamining>/builds/<build>" --site "<Analyzer repo>" [--write]

Needs no Frosty and no closed game: the grids in reference-data/frosty/material-grid-reads.json must already be
captured raw (frosty-update-run.py window does it). Only a captured grid of the size the build's catalog gives is used.

  hit zones    the site's scripts/frosty-hit-zones.py runs into a temporary folder on the build's raw files and
               these grids; every weapon and ammunition value must equal data/hit_zones.json
  collateral   the collateral row of every weapon's base projectile material, against the soldier's three hit
               materials, must equal the ten-row table behind COLLATERAL_MULT_OVERRIDE; then every weapon and
               ammunition choice: base penetration index (registry, else the WB) + the ammunition's penetration
               steps, clamped to the table, must give the site's value

--write records the read in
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
PENETRATION_INDEX = "_WB.WeaponEntityData.WeaponFiring.PrimaryFire.Shot.DamagePenetrationMultiplierIndex"
PENETRATION_INDEX_WB = "Class_35259f6b/Field_58d70acb/Struct_29ea5d2b/Field_7e2be65f"
PENETRATION_STEP_TYPE, PENETRATION_STEP = "Class_d11a23a2", "Field_fbfacac9"   # P05/P10/P15 = 1/2/3


def reader_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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


def site_collateral(a, reader, descriptors, weapons, table):
    """(values equal, differences): each weapon and ammunition row read from the build's files, against the site."""
    raw_tree = reader_module("frosty_raw_tree", a.site / "scripts/frosty-raw-tree.py")
    export = raw_tree.RawExport(buildpaths.raw_roots(a.build), descriptors, buildpaths.catalogs(a.build))
    trees = {}

    def read(relative):
        if relative not in trees:
            trees[relative] = export.read(relative)[0]
        return trees[relative]

    base = {}
    for element in read(reader.REGISTRY):
        name = element.findtext("Field_0c59fa06") or ""
        if name.endswith(PENETRATION_INDEX):
            base[name[:-len(PENETRATION_INDEX)]] = reader.signed(element.findtext("Field_42c8b257").strip())
    graph, data = reader.load_attachment_graph(), lambda f: json.loads((a.site / "data" / f).read_text(encoding="utf-8"))
    site, ammo = data("balance_tables.json")["COLLATERAL_MULT_OVERRIDE"], data("ammo.json")["WEAPON_AMMO"]
    # As sim/applyAttachments.js: a choice with no entry of its own uses the ammunition's value for the weapon class.
    fallback = {x["id"]: x.get("collateralMult") or {} for x in data("ammo.json")["AMMO"]}
    classes = {w["id"]: w["cls"] for w in data("weapons.json")}
    equal, different = 0, [f"{w} collateral: on the site, not a weapon read here" for w in sorted(site.keys() - weapons.keys())]
    for weapon, files in weapons.items():
        index = base.get(files["internalId"])
        if index is None:
            index = reader.signed(read(files["wbXml"]).findtext(PENETRATION_INDEX_WB).strip())
        rows, _ = graph(export.root, [files], read)
        steps = {}
        for row in rows:
            effects = {(e["sourceXml"], e["guid"].lower()) for branch in row["branches"] for action in branch["actions"]
                       for selector in action["selectors"] for modifier in selector["wbModifiers"] for e in modifier["effects"]}
            found = [e for source, guid in effects for e in read(source) if e.get("Guid", "").lower() == guid]
            steps[row["attachmentXml"]] = sum(reader.signed(e.findtext(PENETRATION_STEP).strip())
                                              for e in found if e.tag == PENETRATION_STEP_TYPE)
        for choice in sorted(ammo[weapon]["ammo"].keys() | site.get(weapon, {}).keys()):
            attachments = files["ammo"].get(choice, {}).get("attachmentXml") or []
            wanted = {table[max(0, min(len(table) - 1, index + steps[x]))] for x in attachments} or {table[max(0, min(len(table) - 1, index))]}
            value = site.get(weapon, {}).get(choice, fallback.get(choice, {}).get(classes[weapon]))
            if value is not None and len(wanted) == 1 and abs(value - min(wanted)) < 2e-6:
                equal += 1
            else:
                different.append(f"{weapon} {choice} collateral: site {value} game {sorted(wanted)} "
                                 f"(base {index}, steps {[steps[x] for x in attachments]})")
    return equal, different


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
        made, proof = json.loads(out.read_text(encoding="utf-8")), json.loads(evidence.read_text(encoding="utf-8"))
        soldier = proof["soldierMaterials"]
    site = json.loads((a.site / "data/hit_zones.json").read_text(encoding="utf-8"))["weapons"]
    equal, different = compare(site, made["weapons"])
    print(f"hit zones: {len(site)} weapons, {equal} values equal, {len(different)} different")

    reader = reader_module("hit_zones", a.site / "scripts/frosty-hit-zones.py")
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
    values, wrong = site_collateral(a, reader, descriptors, proof["weapons"], table)
    different += wrong
    print(f"collateral on the site: {values} values equal, {len(wrong)} different")
    for line in different:
        print("DIFFERENT", line)
    if different or not equal or not rows or not values:
        sys.exit(1)
    if a.write:
        reads.update(build=a.build.name, readOn=datetime.date.today().isoformat(),
                     grids={route: catalog[route]["sha1"] for route in grids},
                     result=f"{len(site)} weapons ({equal} hit-zone values) and {rows} collateral rows equal the site, and {values} site collateral values equal the row each weapon and ammunition selects.",
                     evidence="; ".join(p.relative_to(a.build.parent.parent).as_posix() for p in grids.values()))
        READS.write_text(json.dumps(reads, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(f"recorded in {READS.name}")


if __name__ == "__main__":
    main()
