r"""First assignment of the four change lists: noise and new content settled, the rest grouped to read.

  python scripts/frosty-update-assign.py --run <run folder> --old-build <a> --new-build <b> [--build-rules <json>]

Reads the run folder's sem-changes.tsv (weapon files), registry-diff.tsv, equipment-list-diff.tsv and
sight-changes.tsv, and gives every row a group and an assignment before anyone reads it. Writes
  assign-start.tsv  list, row, group, assignment, reason: one line per row of the four lists
  to-read.md        the new content, one line per item; the attachments players gained or lost, from the
                    availability conditions of the site's frosty-availability.py read in both builds; then
                    every group left to judge, one line each
and prints the counts. A reader works from to-read.md and opens rows only where a line needs it.

Assignments:
  new content: <item>  A new weapon (a loadout menu list of the new build imports its Equipment file and none
                of the old build's did), or a new attachment (added to an equipment list, and offered by no
                released weapon of the old build: absent there, or switched off).
                A weapon in the files that no loadout menu list imports yet counts too, marked not released.
                For a weapon: every row of a file, registry row or eye record that carries its internal
                name. For a new attachment: the files that carry its name, and elsewhere ONLY pure additions
                that name it (an added object or list entry whose own added objects reach its files).
                A changed or removed value is never settled this way, so a change to something players
                already have stays in the reading list.
  noise: ...    N-LAYOUT-NEW  a field listed in the build rules appears with no old value: new in this build's
                              type layout, while it takes one value across its class in the list
                N-LAYOUT      a field appears holding a default value (same one-value test) or disappears
                              holding one
                N-REBAKE      any row of a compiled graph source (PresEx_, SimEx_): index and hash re-bake.
                              A real change in a graph shows in the graph-body diff, not here
                N-OFFSET      a boxed-value byte offset moved
                N-INDEX       an ability branch order index changed
                N-TEXT        a name pointer of an attachment menu file (AAM_) moved. The in-game texts are
                              compared per record instead; a record whose text changed is its own line to read
                N-BINDING     the pointer from a field to its registry row moved; the rows and their values are
                              in the registry list
                N-RELABEL     a registry row whose label text changed, with an equal value in its new row
                N-DEPOT       a sight's lens file changed bytes while none of its decoded values did
  same change   a registry row that repeats a change its weapon file also has (same file, same old and new)
  out of scope  REDSEC registry rows (flagged by the diff, or by name) and the REDSEC loot buckets
  read          everything else, grouped: the same change on several weapons is one line

The build rules file (docs/updates/<build>-assign-rules.json) is small and per build:
{"newLayoutFields": ["Field_a.Field_b", ...]}: key paths (list indexes written as []) that are new in the
build's layout. Find them as the paths that appear on every object of a class with one value.
"""
import argparse, collections, functools, importlib.util, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULTS = {"", "[]", "0", "0.0", "False", "None", "null", "True"}
GUID = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
RECORD = ("Class_ccf7da47", "Class_7f133c7b")   # an attachment's record in an AAM_ file
LOOT = "MutatorDatabase_Loot"
REDSEC = re.compile(r"(^|[_ ])(BR|RR)(_|$| )|Granite|RapidRoyale", re.I)   # its rows by name, outside GRX_Weapons


def module(name, path):
    if str(path.parent) not in sys.path:
        sys.path.append(str(path.parent))   # a site script imports its neighbours
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def base(route):
    return route.replace("\\", "/").split("/")[-1]


def norm(keypath):
    return re.sub(r"\[\d+\]", "[]", keypath.split("|", 1)[1]) if "|" in keypath else ""


def tokens(text):
    """The name parts of a route, row or bundle name, lower case: folder names and everything between _ . and spaces."""
    return set(re.split(r"[/_.\s\[\]\"]+", text.lower()))


