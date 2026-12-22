r"""Route ledger of an update: every changed, added and removed file ends in one counted state.

  python scripts/frosty-update-ledger.py --run <run folder> [--acks <json>] [--scope <json>]

Reads the run folder's changed-routes.tsv, new-assets.tsv and removed-assets.txt (written by
frosty-update-run.py stage3 or lists) and every routes-read-<reader>.tsv the readers wrote, and
gives each route the first state that applies:

  decoded         a reader compared its old and new content ("decoded: ..." in a routes-read file);
  opened only     a reader opened an added file or listed a removed one, and nothing judged it;
  out of scope    its path matches a class in scripts/update-scope-rules.json (art, sound, levels...);
  hash-listed     a group in the acknowledgements file claims it, with a written reason: the file is
                  known to have changed and nobody decoded it;
  unclaimed       none of the above, or a reader failed to decode it (no rule can claim that).

A changed file the old build's capture did not hold (changed-not-held.tsv) cannot be diffed: it is
"changed, old copy not captured" and needs a scope class or an acknowledgement.

Writes route-ledger.tsv (route, change, state, by, note), route-ledger-counts.json and
route-ledger-summary.md (counts, and the unclaimed routes grouped by folder). Exits 1 if any route
is unclaimed: read it, give it a reader, or acknowledge its group with a reason.

Acknowledgements that hold on every update are in scripts/update-standing-acks.json. The build's own
(docs/updates/<build>-route-acks.json) come first; both have the same shape: a list of
{"pattern": <regular expression, case ignored, searched in the route>, "reason": <text>}, with an
optional "change" naming the one kind of change the group covers; the first matching group wins. The
scope file has the same shape with a "class" name. A pattern that matches nothing is reported.
"""
import argparse, collections, json, re, sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def rules(path, label):
    if not path:
        return []
    out = []
    for row in json.loads(Path(path).read_text(encoding="utf-8")):
        out.append((re.compile(row["pattern"], re.I), row.get("class") or label, row["reason"],
                    row["pattern"] + (" [" + row["change"] + "]" if row.get("change") else ""), row.get("change")))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", required=True, type=Path)
    ap.add_argument("--acks", help="per-build acknowledgements file")
    ap.add_argument("--scope", default=str(SCRIPTS / "update-scope-rules.json"))
    a = ap.parse_args()

    universe = {}   # lower-case route -> (route, change)
    for line in list(open(a.run / "changed-routes.tsv", encoding="utf-8"))[1:]:
        route = line.split("\t")[0]
        universe[route.lower()] = (route, "changed")
    for line in list(open(a.run / "new-assets.tsv", encoding="utf-8"))[1:]:
        route, where = line.rstrip("\n").split("\t")
        universe[route.lower()] = (route, "added" if where != "not captured" else "added, not captured")
    for line in open(a.run / "removed-assets.txt", encoding="utf-8"):
        if line.strip():
            universe[line.strip().lower()] = (line.strip(), "removed")

    not_held = a.run / "changed-not-held.tsv"
    if not_held.is_file():
        for line in list(open(not_held, encoding="utf-8"))[1:]:
            route = line.rstrip("\n").split("\t")[0]
            universe[route.lower()] = (route, "changed, old copy not captured")

    decoded, opened, failed, other = {}, {}, {}, {}
    for path in sorted(a.run.glob("routes-read-*.tsv")):
        reader = path.stem[len("routes-read-"):]
        for line in list(open(path, encoding="utf-8"))[1:]:
            route, verdict = line.rstrip("\n").split("\t")
            table = (opened if verdict.startswith(("decoded: added file", "decoded: removed file")) else
                     decoded if verdict.startswith("decoded") else failed if verdict.startswith("decode failed") else other)
            table.setdefault(route.lower(), (reader, verdict))

    scope, acks = rules(a.scope, "out of scope"), rules(a.acks, "acknowledged") + rules(SCRIPTS / "update-standing-acks.json", "acknowledged on every update")
    used = collections.Counter()
    rows = []
    for key in sorted(universe):
        route, change = universe[key]
        if key in decoded and change != "changed, old copy not captured":
            rows.append((route, change, "decoded", *decoded[key]))
            continue
        if key in failed and key not in decoded:
            rows.append((route, change, "unclaimed", *failed[key]))
            continue
        for state, table in (("out of scope", scope), ("hash-listed", acks)):
            hit = next((r for r in table if r[4] in (None, change) and r[0].search(route)), None)
            if hit:
                used[hit[3]] += 1
                rows.append((route, change, state, hit[1], hit[2]))
                break
        else:
            if key in opened:
                rows.append((route, change, "opened only", *opened[key]))
            else:
                rows.append((route, change, "unclaimed", *other.get(key, ("", ""))))

    with open(a.run / "route-ledger.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("route\tchange\tstate\tby\tnote\n")
        for row in rows:
            f.write("\t".join(row) + "\n")
    counts = collections.Counter((r[2], r[1]) for r in rows)
    states = ("decoded", "opened only", "out of scope", "hash-listed", "unclaimed")
    changes = ("changed", "changed, old copy not captured", "added", "added, not captured", "removed")
    summary = {s: {c: counts[(s, c)] for c in changes if counts[(s, c)]} for s in states}
    (a.run / "route-ledger-counts.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")

    lines = ["# Route ledger", "", f"{len(rows)} routes: " + ", ".join(
        f"{sum(summary[s].values())} {s}" for s in states), "",
        "| State | " + " | ".join(changes) + " | Total |", "|---|" + "---|" * (len(changes) + 1)]
    for s in states:
        lines.append(f"| {s} | " + " | ".join(str(summary[s].get(c, 0)) for c in changes) + f" | {sum(summary[s].values())} |")
    for title, state in (("Hash-listed (acknowledged, not decoded)", "hash-listed"), ("Out of scope by path class", "out of scope")):
        groups = collections.Counter((r[3], r[4]) for r in rows if r[2] == state)
        if groups:
            lines += ["", f"## {title}", ""] + [f"- {n} routes: {by}: {note}" for (by, note), n in groups.most_common()]
    unused = [r[3] for r in scope + acks if not used[r[3]]]
    if unused:
        lines += ["", "## Patterns that matched nothing", ""] + [f"- `{p}`" for p in unused]
    unclaimed = [r for r in rows if r[2] == "unclaimed"]
    if unclaimed:
        folders = collections.Counter((r[0].rsplit("/", 1)[0], r[1]) for r in unclaimed)
        lines += ["", "## Unclaimed", "", "Read each group, give it a reader, or acknowledge it with a reason.", ""]
        lines += [f"- {n} {change}: `{folder}/`" for (folder, change), n in folders.most_common(60)]
        if len(folders) > 60:
            lines.append(f"- and {len(folders) - 60} more folders (route-ledger.tsv)")
    (a.run / "route-ledger-summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:12 + len(states)]))
    print(f"Written: {a.run / 'route-ledger-summary.md'}")
    if unclaimed:
        sys.exit(f"UNCLAIMED: {len(unclaimed)} routes in {len(folders)} folders.")


if __name__ == "__main__":
    main()
