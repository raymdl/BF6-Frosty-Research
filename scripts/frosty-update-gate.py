"""The update gate: every final check of a game update in one command (update process plan, step 2).

Run it before the independent review (Stage 10) and again before the final report. It exits 0
only when every check passes, and prints one line per check.

  python scripts/frosty-update-gate.py --build "<datamining>/builds/<build>" --site "<Analyzer repo>"
      [--checklist docs/updates/<build>-checklist.md] [--skip site-checks]

Checks, in order:
  site-data      node scripts/validate-data.mjs in the site repo (the push and CI check)
  site-checks    the checks of scripts/frosty-check-all.py against the committed site data
  checklist      scripts/checklist-site-check.py: every applied checklist row holds on the site
  records        scripts/frosty-records.py check: 0 errors in receipts, records and generated files
  cells          no empty result, cost, found or site cell in a ticked checklist row, or in any row of a
                 table with no Done column. An unticked row is not checked: a step not run yet
  mapping        the newest site-to-game mapping file holds what the generator writes now from the site
                 data now. When its recorded hashes are current that is settled; when they are not, the
                 mapping is generated again into a temporary folder and compared choice by choice
  grids          the material grids behind the hit zones and collateral values are the ones last read
                 (reference-data/frosty/material-grid-reads.json). Grids are left out of every route
                 list, so the raw comparison never shows that one changed; this compares the catalogs

  --self-test runs a control for each check that has a cheap one: a broken copy that the check
  must fail. A control that passes is itself a failure.

A new lesson that can be checked by a script goes here, as one more check with a control, before
it goes anywhere as prose (Analyzer docs/working/UPDATE_PROCESS_PLAN_2026-12-08.md).
"""
import argparse, hashlib, json, re, subprocess, sys, tempfile
from pathlib import Path

RES = Path(__file__).resolve().parent.parent
MAPPING_GLOB = "frosty-site-attachment-mapping-*.json"
GENERATOR = "scripts/frosty-attachment-tooltips.py"
GRID_READS = RES / "reference-data/frosty/material-grid-reads.json"
SITE_FILES = ("data/weapons.json", "data/attachments.json", "data/ammo.json")
CELL_COLUMNS = ("Result", "Cost", "Found", "Site")