# ---------------------------------------------------------------- one build's files
class Build:
    def __init__(self, label, bp, dec, datamining):
        self.dec = dec
        held = bp.index(label, datamining)
        self.routes = {k: v[0] for k, v in held.items()}   # lower-case route -> route as stored
        self.files = {k: v[1] for k, v in held.items()}
        self.types = dec.type_descriptors(Path(bp.descriptors(label, datamining)))
        self.byguid = {}
        for path in bp.catalogs(label, datamining):
            for asset in json.loads(Path(path).read_text(encoding="utf-8-sig"))["assets"]:
                self.byguid.setdefault(asset["guid"].lower(), asset["path"])
        self.strings = {}
        for line in open(bp.strings(label, datamining), encoding="utf-8"):
            key, tab, text = line.rstrip("\n").partition("\t")
            if tab:
                self.strings[int(key, 16)] = text

    # routes, get and path are the interface the functions of the site's frosty-availability.py read
    @functools.lru_cache(maxsize=None)
    def get(self, route):
        path = self.files.get(route.lower())
        return self.dec.Ebx(Path(path), self.types, exact_floats=True).decode() if path else None

    def path(self, guid):
        return self.byguid.get(guid.lower())

    def objects(self, route):
        return (self.get(route) or {"objects": []})["objects"]

    def text(self, number):
        return self.strings.get(int(number) & 0xFFFFFFFF)


# ---------------------------------------------------------------- the new items
def split(attachment):
    """(weapon, record name) of Attachment_<W>_<record name>, lower case."""
    kind, weapon, stem = (base(attachment).lower().split("_", 2) + ["", ""])[:3]
    return (weapon, stem) if kind == "attachment" else ("", "")


def offered_attachments(av, build, weapons):
    """{(weapon, record name)} a player can equip: listed, bound to an ability branch and not switched off."""
    switches, registries = av.kill_switch_rows(build)
    if not registries:
        raise SystemExit("STOP: no kill-switch registry in a build's capture")
    out = set()
    for route in sorted(build.routes):
        if base(route).startswith("equipment_") and base(route).split("_", 1)[1] in weapons:
            weapon, records = av.analyse_weapon(build, route.rsplit("/", 1)[0], switches)
            out |= {(weapon, split(r)[1]) for r, info in records.items() if info["offered"]}
    return out


class Items:
    """New weapons and new attachments, and which of them a name or an added object belongs to."""

    def __init__(self, old, new, equipment_rows):
        av = module("frosty_availability", HERE.parent / "site-scripts" / "frosty-availability.py")
        before, after = av.released_weapons(old)[0], av.released_weapons(new)[0]
        if not before or not after:
            raise SystemExit("STOP: no released weapon found in a build's loadout menu lists")
        self.weapons = sorted(after - before)
        self.left = sorted(before - after)
        # Gadgets and throwables have an Equipment file too, but no attachments of their own.
        fitted = {split(r)[0] for r in new.routes if base(r).startswith("attachment_")}
        self.pending = sorted({base(r).split("_", 1)[1] for r in new.routes if base(r).startswith("equipment_")} & fitted - after - before)
        offered = [offered_attachments(av, side, names) for side, names in ((old, before), (new, after))]
        if not offered[0]:
            raise SystemExit("STOP: no attachment found on offer in the old build")
        self.new = new
        before_stems = {stem for _, stem in offered[0]}
        added = collections.defaultdict(set)
        for equipment, change, attachment in equipment_rows:
            weapon, stem = split(attachment)
            if change == "added" and stem and stem not in before_stems and weapon in before:
                added[stem].add(weapon)
        self.gained, self.lost = collections.defaultdict(list), collections.defaultdict(list)
        for found, pairs in ((self.gained, offered[1] - offered[0]), (self.lost, offered[0] - offered[1])):
            for weapon, stem in sorted(pairs):
                if weapon in before and weapon in after:
                    found[stem].append(weapon)
        self.attachments = dict(sorted(added.items()))
        self.names = {stem.split("_", 1)[-1]: stem for stem in self.attachments}   # fml19 -> scp_fml19
        self.longest = sorted(self.names, key=len, reverse=True)
        self.guids = {}   # every object of an item's own files -> the item
        for route in new.routes:
            item = self.of_name(base(route))
            if item and not base(route).lower().startswith(("t_", "md_")) and "mesh" not in route:
                for o in self.safe(route):
                    if o.get("$guid"):
                        self.guids.setdefault(o["$guid"].lower(), item)

    def safe(self, route):
        try:
            return self.new.objects(route)
        except Exception:   # a resource the decoder does not read has no objects to point at
            return []

    def of_weapon(self, name):
        parts = tokens(name)
        return next(("weapon " + w for w in self.weapons + self.pending if w in parts), None)

    def of_name(self, name):
        low = name.lower()
        return next(("attachment " + self.names[n] for n in self.longest if re.search(r"(?<![a-z0-9])%s(?![a-z0-9])" % re.escape(n), low)), None)

    def names_in(self, value):
        """The items named by one decoded value: imports, object guids and texts, not local references."""
        if isinstance(value, dict):
            if "$import" in value:
                route = self.new.path(value["$import"]["fileGuid"])
                item = self.of_name(base(route)) if route else None
                return {item} if item else set()
            return {i for k, v in value.items() if k != "$ref" for i in self.names_in(v)}
        if isinstance(value, list):
            return {i for v in value for i in self.names_in(v)}
        if isinstance(value, str):
            item = self.guids.get(value.lower()) or self.of_name(value)
            return {item} if item else set()
        return set()


