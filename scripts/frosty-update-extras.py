"""What else changed in a game update, outside the weapon change lists (update guide, Stage 8 "Other lists").

Three reports for the final update report, all from files the run already holds (no Frosty):

  1. Changed player-facing files outside weapons: per folder group, the files whose catalog SHA-1 changed,
     were added or were removed, and every changed file that SHRANK (a removed element; 2.1.3.0: the kill
     feed entry cell lost 258 bytes when the bot marker stopped showing). Levels, sound, animation, art
     and textures are left out; they change by the thousand on every update.
  2. Attachment menu records (AAM_*) that share one key set (Field_1636b8bd) but show different in-game
     names (2.1.3.0: the M39 EMR S-VPS 6.00x and NFX 8.00x records).
  3. Kill-switch rows (KST_* tables) added, removed or flipped. A stored true on an unlock row means
     switched off: content added that way is in the files but not offered, and a server-side switch can
     release it with no client update (2.1.3.0: the Thermal 1.00x on 70 weapons, the Switchblade launcher).

usage: python scripts/frosty-update-extras.py --old <builds/old> --new <builds/new> --out <report.md>
"""
import argparse, collections, importlib.util, json, re, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
_bp = importlib.util.spec_from_file_location("buildpaths", HERE / "buildpaths.py")
buildpaths = importlib.util.module_from_spec(_bp); _bp.loader.exec_module(buildpaths)
SKIP = re.compile(r"(?i)(^|/)(levels?|sound|audio|vo|animations?|art|textures?|images|fx/(?!weapons/logic)|"
                  r"characters|vehicles/.*/art|cinematics?|skins)(/|$)|/(T|OV|OB|MAT|SK|AS)_[^/]*$|MotionMachine")
AREAS = ("Common/UI/", "Common/GameSetup/", "Common/Gameplay/", "Common/FX/Weapons/Logic/", "Game/GlacierMP/",
         "Common/Hardware/Gadgets/", "Common/Hardware/Vehicles/", "Persistence/")


def catalog(build):
    doc = json.load(open(build / "capture/collection/asset-catalog.json", encoding="utf-8-sig"))
    return {a["path"]: a for a in doc["assets"]}


def group(path):
    parts = path.split("/")
    return "/".join(parts[:4 if parts[0] == "Game" else 3])


def changed_files(old, new):
    rows = []
    for path in sorted(set(old) | set(new)):
        if not path.startswith(AREAS) or SKIP.search(path) or path.startswith("Common/Hardware/Weapons/"):
            continue
        o, n = old.get(path), new.get(path)
        if o and n and o["sha1"] == n["sha1"]:
            continue
        kind = "changed" if o and n else "added" if n else "removed"
        rows.append((path, kind, o["originalBytes"] if o else None, n["originalBytes"] if n else None))
    return rows


def decode(build, pattern):
    """Decoded assets of every raw file matching the glob pattern in the build's captures."""
    cap = build / "capture"
    files = {}
    for raw in buildpaths.raw_roots(build):
        for f in raw.rglob(pattern):   # later folders win: the multiplayer copy is the one the game reads
            files[f.relative_to(raw).as_posix().lower()] = f
    with tempfile.TemporaryDirectory() as tmp:
        lst, out = Path(tmp) / "list.txt", Path(tmp) / "decoded.json"
        lst.write_text("\n".join(str(f) for f in files.values()), encoding="utf-8")
        subprocess.run([sys.executable, "-I", str(HERE.parent / "site-scripts" / "frosty-ebx-decode.py"), "--descriptors",
                        str(buildpaths.descriptors(build)), "--ebx-list", str(lst), "--out", str(out)],
                       check=True, capture_output=True)
        return json.load(open(out, encoding="utf-8"))["assets"]


def kill_switches(build):
    """{(table, row name): stored bool} for every KST_* row (Class_18d40008, Field_42c8b257)."""
    rows = {}
    for path, asset in decode(build, "KST_*.ebx").items():
        for o in asset["objects"]:
            if o.get("$class") == "Class_18d40008":
                rows[(Path(path).stem, o.get("Field_0c59fa06"))] = o.get("Field_42c8b257")
    return rows