def canon_sha(path):
    return hashlib.sha256(Path(path).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def run(cmd, cwd):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = [l for l in (p.stdout + p.stderr).strip().splitlines() if l.strip()][-3:]
    return p.returncode, " | ".join(t.strip()[:160] for t in tail)


def check_site_data(a):
    code, tail = run(["node", "scripts/validate-data.mjs"], a.site)
    return code == 0, tail


def check_site_checks(a):
    code, tail = run([sys.executable, "scripts/frosty-check-all.py", "--build", str(a.build), "--research", str(RES)], a.site)
    return code == 0, tail


def check_checklist(a, checks=None):
    cmd = [sys.executable, "-I", "scripts/checklist-site-check.py", str(a.checklist), "--site", str(a.site)]
    code, tail = run(cmd + (["--checks", str(checks)] if checks else []), RES)
    return code == 0, tail


def check_records(a):
    code, tail = run([sys.executable, "scripts/frosty-records.py", "check"], RES)
    return code == 0, tail


def empty_cells(md):
    """[(line number, column)] for empty Result / Cost / Found / Site cells. A row counts when its table
    has no Done column, or its Done cell is ticked; an unticked row may be empty (a step not run yet)."""
    bad, header = [], None
    for n, line in enumerate(md.splitlines(), 1):
        if not line.startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if set("".join(cells)) <= set("-: "):
            continue
        if header is None:
            header = cells
            continue
        if "Done" in header and not cells[header.index("Done")]:
            continue
        for col in CELL_COLUMNS:
            if col in header and header.index(col) < len(cells) and not cells[header.index(col)]:
                bad.append((n, col))
    return bad


def check_cells(a, text=None):
    bad = empty_cells(text if text is not None else a.checklist.read_text(encoding="utf-8"))
    return not bad, (f"{len(bad)} empty cells: " + ", ".join(f"line {n} {c}" for n, c in bad[:8])) if bad else "no empty cells"


def regenerate_mapping(a):
    """The mapping the site's generator writes now, from the build and the committed site data."""
    import buildpaths
    raw = [x for f in buildpaths.raw_roots(a.build) for x in ("--raw", str(f))]
    raw += ["--descriptors", str(buildpaths.descriptors(a.build)), "--strings", str(buildpaths.strings(a.build))]
    raw += [x for f in buildpaths.catalogs(a.build) for x in ("--catalog", str(f))]
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "mapping.json"
        code, tail = run([sys.executable, "-B", GENERATOR, "Common/Hardware/Weapons", str(Path(tmp) / "tooltips.json"),
                          *raw, "--mapping-json", str(out)], a.site)
        if code or not out.exists():
            raise RuntimeError(f"the mapping generator failed: {tail}")
        return json.loads(out.read_text(encoding="utf-8"))


def mapping_choices(doc):
    return {(c["weapon"], c["slot"], str(c["mount"]), c["attachment"]): c for c in doc["choices"]}


def check_mapping(a, mapping=None, fresh=None):
    files = sorted((RES / "reference-data/provenance").glob(MAPPING_GLOB))
    if not files and mapping is None:
        return False, "no mapping file found"
    path = Path(mapping) if mapping else files[-1]
    doc = json.loads(path.read_text(encoding="utf-8"))
    current = {canon_sha(root / GENERATOR) for root in (RES, a.site) if (root / GENERATOR).exists()}
    hashes = doc.get("siteHashes") or {}
    if doc.get("generatorSha256") in current and all(
            (a.site / rel).exists() and hashlib.sha256((a.site / rel).read_bytes()).hexdigest() == hashes.get(rel)
            for rel in {*SITE_FILES, *hashes}):
        return True, f"{path.name}: current"
    try:
        old, new = mapping_choices(doc), mapping_choices(fresh or regenerate_mapping(a))
    except RuntimeError as error:
        return False, str(error)
    changed = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
    if changed:
        return False, (f"{path.name}: {len(changed)} choices differ from what the generator writes now, first "
                       f"{'/'.join(changed[0])}: write a new dated mapping")
    return True, f"{path.name}: older than the generator or site data, but all {len(new)} choices are the same"


def grid_hashes(build):
    """{path: catalog SHA-1} of every level material grid in the build's main capture."""
    doc = json.loads((build / "capture/collection/asset-catalog.json").read_text(encoding="utf-8"))
    return {x["path"].lower(): x["sha1"] for x in doc["assets"] if x["path"].lower().endswith("/materialgrid_win32")}


def check_grids(a, reads=None, current=None):
    reads = reads or json.loads(GRID_READS.read_text(encoding="utf-8"))
    current = current or grid_hashes(a.build)
    if not reads["grids"]:
        return False, f"{GRID_READS.name} lists no grid"
    changed = [p.split("/")[-2] for p, sha in reads["grids"].items() if current.get(p) != sha]
    if changed:
        return False, (f"{', '.join(changed)} changed since the read on {reads['build']}: run "
                       "scripts/frosty-material-grid-read.py --write (it says what to capture)")
    return True, f"{len(reads['grids'])} grids as read on {reads['build']}"


CHECKS = [("site-data", check_site_data), ("site-checks", check_site_checks), ("checklist", check_checklist),
          ("records", check_records), ("cells", check_cells), ("mapping", check_mapping),
          ("grids", check_grids)]


def self_test(a):
    """One control per check: a deliberately broken input that the check must fail."""
    results = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        # cells: empty the first filled Result cell of a ticked row
        md = a.checklist.read_text(encoding="utf-8")
        lines, done = md.splitlines(), False
        for i, line in enumerate(lines):
            if line.startswith("| x |") and not done:
                cells = line.strip().strip("|").split("|")
                if len(cells) > 3 and cells[3].strip():
                    cells[3] = " "
                    lines[i], done = "|" + "|".join(cells) + "|", True
        ok, _ = check_cells(a, "\n".join(lines))
        results.append(("cells", done and not ok, "emptied one Result cell"))
        # mapping: with stale hashes, a regenerated mapping that is the same must pass and one that differs must fail
        files = sorted((RES / "reference-data/provenance").glob(MAPPING_GLOB))
        if files:
            doc = json.loads(files[-1].read_text(encoding="utf-8"))
            stale = {**doc, "generatorSha256": "0" * 64}
            (tmp / "mapping.json").write_text(json.dumps(stale), encoding="utf-8")
            same, _ = check_mapping(a, tmp / "mapping.json", doc)
            other = json.loads(json.dumps(doc))
            other["choices"][0]["descriptionIds"] = ["gate-control-value"]
            differs, _ = check_mapping(a, tmp / "mapping.json", other)
            results.append(("mapping", same and not differs, "one regenerated choice changed"))
        else:
            results.append(("mapping", False, "no mapping file to build the control from"))
        # checklist: a checks file whose first check expects a value that is not there
        checks_path = Path(str(a.checklist).replace("-checklist.md", "-site-checks.json"))
        if checks_path.exists():
            checks = json.loads(checks_path.read_text(encoding="utf-8"))
            row = next((k for k, v in checks.items() if any("eq" in c for c in v)), None)
            if row:
                next(c for c in checks[row] if "eq" in c)["eq"] = "gate-control-value"
                (tmp / "checks.json").write_text(json.dumps(checks), encoding="utf-8")
                ok, _ = check_checklist(a, tmp / "checks.json")
                results.append(("checklist", not ok, f"row {row} given a wrong expected value"))
            else:
                results.append(("checklist", False, "no check with an expected value to build the control from"))
        else:
            results.append(("checklist", False, f"{checks_path.name} is missing, so there is no control"))
        # records: a receipt with a record that names no build
        (tmp / "frosty-2000-01-01-gate-control.json").write_text(json.dumps({"record": {"v": 1, "kind": "lead"}}), encoding="utf-8")
        code, _ = run([sys.executable, "scripts/frosty-records.py", "check-receipt", str(tmp / "frosty-2000-01-01-gate-control.json")], RES)
        results.append(("records", code != 0, "a receipt with an incomplete record"))
        # grids: the build's own hashes must pass, and one altered hash must fail
        current = grid_hashes(a.build)
        path = next(iter(json.loads(GRID_READS.read_text(encoding="utf-8"))["grids"]))
        same, _ = check_grids(a, {"build": a.build.name, "grids": {path: current.get(path)}}, current)
        altered, _ = check_grids(a, {"build": a.build.name, "grids": {path: "0" * 40}}, current)
        results.append(("grids", path in current and same and not altered, "one grid hash altered"))
    for name, caught, what in results:
        print(f"{'caught ' if caught else 'MISSED '} {name:<10} control: {what}")
    print("not controlled here: site-data and site-checks (their failing cases are the update's own work list; "
          "a control would need a second copy of the site data)")
    return all(caught for _, caught, _ in results)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--build", type=Path, required=True, help="<datamining>/builds/<build>")
    ap.add_argument("--site", type=Path, required=True, help="Analyzer repository root")
    ap.add_argument("--checklist", type=Path, help="default: docs/updates/<build>-checklist.md in this repo")
    ap.add_argument("--skip", action="append", default=[], choices=[n for n, _ in CHECKS], help="leave a check out (say why in the checklist)")
    ap.add_argument("--self-test", action="store_true", help="run the controls instead of the checks")
    a = ap.parse_args()
    a.checklist = a.checklist or RES / "docs/updates" / f"{a.build.name}-checklist.md"
    if not a.checklist.exists():
        sys.exit(f"no checklist at {a.checklist}")
    if a.self_test:
        sys.exit(0 if self_test(a) else 1)
    failed = []
    for name, fn in CHECKS:
        if name in a.skip:
            print(f"skipped {name}")
            continue
        ok, detail = fn(a)
        if ok:   # a passing check needs its last line only; a failing one keeps the tail of its output
            detail = detail.split(" | ")[-1]
        print(f"{'pass   ' if ok else 'FAIL   '} {name:<12} {detail}")
        if not ok:
            failed.append(name)
    verdict = "FAIL (" + ", ".join(failed) + ")" if failed else "INCOMPLETE" if a.skip else "PASS"
    print(f"gate: {verdict}" + (f"; skipped {', '.join(a.skip)}" if a.skip else ""))
    if a.skip and not failed:
        sys.exit(2)   # a gate with a check left out has not passed
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
