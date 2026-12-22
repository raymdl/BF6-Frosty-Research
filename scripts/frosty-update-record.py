#!/usr/bin/env python3
r"""The one record of a game update: docs/updates/<version>.md, its measured parts filled in by this script.

  python scripts/frosty-update-record.py new --build <new> --old-build <old> --check <Stage 1 check folder> --run <run folder>
  python scripts/frosty-update-record.py fill --build <new>     (after each stage; also prints what is still open)
  python scripts/frosty-update-record.py check --build <new>    (the update gate runs it; exits 1 while anything is open)
  python scripts/frosty-update-record.py selftest

`new` writes the page. `fill` rewrites only the blocks between "<!-- filled: ... -->" and "<!-- end -->":
the two builds, the steps with their results and times, the counts of the change lists, scans and game logic, and
the earlier announced changes that this update may hold (reference-data/patch-notes/announced-not-in-files.md), read from the check folder, the run folder and BUILD.json. Everything else on the page is written by
hand, and `fill` never touches it. `check` fails while
  - a hand-written part still says TO DO, or a row of its tables has an empty cell;
  - a numbered line of reference-data/patch-notes/<version>-notes.md stands in no row of the "Patch notes"
    table, or in more than one, or is called "nothing stored" and is not in announced-not-in-files.md;
  - a waiting line of announced-not-in-files.md has a hit in this update and was not looked at;
  - a line of the run folder's to-read.md has no assignment in assign-groups.tsv;
  - a changed file is unclaimed in the run folder's route ledger;
  - a script reported a step as failed, or a filled block is older than the files it is read from.
"""
import argparse
import collections
import json
import re
import sys
import tempfile
from pathlib import Path

RESEARCH = Path(__file__).resolve().parent.parent
DM = r"C:\Users\royal\Documents\BF6 Datamining"
TODO = "TO DO"
BLOCK = re.compile(r"(<!-- filled: (\w+) -->\n)(.*?)(<!-- end -->)", re.S)
FOLDERS = re.compile(r"<!-- folders: (\{.*?\}) -->")
LISTS = (("weapon", "sem-changes.tsv"), ("registry", "registry-diff.tsv"), ("equipment", "equipment-list-diff.tsv"), ("sight", "sight-changes.tsv"))
STAGES = (("check", "stage1", "Stage 1"), ("check", "window", "Stage 2"), ("run", "stage3", "Stage 3"), ("run", "lists", "Stage 7"))
PAGE = f"""# Update {{build}}

<!-- folders: {{folders}} -->

## In plain English

{TODO}: what the update changed for players, what changed on the site, what waits on the operator.

## The builds

<!-- filled: builds -->
<!-- end -->

**Decision:** {TODO}: new build, and why.

## Steps

<!-- filled: steps -->
<!-- end -->

Steps done by hand or by a worker. "Found" is what the step changed or caught; 0 is a result.

| Step | Result | Cost | Found |
|---|---|---|---|
| New scan flags judged (update-scans.md) | {TODO} | {TODO} | {TODO} |
| Changed game logic read (graph-diff.md) | {TODO} | {TODO} | {TODO} |
| to-read.md judged | {TODO} | {TODO} | {TODO} |
| Known-issue lists | {TODO} | {TODO} | {TODO} |
| Site updated | {TODO} | {TODO} | {TODO} |
| Independent review | {TODO} | {TODO} | {TODO} |

## What was measured

<!-- filled: counts -->
<!-- end -->

## Changes

One row per change found in the files, in in-game names. "Result": how it was confirmed, or "one route".
"Site": applied (commit), not applicable, or not applied with the reason.

| Row | Change | File and field | From | To | Weapons reached | Result | Site |
|---|---|---|---|---|---|---|---|
| C1 | {TODO} | {TODO} | {TODO} | {TODO} | {TODO} | {TODO} | {TODO} |

## Patch notes

Changes announced before this update, waiting in announced-not-in-files.md, that may have arrived in it:

<!-- filled: waiting -->
<!-- end -->

This update's notes, read once, after the change rows. Every numbered line stands in one row; lines about something the site does
not cover share one row per subject.

| Lines | Subject | Outcome |
|---|---|---|
| {TODO} | {TODO} | {TODO}: the change row, "nothing stored" with the second method that confirmed it, "early" with the earlier update and row, or "out of scope" |

## Decisions made during the run

{TODO}

## Held for the operator

{TODO}

## Tests and site commits

{TODO}: every test removed, updated or skipped; the commits ready to push; the cache file that can be deleted.

## After the run

Follow-up findings, corrections and lessons, added by the session that does the work.
"""