def imports(value, build):
    """Routes of every import under a decoded value."""
    if isinstance(value, dict):
        if "$import" in value:
            path = build.path(value["$import"]["fileGuid"])
            return {path} if path else set()
        return {p for v in value.values() for p in imports(v, build)}
    return {p for v in value for p in imports(v, build)} if isinstance(value, list) else set()


def refs(value):
    if isinstance(value, dict):
        if set(value) == {"$ref"}:
            return {value["$ref"]} if isinstance(value["$ref"], int) else set()
        return {r for v in value.values() for r in refs(v)}
    return {r for v in value for r in refs(v)} if isinstance(value, list) else set()


def added_objects(items, route, guids):
    """{guid of an added object of this file: item}. An added object belongs to an item when it, or the added objects
    below it, name the item and no other; or when every added object that points at it belongs to that item."""
    objects = items.new.objects(route)
    added = {i for i, o in enumerate(objects) if (o.get("$guid") or "") in guids}
    down = {i: refs(objects[i]) & added - {i} for i in added}
    direct = {i: items.names_in({k: v for k, v in objects[i].items() if k != "$guid"}) for i in added}

    def reach(i):
        seen, todo = set(), [i]
        while todo:
            j = todo.pop()
            if j not in seen:
                seen.add(j); todo += down[j]
        return seen
    owner = {}
    for i in added:
        found = set().union(*(direct[j] for j in reach(i)))
        if len(found) == 1:
            owner[i] = next(iter(found))
    parents = collections.defaultdict(set)
    for i in added:
        for j in down[i]:
            parents[j].add(i)
    moved = True
    while moved:
        moved = False
        for j in added - owner.keys():
            above = {owner.get(p) for p in parents[j]}
            if len(above) == 1 and None not in above:
                owner[j] = above.pop(); moved = True
    return {objects[i]["$guid"]: item for i, item in owner.items()}


# ---------------------------------------------------------------- list 1: the weapon files
def appearing_values(rows):
    """(class, key path) -> the set of values a field takes where it appears with no old value."""
    seen = {}
    for route, cls, match, keypath, kind, old, new in rows:
        if old == "<absent>":
            seen.setdefault((cls, norm(keypath)), set()).add(new)
    return seen


def noise(row, new_layout, appearing):
    """The rules that need no decoded file: (group, assignment, reason) or None."""
    route, cls, match, keypath, kind, old, new = row
    name, path = base(route), norm(keypath)
    # A field the layout gained holds one value on every object of its class. Where it holds several,
    # the values are data, and the rows go on to be grouped as changes.
    uniform = len(appearing.get((cls, path), ())) <= 1
    if path in new_layout and old == "<absent>" and uniform:
        return "N-LAYOUT-NEW", "noise: layout field at its default", f"{path} <absent> -> {new}: field new in this build's layout"
    if kind == "scalar" and ((old == "<absent>" and new in DEFAULTS and uniform) or (new == "<absent>" and old in DEFAULTS)):
        return "N-LAYOUT", "noise: layout field at its default", f"{path} {old} -> {new}: field the new type layout adds or drops, default value"
    if re.match(r"(PresEx|SimEx)_", name):
        return "N-REBAKE", "noise: graph re-bake", f"{cls} {path or kind}: compiled-graph index or hash re-bake"
    if "$boxedValue" in path and re.search(r"[Oo]ffset", path):
        return "N-OFFSET", "noise: offset", f"{path} {old} -> {new}: boxed-value byte offset (value itself unchanged)"
    if cls == "Class_74f6b9e4" and path == "Field_7c137a8a":
        return "N-INDEX", "noise: index shift", f"ability branch order index {old} -> {new}"
    if path.endswith("Field_6b28f68f"):
        return "N-BINDING", "noise: registry binding", "which registry row a field is bound to; the row and its value are in the registry list"
    if name.startswith("AAM_") and path in ("Field_3d34898a", "Field_fd698f51") and kind == "scalar":
        return "N-TEXT", "noise: name pointer", "in-game texts are compared per record (to-read.md)"
    return None


