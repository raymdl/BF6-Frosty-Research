"""Compare the site's headshot, limb and collateral table values with a build's captured material grids.

  python scripts/frosty-material-grid-read.py --build "<datamining>/builds/<build>" --site "<Analyzer repo>" [--write]

The site's frosty-check-all.py runs it as its material-grids step.

Needs no Frosty and no closed game: the grids listed in scripts/update-material-grids.txt must already be
captured raw (frosty-update-run.py window does it). Only a captured grid of the size the build's catalog gives is used.

  hit zones    the site's scripts/frosty-hit-zones.py runs into a temporary folder on the build's raw files and
               these grids; every weapon and ammunition value must equal data/hit_zones.json
  collateral   the collateral row of every weapon's base projectile material, against the soldier's three hit
               materials, must be one and the same table; then every weapon and ammunition choice: base penetration
               index (registry, else the WB) + the ammunition's penetration steps, clamped to the table, must give
               the site's value (COLLATERAL_MULT_OVERRIDE)
  magazines    the headshot, limb and collateral values of a magazine that fires its own bullet, with the
               magazine's own steps on the weapon's indexes

--write puts the grids' values over every difference in the site data. Exit 1 on a difference.
"""
import argparse, importlib.util, json, struct, subprocess, sys, tempfile
from pathlib import Path

import buildpaths

RES = Path(__file__).resolve().parent.parent
GRIDS = RES / "scripts/update-material-grids.txt"
COLLATERAL_TYPE, COLLATERAL_OFFSET = "6aa794ef", 24   # Class_6aa794ef.Field_c52d90b8
PENETRATION_INDEX = "_WB.WeaponEntityData.WeaponFiring.PrimaryFire.Shot.DamagePenetrationMultiplierIndex"
PENETRATION_INDEX_WB = "Class_35259f6b/Field_58d70acb/Struct_29ea5d2b/Field_7e2be65f"
# Data sections this check compares (file, section, fields), read by the site's frosty-check-all.py.
COVERS = [("data/hit_zones.json", "weapons", None), ("data/balance_tables.json", "COLLATERAL_MULT_OVERRIDE", None)]
BULLET_SWAP_TYPE, BULLET_SWAP = "Class_b1afeb65", "Field_808dd66c"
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


def site_collateral(a, reader, export, weapons, table, site):
    """(values equal, differences, game values that differ, bullet magazines) of each weapon and ammunition row read
    from the build's files, against the site's COLLATERAL_MULT_OVERRIDE. Bullet magazines: {(weapon, bullet route):
    (headshot and limb step, {ammunition: collateral})} of the magazines that swap the bullet."""
    trees, puts, magazines = {}, [], {}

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
    ammo = data("ammo.json")["WEAPON_AMMO"]
    # As sim/applyAttachments.js: a choice with no entry of its own uses the ammunition's value for the weapon class.
    fallback = {x["id"]: x.get("collateralMult") or {} for x in data("ammo.json")["AMMO"]}
    classes = {w["id"]: w["cls"] for w in data("weapons.json")}
    equal, different = 0, [f"{w} collateral: on the site, not a weapon read here" for w in sorted(site.keys() - weapons.keys())]
    for weapon, files in weapons.items():
        index = base.get(files["internalId"])
        if index is None:
            index = reader.signed(read(files["wbXml"]).findtext(PENETRATION_INDEX_WB).strip())
        rows, _ = graph(export.root, [files], read)
        steps, swaps = {}, {}
        for row in rows:
            effects = {(e["sourceXml"], e["guid"].lower()) for branch in row["branches"] for action in branch["actions"]
                       for selector in action["selectors"] for modifier in selector["wbModifiers"] for e in modifier["effects"]}
            found = [e for source, guid in effects for e in read(source) if e.get("Guid", "").lower() == guid]
            steps[row["attachmentXml"]] = sum(reader.signed(e.findtext(PENETRATION_STEP).strip())
                                              for e in found if e.tag == PENETRATION_STEP_TYPE)
            for e in found:
                if e.tag == BULLET_SWAP_TYPE and "_MAG_" in row["attachmentXml"]:
                    swaps[e.findtext(BULLET_SWAP)] = (row["attachmentXml"], sum(
                        reader.signed(x.findtext(reader.PROTECTION_MODIFIER_STEP).strip())
                        for x in found if x.tag == reader.PROTECTION_MODIFIER_TYPE))
        for choice in sorted(ammo[weapon]["ammo"].keys() | site.get(weapon, {}).keys()):
            attachments = files["ammo"].get(choice, {}).get("attachmentXml") or []
            for bullet, (magazine, protection) in swaps.items():
                step = {steps[x] for x in attachments} or {0}
                if len(step) == 1:
                    row = max(0, min(len(table) - 1, index + min(step) + steps[magazine]))
                    magazines.setdefault((weapon, bullet), (protection, {}))[1][choice] = table[row]
            wanted = {table[max(0, min(len(table) - 1, index + steps[x]))] for x in attachments} or {table[max(0, min(len(table) - 1, index))]}
            value = site.get(weapon, {}).get(choice, fallback.get(choice, {}).get(classes[weapon]))
            if value is not None and len(wanted) == 1 and abs(value - min(wanted)) < 2e-6:
                equal += 1
            else:
                if len(wanted) == 1:
                    puts.append((weapon, choice, min(wanted)))
                different.append(f"{weapon} {choice} collateral: site {value} game {sorted(wanted)} "
                                 f"(base {index}, steps {[steps[x] for x in attachments]})")
    return equal, different, puts, magazines


