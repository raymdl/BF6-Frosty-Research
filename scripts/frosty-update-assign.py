r"""First assignment of the weapon diff rows: the rules that need no decoded file.

  python scripts/frosty-update-assign.py <sem-changes.tsv> --out <assign-start.tsv> [--build-rules <json>]

Every row of frosty-weapon-semdiff.py's list gets a group and an assignment before anyone reads
it. Noise is settled here; every other row lands in a GEN group that holds the same field moving
from the same old value to the same new value on a family of files, so the reader names and
judges groups, not rows. These are the context-free rules the update runs of 2.1.2.0, 2.1.2.5 and
2.1.3.0 each rebuilt by hand (2.1.3.0: J-sem\assign.py, generic()).

  N-LAYOUT-NEW  a field listed in the build rules appears with no old value: new in this
                build's type layout. Noise only while it takes one value across its class in
                the list; with several values the rows are grouped as changes
  N-LAYOUT      a field appears holding a default value (same one-value test) or disappears
                holding one
  N-REBAKE      any row of a compiled graph source (PresEx_, SimEx_): index and hash re-bake.
                A real change in a graph shows in the graph-body diff, not here
  N-OFFSET      a boxed-value byte offset moved
  N-INDEX       an ability branch order index changed (not checked that a branch was removed)
  GEN|...       everything else, grouped

The build rules file (docs/updates/<build>-assign-rules.json) is small and per build:
{"newLayoutFields": ["Field_a.Field_b", ...]}: key paths (list indexes written as []) that are
new in the build's layout. Find them as the paths that appear on every object of a class with one
value. Writes row, group, assignment, reason; prints the counts. Rules that need decoded files
(string-id re-pairing, weapon names, reach) stay with the reader.
"""
import argparse, collections, json, re
from pathlib import Path

DEFAULTS = {"", "[]", "0", "0.0", "False", "None", "null", "True"}


def base(route):
    return route.split("/")[-1]


def norm(keypath):
    return re.sub(r"\[\d+\]", "[]", keypath.split("|", 1)[1]) if "|" in keypath else ""


def appearing_values(rows):
    """(class, key path) -> the set of values a field takes where it appears with no old value."""
    seen = {}
    for route, cls, match, keypath, kind, old, new in rows:
        if old == "<absent>":
            seen.setdefault((cls, norm(keypath)), set()).add(new)
    return seen


def assign(row, new_layout, appearing):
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
        return "N-INDEX", "noise: index shift", f"ability branch order index {old} -> {new} after a branch was removed in the same file"
    if name.startswith("WPM_") and kind in ("list-removed", "list-added", "obj-removed", "obj-added"):
        return (f"GEN|{name}|{path or cls}", "change",
                f"{name} package {kind} {path or cls}: {old[:90]}{new[:90]} (a package losing or gaining an effect "
                "changes the stats of every weapon that lists it)")
    family = re.sub(r"^([A-Za-z]+_).*", r"\1*", name) if not name.endswith(("_WB", "_Ability")) else "*" + name[name.rfind("_"):]
    return (f"GEN|{family}|{cls}|{path}|{old[:60]}|{new[:60]}", "change",
            f"{family} {cls} {path} {old[:60]} -> {new[:60]} (same field, same from and to on every file of the group)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("rows")
    ap.add_argument("--out", required=True)
    ap.add_argument("--build-rules")
    a = ap.parse_args()
    new_layout = set(json.loads(Path(a.build_rules).read_text(encoding="utf-8")).get("newLayoutFields", [])) if a.build_rules else set()
    rows = [l.rstrip("\n").split("\t") for l in open(a.rows, encoding="utf-8")][1:]
    appearing = appearing_values(rows)
    out = [assign(r, new_layout, appearing) for r in rows]
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write("row\troute\tgroup\tassignment\treason\n")
        for i, (r, (group, kind, reason)) in enumerate(zip(rows, out), 1):
            f.write(f"{i}\t{r[0]}\t{group}\t{kind}\t{reason}\n")
    by = collections.Counter(kind for _, kind, _ in out)
    groups = {g for g, kind, _ in out if kind == "change"}
    print(json.dumps({"rows": len(rows), "assignments": dict(sorted(by.items())),
                      "noiseGroups": dict(sorted(collections.Counter(g for g, k, _ in out if k != "change").items())),
                      "changeRows": by["change"], "changeGroups": len(groups)}))


if __name__ == "__main__":
    main()