def record_texts(build, route):
    """{record guid: (internal label, in-game name)} of an AAM_ file."""
    objects = build.objects(route)
    out = {}
    for o in objects:
        if o["$class"] in RECORD and isinstance(o.get("Field_fd698f51"), dict) and "$ref" in o["Field_fd698f51"]:
            out[o["$guid"]] = (o.get("Field_55aded8d"), build.text(objects[o["Field_fd698f51"]["$ref"]]["Field_3d34898a"]))
    return out


def weapon_of(route):
    """Internal name of the weapon a file belongs to, or None for a shared file."""
    m = re.search(r"/weapons/([^/_]+)/([^/]+)/", route, re.I)
    if m:
        return m.group(2)
    m = re.match(r"(?:AAM|GS|PKG|HIAO|Attachment|Equipment)_([A-Za-z0-9]+)", base(route))
    return m.group(1) if m else None


def readable(value, route, sides, side):
    """A row value with imports, object guids and local references written as names, and the weapon's own name as <W>."""
    build = sides[side]

    def imported(m):
        path = build.path(re.search(GUID, m.group(0)[m.group(0).index("fileGuid"):]).group(0))
        return base(path) if path else "unknown asset"
    text = re.sub(r"\"?import:\{.*?\}\"?", imported, value.replace('\\"', '"'))

    def local(m):
        o = next((o for o in build.objects(route) if o.get("$guid") == m.group(2)), None)
        return "%s[%s]" % (m.group(1), " ".join(sorted(map(base, imports(o, build))))) if o else m.group(1)
    text = re.sub(r"\"?ref:(\w+)@(%s)\"?" % GUID, local, text)
    text = re.sub(GUID, "<guid>", text)
    weapon = weapon_of(route)
    return re.sub(re.escape(weapon), "<W>", text, flags=re.I) if weapon else text


def weapon_rows(rows, items, sides, new_layout):
    appearing = appearing_values(rows)
    added = collections.defaultdict(set)
    for r in rows:
        if r[4] == "obj-added" and r[2] == "guid":
            added[r[0]].add(r[3])
    owner = {route: added_objects(items, route, guids) for route, guids in added.items()}
    out = []
    for row in rows:
        route, cls, match, keypath, kind, old, new = row
        name, path = base(route), norm(keypath)
        item = items.of_weapon(route) or items.of_name(name)
        if not item and kind == "obj-added":
            item = owner.get(route, {}).get(keypath)
        if not item and kind == "list-added":
            found = {items.of_name(base(p)) for g in re.findall(GUID, new) if (p := sides[1].path(g))} | {items.guids.get(g) for g in re.findall(GUID, new)}
            found |= {owner.get(route, {}).get(g) for g in re.findall(r"ref:\w+@(%s)" % GUID, new)}
            found.discard(None)
            item = found.pop() if len(found) == 1 else None
        if item:
            out.append((item, "new content: " + item, f"{cls} {kind} {path}"))
            continue
        quiet = noise(row, new_layout, appearing)
        if quiet:
            out.append(quiet)
            continue
        weapon = weapon_of(route)
        family = re.sub(re.escape(weapon), "<W>", name, flags=re.I) if weapon else name
        a, b = readable(old, route, sides, 0), readable(new, route, sides, 1)
        if kind in ("obj-added", "obj-removed"):
            side = 1 if kind == "obj-added" else 0
            o = next((o for o in sides[side].objects(route) if o.get("$guid") == keypath), {})
            what = re.sub(re.escape(weapon or "\0"), "<W>", " ".join(sorted(map(base, imports(o, sides[side])))), flags=re.I)
            a, b = ("", what) if side else (what, "")
        if name.startswith("AAM_") and path == "Field_1636b8bd[]":
            a, b = "", "lookup keys without a stored name"
        # Fields of one class that move together are one line; the reason keeps the field.
        out.append((f"W|{family}: {cls} {kind}: {a[:160] or '-'} -> {b[:160] or '-'}", "read", path))
    # The in-game names behind the pointers, compared record by record.
    texts = collections.defaultdict(list)
    for route in sorted({r[0] for r in rows if base(r[0]).startswith("AAM_")}):
        if items.of_weapon(route):
            continue
        before, after = record_texts(sides[0], route), record_texts(sides[1], route)
        for guid in sorted(before.keys() | after.keys()):
            x, y = before.get(guid), after.get(guid)
            if x and y and x[1] == y[1] or not x and items.of_name(str(y[0])):
                continue
            texts[f'attachment name in the menu: "{x[1] if x else "(no record)"}" -> "{y[1] if y else "(record removed)"}"'].append(weapon_of(route))
    return out, texts