def compare(site, made):
    """(values equal, differences) between two hit-zone weapon tables."""
    equal, different = 0, []
    for weapon in sorted(site.keys() | made.keys()):
        a, b = site.get(weapon), made.get(weapon)
        if not a or not b:
            different.append(f"{weapon}: only in the {'site' if a else 'generated'} file")
            continue
        for path, held, wanted in [("", a, b)] + [(k, v, b["ammo"].get(k, {})) for k, v in a["ammo"].items()]:
            different += [f"{weapon} {path} {k}: on the site, not generated" for k in sorted(held.keys() - wanted.keys())]
        pairs = [(k, a[k], b[k]) for k in ("protectionIndex", "projectileMaterial", "headshot", "limb")]
        for ammo in sorted(a["ammo"].keys() | b["ammo"].keys()):
            pairs += [(f"{ammo} {k}", a["ammo"].get(ammo, {}).get(k), b["ammo"].get(ammo, {}).get(k)) for k in ("headshot", "limb")]
        for what, x, y in pairs:
            if x is not None and y is not None and abs(x - y) < 1e-6:
                equal += 1
            else:
                different.append(f"{weapon} {what}: site {x} grid {y}")
    return equal, different


def magazine_bullets(reader, grids, export, soldier, table, hit_zones, swapped, magazines):
    """(values equal, differences) of every magazine that fires its own bullet (WEAPON_MAG projectileOverride), whose
    entries are then set to the game's values. swapped: the bullet magazines site_collateral read."""
    equal, different = 0, []

    def value(own, key, game, where):
        nonlocal equal
        if own.get(key) is not None and abs(own[key] - game) < 2e-6:
            equal += 1
        else:
            different.append(f"{where} {key}: site {own.get(key)} game {game}")
            own[key] = game

    for weapon, entry in magazines.items():
        for choice, mag in entry["mags"].items():
            own = mag.get("projectileOverride")
            if not own:
                continue
            material, = {int(e.findtext(reader.MATERIAL_DECL), 16) >> 20 for e in export.read(own["route"] + ".xml")[0]
                         if e.findtext(reader.MATERIAL_DECL)}
            (step, collateral), = [v for (w, bullet), v in swapped.items() if w == weapon and own["route"].lower() in bullet.lower()]
            index = hit_zones[weapon]["protectionIndex"] + step
            for grid in grids.values():
                for key, part in (("headshot", "head"), ("limb", "limb")):
                    row = grid.protection(material, soldier[part])
                    value(own, key, row[max(0, min(len(row) - 1, index))], f"{weapon} {choice}")
                rows = [collateral_rows(grid, material, v) for v in soldier.values() if isinstance(v, int)]
                if any(row != [table] for row in rows):
                    sys.exit(f"{weapon} {choice}: its bullet has its own collateral row; this script knows one shared table")
            for ammo in own["collateralMult"]:
                value(own["collateralMult"], ammo, shorten(collateral[ammo]), f"{weapon} {choice} collateral")
    return equal, different