def kill_switch_lines(old, new):
    added = sorted(k for k in new if k not in old)
    removed = sorted(k for k in old if k not in new)
    flipped = sorted(k for k in new if k in old and new[k] != old[k])
    out = [f"{len(old)} rows before, {len(new)} after: {len(added)} added, {len(removed)} removed, {len(flipped)} flipped. "
           "On an unlock row a stored true means switched off.", ""]
    items = collections.defaultdict(list)
    for table, name in added:   # U_PRG_<weapon>_<slot>_<item> rows collapse to one line per item
        m = re.match(r"U_PRG_[^_]+_(.+)$", name or "")
        items[(table, m.group(1) if m else name, new[(table, name)])].append(name)
    out += ["### Added", ""]
    out += [f"- `{table}` `{item}`: stored {str(value).lower()}" + (f" on {len(names)} rows" if len(names) > 1 else "")
            for (table, item, value), names in sorted(items.items(), key=lambda kv: (not kv[0][2], kv[0][0], str(kv[0][1])))] or ["None."]
    out += ["", "### Flipped", ""]
    out += [f"- `{t}` `{n}`: {str(old[(t, n)]).lower()} to {str(new[(t, n)]).lower()}" for t, n in flipped] or ["None."]
    out += ["", "### Removed", ""]
    out += [f"- `{t}` `{n}` (was {str(old[(t, n)]).lower()})" for t, n in removed] or ["None."]
    return out, len(added), len(removed), len(flipped)


def duplicate_keys(build):
    """[(AAM file, [(label, in-game name), ...])] for key sets shared by records with different names."""
    cap = build / "capture"
    strings = {}
    for line in open(cap / "fs_us_loc.strings.tsv", encoding="utf-8", errors="replace"):
        key, _, text = line.rstrip("\n").partition("\t")
        try:
            strings[int(key, 16)] = text
        except ValueError:
            pass
    assets = decode(build, "AAM_*.ebx")
    found = []
    for path, asset in sorted(assets.items()):
        objs, by = asset["objects"], collections.defaultdict(list)
        for o in objs:
            keys = o.get("Field_1636b8bd")
            if not keys:
                continue
            ref = (o.get("Field_fd698f51") or {}).get("$ref")
            name = strings.get((objs[ref].get("Field_3d34898a") or 0) & 0xFFFFFFFF) if ref is not None and ref < len(objs) else None
            by[tuple(sorted(keys))].append((o.get("Field_55aded8d"), name))
        for recs in by.values():
            if len({n for _, n in recs}) > 1:
                found.append((Path(path).stem, recs))
    return found


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--old", type=Path, required=True, help="previous build folder (builds/<old>)")
    ap.add_argument("--new", type=Path, required=True, help="new build folder (builds/<new>)")
    ap.add_argument("--out", type=Path, required=True, help="Markdown report to write")
    ap.add_argument("--min-shrink", type=int, default=32, help="smallest size drop, in bytes, listed as shrunk")
    a = ap.parse_args()
    rows = changed_files(catalog(a.old), catalog(a.new))
    groups = collections.defaultdict(lambda: collections.Counter())
    for path, kind, ob, nb in rows:
        g = groups[group(path)]
        g[kind] += 1
        g["bytes"] += (nb or 0) - (ob or 0)
    shrunk = sorted(((ob - nb, path, ob, nb) for path, kind, ob, nb in rows if kind == "changed" and ob - nb >= a.min_shrink), reverse=True)
    dups = duplicate_keys(a.new)
    out = [f"# What else changed: {a.old.name} to {a.new.name}", "",
           f"Player-facing files outside weapons whose catalog SHA-1 changed: {len(rows)} in {len(groups)} folder groups. "
           "A changed file is often only rebuilt; a file that shrank lost something.", "",
           "## Files that shrank", "", "| Bytes lost | File | Old | New |", "|---|---|---|---|"]
    out += [f"| {d} | `{p}` | {ob} | {nb} |" for d, p, ob, nb in shrunk] or ["| – | none | | |"]
    out += ["", "## Changed folder groups", "", "| Folder | Changed | Added | Removed | Byte change |", "|---|---|---|---|---|"]
    out += [f"| `{g}` | {c['changed']} | {c['added']} | {c['removed']} | {c['bytes']:+d} |"
            for g, c in sorted(groups.items(), key=lambda kv: -(kv[1]['changed'] + kv[1]['added'] + kv[1]['removed']))]
    out += ["", "## Attachment records sharing one key set with different in-game names", ""]
    out += [f"- `{f}`: " + "; ".join(f"{label} = \"{name}\"" for label, name in recs) for f, recs in dups] or ["None."]
    ks, n_add, n_rem, n_flip = kill_switch_lines(kill_switches(a.old), kill_switches(a.new))
    out += ["", "## Kill-switch rows", ""] + ks
    a.out.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{len(rows)} changed files in {len(groups)} groups, {len(shrunk)} shrank, {len(dups)} duplicate-key records with different names, "
          f"kill switches +{n_add} -{n_rem} ~{n_flip} -> {a.out}")


if __name__ == "__main__":
    main()