# ---------------------------------------------------------------- list 2: the tweakable registries
def relabel(value):
    if isinstance(value, dict):
        return {k: relabel(v) for k, v in value.items()}
    if isinstance(value, list):
        return [relabel(v) for v in value]
    return re.sub(r" - .*?(?=\.[A-Za-z_]|$)", "", value) if isinstance(value, str) else value


def registry_rows(rows, items, weapon_list, sides):
    twins, labelled = collections.defaultdict(lambda: collections.defaultdict(list)), set()
    files = [{base(r) for r in side.routes} for side in sides]
    for r in rows:
        asset, change, name, field, old, new, redsec = r
        if change in ("added", "removed") and not field:
            value = old if change == "removed" else new
            try:
                value = json.dumps(relabel(json.loads(value)), sort_keys=True)
            except ValueError:
                pass
            twins[(asset, relabel(name))][change].append(value)
            if " - " in name:
                labelled.add((asset, relabel(name)))
    in_files = collections.defaultdict(set)   # weapon file -> the old/new pairs of its changed scalars
    for route, cls, match, keypath, kind, old, new in weapon_list:
        if kind in ("scalar", "list-item-changed"):
            in_files[base(route)].add((number(old), number(new)))
    out = []
    for asset, change, name, field, old, new, redsec in rows:
        registry = base(asset)
        item = items.of_weapon(name) or items.of_name(name)
        twin = twins.get((asset, relabel(name)), {})
        if registry == LOOT or redsec == "1" or registry != "GRX_Weapons" and REDSEC.search(name):
            out.append(("OUT-REDSEC", "out of scope: REDSEC", f"{registry} {change}"))
        elif item and change == "added":
            out.append((item, "new content: " + item, f"{registry} row added, stored {stored(new)}"))
        elif change in ("added", "removed") and not field and (asset, relabel(name)) in labelled and twin.get("added") and sorted(twin["added"]) == sorted(twin.get("removed", [])):
            out.append(("N-RELABEL", "noise: registry row relabelled", f"{registry}: equal value in the row's old and new name"))
        elif change == "changed" and (pair := (number(old), number(new))) in in_files[name.split(".")[0]] and None not in pair:
            out.append(("SAME", "same change as in its file", f"{name.split('.')[0]} holds the same {old} -> {new}"))
        elif change == "added" and (own := name.split(".")[0].split(" - ")[0]).lower() in files[1] - files[0]:
            line = f"{registry} added: rows of {own}, a file this build adds"
            out.append(("R|" + line, "read", line))
        else:
            head = re.sub(r"\[\d+\]", "[]", name.split(".")[0])
            tail = name.split(".")[-1] if "." in name else ""
            value = f"{old} -> {new}" if change == "changed" else stored(new or old)
            one = change == "changed" or "." in name
            line = f"{registry} {change}: " + (f"{head}{'.' + tail if tail else ''} {field} {value}"[:200] if one else "separate rows")
            out.append(("R|" + line, "read", name if not one else line))
    return out


def number(text):
    try:
        return round(float(text), 6)
    except (TypeError, ValueError):
        return None


def stored(text):
    try:
        value = json.loads(text)
    except ValueError:
        return text[:60]
    return str(value.get("Field_42c8b257", "(container)") if isinstance(value, dict) else value)[:60]


# ---------------------------------------------------------------- lists 3 and 4: equipment lists, sights
def equipment_rows(rows, items):
    out = []
    for equipment, change, attachment in rows:
        weapon = equipment.split("_", 1)[1]
        stem = "_".join(attachment.split("_")[2:])
        item = items.of_weapon(equipment) or ("attachment " + stem.lower() if change == "added" and stem.lower() in items.attachments else None)
        out.append((item, "new content: " + item, f"{attachment} added") if item else
                   (f"E|{stem or equipment} {change}", "read", weapon))
    return out