def shorten(value):
    """The shortest decimal that reads back as the same 32-bit float, the form site data holds."""
    single = struct.unpack("<f", struct.pack("<f", value))[0]
    return next(x for x in (float(f"{single:.{n}g}") for n in range(1, 18))
                if struct.unpack("<f", struct.pack("<f", x))[0] == single)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--build", type=Path, required=True)
    ap.add_argument("--site", type=Path, required=True)
    ap.add_argument("--write", action="store_true", help="write the grids' values into the site data")
    ap.add_argument("--check", action="store_true", help="accepted for frosty-check-all.py; without --write it only checks")
    a = ap.parse_args()
    catalog = {x["path"].lower(): x for x in json.loads(
        (a.build / "capture/collection/asset-catalog.json").read_text(encoding="utf-8"))["assets"]}
    grids = {route: captured_grid(a.build, route, catalog[route]["originalBytes"]) for route in GRIDS.read_text(encoding="utf-8").split()}
    descriptors = buildpaths.descriptors(a.build)
    with tempfile.TemporaryDirectory() as tmp:
        out, evidence = Path(tmp) / "hit-zones.json", Path(tmp) / "evidence.json"
        cmd = [sys.executable, "-B", "scripts/frosty-hit-zones.py", "--site", ".",
               "--out", str(out), "--evidence", str(evidence), "--build-label", a.build.name, "--descriptors", str(descriptors)]
        cmd += [x for f in buildpaths.raw_roots(a.build) for x in ("--raw", str(f))]
        cmd += [x for f in buildpaths.catalogs(a.build) for x in ("--catalog", str(f))]
        cmd += [x for path in grids.values() for x in ("--grid", str(path))]
        done = subprocess.run(cmd, cwd=a.site, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if done.returncode or not out.exists():
            sys.exit("the hit-zone generator failed: " + (done.stderr or done.stdout)[-800:])
        made, proof = json.loads(out.read_text(encoding="utf-8")), json.loads(evidence.read_text(encoding="utf-8"))
        soldier = proof["soldierMaterials"]
    paths = {n: a.site / "data" / f"{n}.json" for n in ("hit_zones", "balance_tables", "attachments")}
    texts = {n: p.read_bytes().decode("utf-8") for n, p in paths.items()}
    docs = {n: json.loads(t) for n, t in texts.items()}
    site = docs["hit_zones"]["weapons"]
    equal, different = compare(site, made["weapons"])
    print(f"hit zones: {len(site)} weapons, {equal} values equal, {len(different)} different")

    reader = reader_module("hit_zones", a.site / "scripts/frosty-hit-zones.py")
    types, _ = reader.type_descriptors(descriptors)
    opened = {route: reader.MaterialGrid(path, types) for route, path in grids.items()}
    materials, rows, table = sorted({w["projectileMaterial"] for w in made["weapons"].values()}), 0, None
    for route, grid in opened.items():
        for source in materials:
            for target in (v for v in soldier.values() if isinstance(v, int)):
                found = collateral_rows(grid, source, target)
                table = table or (found[0] if len(found) == 1 else None)
                if found == [table]:
                    rows += 1
                else:
                    different.append(f"collateral row, {route.split('/')[-2]} material {source} on {target}: {found}")
    print(f"collateral: {rows} of {len(grids) * len(materials) * 3} rows are the same table {[shorten(x) for x in table or []]}")
    if rows != len(grids) * len(materials) * 3:
        sys.exit("\n".join(["DIFFERENT " + line for line in different] + ["the collateral values need one shared table"]))
    export = reader_module("frosty_raw_tree", a.site / "scripts/frosty-raw-tree.py").RawExport(
        buildpaths.raw_roots(a.build), descriptors, buildpaths.catalogs(a.build))
    collateral = docs["balance_tables"]["COLLATERAL_MULT_OVERRIDE"]
    values, wrong, puts, swapped = site_collateral(a, reader, export, proof["weapons"], table, collateral)
    different += wrong
    print(f"collateral on the site: {values} values equal, {len(wrong)} different")
    for weapon, choice, value in puts:
        collateral.setdefault(weapon, {})[choice] = shorten(value)
    bullets, wrong = magazine_bullets(reader, opened, export, soldier, table, made["weapons"], swapped, docs["attachments"]["WEAPON_MAG"])
    different += wrong
    print(f"magazines with their own bullet: {bullets} values equal, {len(wrong)} different")
    for line in different:
        print("DIFFERENT", line)
    if a.write and different:
        docs["hit_zones"]["weapons"] = made["weapons"] if compare(site, made["weapons"])[1] else site
        for name, doc in docs.items():
            text = json.dumps(doc, ensure_ascii=False, indent=2) + "\n"
            if text != texts[name].replace("\r\n", "\n"):
                paths[name].write_text(text, encoding="utf-8", newline="\r\n" if "\r\n" in texts[name] else "\n")
                print(f"WROTE data/{name}.json")
        return
    if different or not equal or not rows or not values:
        sys.exit(1)


if __name__ == "__main__":
    main()