def cells_of(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


class Record:
    def __init__(self, build, datamining, page=None, notes=None, announced=None):
        self.build, self.datamining = build, Path(datamining)
        self.page = Path(page) if page else RESEARCH / "docs" / "updates" / f"{build}.md"
        self.notes = Path(notes) if notes else RESEARCH / "reference-data" / "patch-notes" / f"{build}-notes.md"
        self.announced = Path(announced) if announced else RESEARCH / "reference-data" / "patch-notes" / "announced-not-in-files.md"
        if self.page.is_file():
            self.text = self.page.read_text(encoding="utf-8")
            named = FOLDERS.search(self.text)
            if not named:
                sys.exit(f"{self.page} has no folders line; it was not written by `new`.")
            self.folders = json.loads(named[1])

    def folder(self, which):
        return self.datamining / self.folders[which]

    def steps(self):
        """[(stage, step, exit code, seconds, note)] of every command run so far."""
        found = []
        for where, name, stage in STAGES:
            path = self.folder(where) / f"{name}-steps.json"
            found += [(stage, s["step"], s["exit"], s["seconds"], s["note"]) for s in load(path)] if path.is_file() else []
        return found

    # ---------------------------------------------------------------- the filled blocks
    def builds(self):
        lines = ["| | Build | Client | `bf6.exe` SHA-256 | Archive Head | SDK |", "|---|---|---|---|---|---|"]
        for which, build in (("Old", self.folders["old"]), ("New", self.build)):
            path = self.datamining / "builds" / build / "BUILD.json"
            if not path.is_file():
                lines.append(f"| {which} | {build} | not created yet | - | - | - |")
                continue
            clients = load(path)["clients"]
            c = clients[-1] if which == "Old" else clients[0]
            lines.append(f"| {which} | {build} | {c['label']} | `{c['exeSha256']}` | {c.get('frostyArchiveHead', '-')} | {c.get('sdkVersion', '-')} |")
        path = self.folder("check") / "comparison.json"
        if path.is_file():
            data = load(path)
            cat, raw = data["catalog"], data["raw"]
            lines += ["", f"Catalog: {data['baseline']['assets']} to {data['new']['assets']} assets, {len(cat['added'])} added, {len(cat['removed'])} removed. "
                      f"Watched files: {raw['comparedRoutes']} compared, {len(raw['sha256Changed'])} changed. "
                      f"Capture failures: {len(raw['newFailures'])} new, {len(raw['failuresInBoth'])} in both builds."]
        return lines + ["", f"Stage 1 check: `{self.folders['check']}`. Run folder: `{self.folders['run']}`."]

    def step_rows(self):
        lines = ["| Stage | Step | Result | Time |", "|---|---|---|---|"]
        for stage, step, code, seconds, note in self.steps():
            result = note or ("done" if not code else f"exit {code}, a result to read")
            lines.append(f"| {stage} | {step} | {result} | {'-' if seconds is None else f'{seconds} s' if seconds < 90 else f'{seconds / 60:.0f} min'} |")
        return lines if len(lines) > 2 else ["No step has run yet."]

    def assignments(self):
        """({(list, group) left to judge}, {(list, group): assignment} of the judged ones), or None before `lists`."""
        start, judged = self.folder("run") / "assign-start.tsv", self.folder("run") / "assign-groups.tsv"
        if not start.is_file():
            return None
        rows = lambda p: [l.rstrip("\n").split("\t") for l in open(p, encoding="utf-8")][1:]
        return ({(r[0], r[2]) for r in rows(start) if r[3] == "read" or r[3].startswith("new content")},
                {(r[0], r[1]): r[2] for r in rows(judged) if len(r) > 2 and r[2]} if judged.is_file() else {})

    def counts(self):
        run, lines = self.folder("run"), []
        if (run / "lists-counts.json").is_file():
            c = load(run / "lists-counts.json")
            s = c["changeListsSorted"]
            lines += ["| Change list | Rows | New content | Noise a rule explains | Out of scope or repeated | Left to judge |", "|---|---|---|---|---|---|"]
            for name, total in s["rows"].items():
                a = s["assignments"][name]
                known = [a.get(k, 0) for k in ("new content", "noise", "read")]
                lines.append(f"| {name} | {total} | {known[0]} | {known[1]} | {total - sum(known)} | {known[2]} rows in {s['linesToRead'][name]} lines |")
            left, judged = self.assignments()
            kinds = collections.Counter(re.split(r"[:;,(]", judged[k])[0].strip() for k in left if k in judged)
            lines += ["", f"Judged: {sum(kinds.values())} of {len(left)} groups" + (" (" + ", ".join(f"{k} {v}" for k, v in kinds.most_common()) + ")" if kinds else "")
                      + f". Attachments gained {s['gained']}, lost {s['lost']} on weapons already out."]
            if "routeLedger" in c:
                lines += ["", "Changed, added and removed files: " + ", ".join(f"{k} {sum(v.values())}" for k, v in c["routeLedger"].items()) + "."]
        if (run / "update-scans.json").is_file():
            scans = load(run / "update-scans.json")["counts"]
            lines += ["", "| Scan | Flagged | New | Gone |", "|---|---|---|---|"]
            lines += [f"| {k} | {v['flagged']} | {v['new']} | {v['gone']} |" for k, v in scans.items() if isinstance(v, dict) and "flagged" in v]
        if (run / "graph-diff.json").is_file():
            lines += ["", "Game logic: " + ", ".join(f"{k} {v}" for k, v in sorted(load(run / "graph-diff.json")["counts"].items())) + "."]
        return lines or ["Nothing measured yet."]

    def announced_rows(self):
        """[{announced, EA said, stored now, watch, checked, status}] of the changes announced without a match in the files."""
        rows = [cells_of(l) for l in self.announced.read_text(encoding="utf-8").splitlines() if l.startswith("| ")]
        return [dict(zip(("announced", "said", "stored", "watch", "checked", "status"), c)) for c in rows[1:]]

    def hits(self):
        """[(earlier announced change, {where in this update: number of rows})] of those waiting, or None before `lists`.

        A line this update settled (its status names the update) stays in the list, so the page keeps showing it."""
        run, found = self.folder("run"), []
        if not (run / "assign-start.tsv").is_file():
            return None
        lists = {name: (run / file).read_text(encoding="utf-8").split("\n") for name, file in LISTS if (run / file).is_file()}
        left = [l.split("\t") for l in (run / "assign-start.tsv").read_text(encoding="utf-8").splitlines()[1:]]
        left = [(c[0], c[2], lists[c[0]][int(c[1])]) for c in left if c[3] == "read" and c[0] in lists]
        logic = load(run / "graph-diff.json")["classes"] if (run / "graph-diff.json").is_file() else {}
        others = self.other_files()
        for row in self.announced_rows():
            if row["announced"].split()[0] == self.build or not (row["status"] == "waiting" or f" {self.build} " in row["status"] + " "):
                continue
            watch = re.compile(row["watch"].strip("`").replace("\\|", "|"))
            where = collections.Counter(f"{name}: {group}" for name, group, line in left if watch.search(line))
            where.update(f"game logic: {name}" for name, status in logic.items() if status == "CHANGED" and watch.search(name))
            where.update({f"{how}: {route.rsplit('/', 1)[-1]}": n for (how, route), n in others.items() if watch.search(route)})
            found.append((row, where))
        return found

    def other_files(self):
        """{(how it was read, changed file): rows} outside the four lists: what the site does not use can hold the change.

        Rows that every new build brings are left out: index shifts of a re-baked expression, offsets, new fields."""
        run, files = self.folder("run"), collections.Counter()
        weapon = {l.split("\t", 1)[0] for l in (run / "sem-changes.tsv").read_text(encoding="utf-8").split("\n")} if (run / "sem-changes.tsv").is_file() else set()
        if (run / "sem-changes-other.tsv").is_file():
            for line in (run / "sem-changes-other.tsv").read_text(encoding="utf-8").split("\n")[1:]:
                c = line.split("\t")
                if len(c) > 6 and c[0] not in weapon and c[5] != "<absent>" and not re.search(r"Field_(211b6bfa|494cfc58)|[oO]ffset", c[3]):
                    files["other file", c[0]] += 1
        if (run / "route-ledger.tsv").is_file():
            for line in (run / "route-ledger.tsv").read_text(encoding="utf-8").splitlines()[1:]:
                route, change, state, by = line.split("\t")[:4]
                if change.startswith("changed") and state != "decoded" and by not in ("cosmetic", "art asset"):
                    files["changed, values not compared", route] += 1
        return files

    def waiting(self):
        found = self.hits()
        if found is None:
            return ["`lists` has not run yet."]
        lines = ["| Announced | EA said | Rows in this update | Status |", "|---|---|---|---|"]
        for row, where in found:
            if where:
                lines.append(f"| {row['announced']} | {row['said']} | " + "; ".join(f"{k} ({v})" for k, v in where.most_common(6)).replace("|", "\\|")
                             + (f"; {len(where) - 6} more groups" if len(where) > 6 else "") + f" | {row['status']} |")
        without = [row["announced"] for row, where in found if not where]
        return (lines if len(lines) > 2 else ["No hit."]) + (["", "Still waiting, no hit: " + ", ".join(without) + "."] if without else [])

    def filled(self):
        blocks = {"builds": self.builds, "steps": self.step_rows, "counts": self.counts, "waiting": self.waiting}
        return BLOCK.sub(lambda m: m[1] + "\n".join(blocks[m[2]]() + [""]) + m[4], self.text)

    # ---------------------------------------------------------------- what is still open
    def tables(self):
        """[(section, header, cells, line number)] of every hand-written table row."""
        found, section, header, inside = [], "", None, False
        for n, line in enumerate(self.text.splitlines(), 1):
            inside = line.startswith("<!-- filled:") or (inside and line != "<!-- end -->")
            if line.startswith("## "):
                section = line[3:]
            if inside or not line.startswith("|"):
                header = None
                continue
            cells = cells_of(line)
            if header is None:
                header = cells
            elif set("".join(cells)) - set("-: "):
                found.append((section, header, cells, n))
        return found

    def open_items(self):
        bad = []
        section = ""
        for n, line in enumerate(self.text.splitlines(), 1):
            section = line[3:] if line.startswith("## ") else section
            if TODO in line:
                bad.append(f"{section}: line {n} is still {TODO}")
        rows = self.tables()
        for section, header, cells, n in rows:
            empty = [h for h, c in zip(header, cells + [""] * len(header)) if not c]
            if empty:
                bad.append(f"{section}: line {n} has no {', '.join(empty)}")
        if not self.notes.is_file():
            bad.append(f"Patch notes: {self.notes} does not exist")
        else:
            numbered = {int(m) for m in re.findall(r"^(\d+)\. ", self.notes.read_text(encoding="utf-8"), re.M)}
            placed, listed = collections.Counter(), {row["announced"] for row in self.announced_rows()}
            for section, header, cells, n in rows:
                if section == "Patch notes" and header[0] == "Lines" and TODO not in cells[0]:
                    for first, last in re.findall(r"(\d+)(?:\s*[-\u2013]\s*L?(\d+))?", cells[0]):
                        placed.update(range(int(first), int(last or first) + 1))
                        if cells[-1].lower().startswith("nothing stored"):
                            bad += [f"Patch notes: line {i} is \"nothing stored\" and not in {self.announced.name}"
                                    for i in range(int(first), int(last or first) + 1) if f"{self.build} L{i}" not in listed]
            for what, lines in (("in no row", numbered - placed.keys()), ("in more than one row", {k for k, v in placed.items() if v > 1}),
                                ("not a line of the notes", placed.keys() - numbered)):
                if lines:
                    bad.append(f"Patch notes: {len(lines)} lines {what}: {', '.join(map(str, sorted(lines)[:12]))}")
            if not numbered:
                bad.append(f"Patch notes: {self.notes.name} has no numbered line")
        bad += [f"Patch notes: {row['announced']} ({row['said']}) may have arrived: look at its rows, then set Checked or Status in {self.announced.name}"
                for row, where in self.hits() or [] if where and row["status"] == "waiting" and row["checked"] != self.build]
        found = self.assignments()
        if found is None:
            bad.append("Change lists: `lists` has not run")
        else:
            open_groups = sorted(found[0] - found[1].keys())
            if open_groups:
                bad.append(f"Change lists: {len(open_groups)} of {len(found[0])} groups not judged, first {' '.join(open_groups[0])}")
        ledger = self.folder("run") / "route-ledger.tsv"
        unclaimed = [l for l in ledger.read_text(encoding="utf-8").splitlines()[1:] if l.split("\t")[2] == "unclaimed"] if ledger.is_file() else []
        if unclaimed:
            bad.append(f"Change lists: {len(unclaimed)} changed files unclaimed (route-ledger-summary.md): read them, or acknowledge them in docs/updates/{self.build}-route-acks.json and run `lists` again")
        steps = self.steps()
        bad += [f"{stage}: {step}: {note}" for stage, step, _, _, note in steps if note.startswith("UNEXPECTED")]
        bad += [f"{stage}: no steps recorded" for _, _, stage in STAGES if stage not in {s[0] for s in steps}]
        if self.filled() != self.text:
            bad.append("The filled blocks are out of date: run fill")
        return bad


def new(a):
    record = Record(a.build, a.datamining)
    if record.page.exists():
        sys.exit(f"{record.page} exists already; use fill.")
    root = Path(a.datamining).resolve()
    for p in (a.check, a.run):
        if root not in Path(p).resolve().parents:
            sys.exit(f"STOP: {p} is not in {root}.")
    inside = lambda p: Path(p).resolve().relative_to(root).as_posix()
    folders = {"old": a.old_build, "check": inside(a.check), "run": inside(a.run)}
    record.page.write_text(PAGE.format(build=a.build, folders=json.dumps(folders)), encoding="utf-8", newline="\n")
    print("WRITTEN:", record.page)
    print("Add its row to docs/updates/README.md.")
    return fill(a)


def fill(a):
    record = Record(a.build, a.datamining)
    if not record.page.is_file():
        sys.exit(f"{record.page} does not exist; run `new` first.")
    text = record.filled()
    record.page.write_text(text, encoding="utf-8", newline="\n")
    record.text = text
    items = record.open_items()
    print(f"FILLED: {record.page}\nStill open: {len(items)}")
    for item in items:
        print("  " + item)
    return 0


def check(a):
    record = Record(a.build, a.datamining)
    if not record.page.is_file():
        print(f"no record at {record.page}")
        return 1
    items = record.open_items()
    print("\n".join(items) if items else "the record is complete")
    return 1 if items else 0


def selftest(a=None):
    """A finished record of an invented update passes; each kind of gap in it is caught."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for folder in ("check", "run"):
            (root / folder).mkdir()
        for where, name, _ in STAGES:
            (root / where / f"{name}-steps.json").write_text(json.dumps([{"step": name, "exit": 0, "seconds": 5, "note": ""}]), encoding="utf-8")
        (root / "run/assign-start.tsv").write_text("list\trow\tgroup\tassignment\treason\nweapon\t1\tW|a\tread\t\nweapon\t2\tN-INDEX\tnoise: index\t\n", encoding="utf-8")
        (root / "run/assign-groups.tsv").write_text("list\tgroup\tassignment\treason\nweapon\tW|a\tchange C1\t\n", encoding="utf-8")
        (root / "run/sem-changes.tsv").write_text("route\tclass\nWeapons/GS_ONE\t1\nWeapons/GS_TWO\t2\n", encoding="utf-8")
        waiting = ("| Announced | EA said | Stored now | Watch | Checked | Status |\n|---|---|---|---|---|---|\n"
                   "| 0.0.0.0 L3 | three | - | `WB_THREE` | 0.0.0.1 | waiting |\n"
                   "| 0.0.0.0 L1 | one | - | `GS_ONE\\|GS_X` | 0.0.0.1 | waiting |\n| 0.0.0.0 L2 | two | - | `GS_TWO` | - | waiting |\n")
        (root / "run/sem-changes-other.tsv").write_text("route\tclass\tmatch\tkeypath\tkind\told\tnew\nGadgets/WB_THREE\tc\tguid\tk\tscalar\t1\t2\n"
                                                        "Gadgets/GS_TWO\tc\tguid\tk\tscalar\t<absent>\t2\n", encoding="utf-8")
        (root / "announced.md").write_text(waiting, encoding="utf-8")
        (root / "notes.md").write_text("# Notes\n\n1. One.\n2. Two.\n3. Three.\n", encoding="utf-8")
        page = PAGE.format(build="0.0.0.1", folders=json.dumps({"old": "0.0.0.0", "check": "check", "run": "run"}))
        page = page.replace(f"| {TODO} | {TODO} | {TODO}: the change row", "| 1, 2-3 | all | the change row").replace(TODO, "done")
        (root / "page.md").write_text(page, encoding="utf-8", newline="\n")
        record = Record("0.0.0.1", root, root / "page.md", root / "notes.md", root / "announced.md")
        whole = record.text = record.filled()
        results = [("a finished record passes", not record.open_items())]
        for what, broken, expect in (("an empty cell", whole.replace("| Site updated | done |", "| Site updated |  |"), "has no Result"),
                                     ("a part not written", whole.replace("## Held for the operator\n\ndone", f"## Held for the operator\n\n{TODO}"), "is still"),
                                     ("a note line left out", whole.replace("| 1, 2-3 |", "| 1, 3 |"), "in no row: 2"),
                                     ("a note line placed twice", whole.replace("| 1, 2-3 |", "| 1-2, 2-3 |"), "in more than one row: 2"),
                                     ("a line not stored and not kept", whole.replace("| all | the change row", "| all | Nothing stored: the change row"), "not in announced"),
                                     ("an old filled block", whole.replace("| Stage 3 | stage3 | done | 5 s |", ""), "out of date")):
            record.text = broken
            results.append((what, broken != whole and any(expect in i for i in record.open_items())))
        record.text = whole
        (root / "announced.md").write_text(waiting.replace("| 0.0.0.1 | waiting", "| 0.0.0.0 | waiting"), encoding="utf-8")
        results.append(("one that arrived in a file the site does not use", any("may have arrived" in i and "(three)" in i for i in record.open_items())))
        results.append(("an earlier announced change that arrived", [i for i in record.open_items() if "may have arrived" in i and "(one)" in i] != []
                        and not any("(two)" in i for i in record.open_items())))
        (root / "announced.md").write_text(waiting, encoding="utf-8")
        (root / "run/assign-groups.tsv").write_text("list\tgroup\tassignment\treason\n", encoding="utf-8")
        results.append(("a group not judged", any("groups not judged" in i for i in record.open_items())))
        (root / "run/route-ledger.tsv").write_text("route\tchange\tstate\tby\tnote\nA/B\tchanged\tunclaimed\t\t\n", encoding="utf-8")
        results.append(("a changed file nobody read", any("1 changed files unclaimed" in i for i in record.open_items())))
        (root / "run/stage3-steps.json").write_text(json.dumps([{"step": "x", "exit": 1, "seconds": 5, "note": "UNEXPECTED"}]), encoding="utf-8")
        results.append(("a failed step", any("Stage 3: x" in i for i in record.open_items())))
    for what, ok in results:
        print("ok    " if ok else "MISSED", what)
    print("SELF-TEST", "PASSED" if all(ok for _, ok in results) else "FAILED")
    return 0 if all(ok for _, ok in results) else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    for name, fn in (("new", new), ("fill", fill), ("check", check), ("selftest", selftest)):
        p = sub.add_parser(name)
        p.set_defaults(fn=fn)
        if name != "selftest":
            p.add_argument("--build", required=True, help="the new build, for example 2.1.4.0")
            p.add_argument("--datamining", default=DM)
        if name == "new":
            p.add_argument("--old-build", required=True)
            p.add_argument("--check", required=True, help="the Stage 1 check folder")
            p.add_argument("--run", required=True, help="the update's run folder")
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