def sight_rows(rows, items):
    depot = lambda key: key.split(" ", 1)[1] if key.startswith("lens-depot ") else None
    with_values = {key.split("#")[0] for section, key, *_ in rows if section == "lens"}
    kinds = {depot(key): kind for section, key, kind, *_ in rows if section == "file" and depot(key)}
    copies = collections.defaultdict(set)   # one decoded copy of a lens file (name#n) -> kinds of its rows
    for section, key, kind, *_ in rows:
        if section == "lens":
            copies[key.split(" ")[0]].add(kind)
    out = []
    for section, key, kind, old, new in rows:
        name = depot(key) if section == "file" else key.split("#")[0] if section == "lens" else key.split(" ", 1)[1]
        item = items.of_weapon(key) or (items.of_name(re.sub(r"canted(?=[a-z])", "canted", name or key)) or by_bundle(items, name or key) if kind == "added" else None)
        if item:
            out.append((item, "new content: " + item, f"{section} row {kind}"))
        elif section == "file" and depot(key) and kind == "changed" and name not in with_values:
            out.append(("N-DEPOT", "noise: lens file bytes only", f"{name}: no decoded lens value differs"))
        elif section != "eye" and kinds.get(name) in ("added", "removed") and kind == kinds[name]:
            what = "new lens file" if kind == "added" else "lens file gone, or not read this time (see the sight export's depots not read)"
            out.append((f"S|{name} {kind}", "read", f"{name}: {what}"))
        elif section == "lens" and kind != "changed" and copies[key.split(" ")[0]] == {kind}:
            copy = key.split(" ")[0]
            out.append((f"S|{copy} {kind}", "read", f"{copy}: every value of this copy of the lens file {kind}"))
        else:
            out.append((f"S|{section} {key} {kind}", "read", f"{key} {kind}: {old[:80] or '-'} -> {new[:80] or '-'}"))
    return out


def by_bundle(items, name):
    """Sight bundles write a sight's name in one word with the weapon or mount after it (cantedfml19, fml19_picatinny)."""
    return next(("attachment " + items.names[n] for n in items.longest if n.replace("_", "") in tokens(name)), None)


# ---------------------------------------------------------------- output
def some(names, limit=8):
    return ", ".join(names[:limit]) + (f" and {len(names) - limit} more" if len(names) > limit else "")


def read_tsv(path):
    return [l.rstrip("\n").split("\t") for l in open(path, encoding="utf-8")][1:]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", type=Path, required=True)
    ap.add_argument("--old-build", required=True)
    ap.add_argument("--new-build", required=True)
    ap.add_argument("--build-rules", type=Path)
    ap.add_argument("--out", type=Path, help="folder to write to (default: the run folder)")
    ap.add_argument("--datamining")
    a = ap.parse_args()
    bp = module("buildpaths", HERE / "buildpaths.py")
    dec = module("frosty_ebx_decode", HERE.parent / "site-scripts" / "frosty-ebx-decode.py")
    sides = [Build(b, bp, dec, a.datamining or bp.DATAMINING) for b in (a.old_build, a.new_build)]
    lists = {name: read_tsv(a.run / f) if (a.run / f).is_file() else [] for name, f in (
        ("weapon", "sem-changes.tsv"), ("registry", "registry-diff.tsv"), ("equipment", "equipment-list-diff.tsv"), ("sight", "sight-changes.tsv"))}
    new_layout = set(json.loads(a.build_rules.read_text(encoding="utf-8")).get("newLayoutFields", [])) if a.build_rules else set()
    items = Items(sides[0], sides[1], lists["equipment"])
    done = {}
    done["weapon"], texts = weapon_rows(lists["weapon"], items, sides, new_layout)
    done["registry"] = registry_rows(lists["registry"], items, lists["weapon"], sides)
    done["equipment"] = equipment_rows(lists["equipment"], items)
    done["sight"] = sight_rows(lists["sight"], items)

    out = a.out or a.run
    groups = collections.defaultdict(list)
    with open(out / "assign-start.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("list\trow\tgroup\tassignment\treason\n")
        for name, result in done.items():
            assert len(result) == len(lists[name])
            for i, (group, assignment, reason) in enumerate(result, 1):
                f.write(f"{name}\t{i}\t{group}\t{assignment}\t{reason}\n")
                groups[(name, group, assignment)].append((i, reason))
    counts = {name: dict(collections.Counter(re.sub(r"^(new content|noise|out of scope).*", r"\1", r[1]) for r in result).most_common())
              for name, result in done.items()}
    to_read = {k: v for k, v in groups.items() if k[2] == "read"}
    lines = [f"# Change lists to read: {a.old_build} to {a.new_build}", "",
             "Rows are 1-based data lines of the list named; `assign-start.tsv` holds the group of every row.", "", "## New content", "",
             "Judge each item once: is it switched on, is it on the site, and follow the new-content page.", "",
             "| Item | Weapon file rows | Registry rows | Equipment rows | Sight rows | Kill switches stored |", "|---|---|---|---|---|---|"]
    for item in ["weapon " + w for w in items.weapons + items.pending] + ["attachment " + s for s in items.attachments]:
        n = {name: sum(r[0] == item for r in result) for name, result in done.items()}
        switches = collections.Counter(stored(r[5]) for r, d in zip(lists["registry"], done["registry"]) if d[0] == item and r[2].startswith("U_PRG_"))
        on = (f" (on {len(items.attachments[item.split(' ')[1]])} weapons)" if item.startswith("attachment")
              else " (**not released**: in no loadout menu list)" if item.split(" ")[1] in items.pending else "")
        lines.append(f"| {item}{on} | {n['weapon']} | {n['registry']} | {n['equipment']} | {n['sight']} | "
                     + (", ".join(f"{v} x{c}" for v, c in switches.items()) or "none added") + " |")
    if items.left:
        lines += ["", "Weapons no longer in a loadout menu list: " + ", ".join(items.left)]
    lines += ["", "## Attachments players gained or lost on weapons that were already out", "",
              "From the four availability conditions of both builds, kill switches included.", ""]
    for word, found in (("Gained", items.gained), ("Lost", items.lost)):
        lines += [f"- {word}: {stem} [{len(w)}: {some(w)}]" for stem, w in sorted(found.items())] or [f"- {word}: none"]
    for name, title in (("weapon", "Weapon files"), ("registry", "Registries"), ("equipment", "Equipment lists"), ("sight", "Sights")):
        found = {k: v for k, v in to_read.items() if k[0] == name}
        lines += ["", f"## {title}: {sum(map(len, found.values()))} rows in {len(found)} lines", ""]
        for (_, group, _), members in sorted(found.items(), key=lambda kv: kv[0][1]):
            rows = [i for i, _ in members]
            who = sorted({weapon_of(lists[name][i - 1][0]) or "shared" for i in rows}) if name == "weapon" else sorted({r for _, r in members})
            label = group[2:] if name != "sight" else members[0][1]
            who = [] if who == [label] else who
            where = (f" [{len(rows)} rows{': ' + some(who) if who else ''}]" if len(members) > 1 or name == "weapon"
                     else f" [{some(who)}]" if name == "equipment" else "")
            fields = sorted({r for _, r in members if r}) if name == "weapon" else []
            where += f" in {some(fields)}" if fields else ""
            lines.append(f"- {label}{where} (row {', '.join(map(str, rows[:3]))}{', ...' if len(rows) > 3 else ''})")
        if name == "weapon" and texts:
            lines += ["", f"### Attachment names in the menu: {len(texts)} lines", ""]
            lines += [f"- {t} [{len(w)}: {some(sorted(w))}]" for t, w in sorted(texts.items())]
    (out / "to-read.md").write_text(module("frosty_names", HERE / "frosty-names.py").annotate("\n".join(lines)) + "\n", encoding="utf-8")
    print(json.dumps({"rows": {n: len(r) for n, r in lists.items()}, "assignments": counts,
                      "newContent": {i: sum(r[0] == i for d in done.values() for r in d) for i in
                                     ["weapon " + w for w in items.weapons] + ["attachment " + s for s in items.attachments]},
                      "gained": sum(map(len, items.gained.values())), "lost": sum(map(len, items.lost.values())),
                      "linesToRead": {**{n: sum(k[0] == n for k in to_read) for n in done}, "menu names": len(texts)}}))


if __name__ == "__main__":
    main()
