#!/usr/bin/env python3
r"""Run Stage 0, Stage 1, the end of a hotfix check, the opening of a new build, or its capture window as one command each.

  python scripts/frosty-update-run.py stage0 [--dry-run] [--force] [--sights] [--client <id>]
  python scripts/frosty-update-run.py stage1 [--dry-run] [--name client-new] [--previous-label <label>]
      [--old-extra <capture folder>]... [--new-extra <capture folder>]...
  python scripts/frosty-update-run.py hotfix --check <Stage 1 check folder> --label <label> --label-source <text>
      --why <text> [--patch-notes <text>] [--dry-run]
  python scripts/frosty-update-run.py newbuild --check <Stage 1 check folder> --label <new build> --label-source <text>
      --why <text> [--patch-notes <text>] [--run <run folder>] [--dry-run]
  python scripts/frosty-update-run.py window --build <new build> --check <Stage 1 check folder> [--dry-run]
  python scripts/frosty-update-run.py stage3 --old-build <old> --new-build <new> --run <run folder>
  python scripts/frosty-update-run.py lists --old-build <old> --new-build <new> --run <run folder> [--expect <json>]
  python scripts/frosty-update-run.py lists --selftest

Common arguments (before or after the subcommand):
  --datamining DIR   default C:\Users\royal\Documents\BF6 Datamining
  --game DIR         default C:\Program Files\EA Games\Battlefield 6
  --runtime DIR      default <datamining>\FrostyToolsuite-battlefield6\FrostyEditor\bin\Release\Final
  --date yyyy-mm-dd  default today
  --build BUILD      default: the build frosty-build.py status reports as open
  --dry-run          print every command, copy, rename and written file in order, with full
                     paths, and change nothing (the read-only checks still run)

The procedure is docs/GAME_UPDATE_GUIDE.md in the Analyzer repo; the steps this script chains are
described under the same stages in docs/GAME_UPDATE_REFERENCE.md ("the reference" below). This script only chains the scripts that guide names.

stage0 (while the old build is still installed; the fallback for a game file change no check has read):
  Need check: guard passes, the baseline exists and no game file (other than EAAntiCheat*,
  preloader* and InstallLog.txt under __Installer) is newer than the baseline's asset-catalog.json -> "Stage 0 not needed", exit 0
  (--force runs it anyway). Guard failing -> stop: Stage 1 applies.
  Otherwise, in order: baseline capture (frosty-capture.py --catalog, newest route list);
  graph bodies; sight files (only when the build has no sight-files folder or a client was added
  since the newest one; --sights forces it); toolchain copies and the strings export; multiplayer
  copies; the client's preUpdateCapture entry; record; verify. The baseline capture stopping is a stop; a later step failing is
  recorded and the run continues (exit 1 at the end). The cache rename for the routes that fail
  as "not in current catalog" is printed, not done.

stage1 (guard fails on a new bf6.exe; the game must be closed):
  Guide steps 1 to 5: executable identity; cache rename; capture with --update-check into
  reports\<name>-check-<date>\collection; client-check; frosty-capture-compare.py (and a second
  comparison against collection-fresh-cache when the baseline has one); frosty-mutator-values.py;
  frosty-hotfix-check.py. Exit codes that are results (compare 1, client-check 1, hotfix-check 1
  or 2) do not stop the run; a capture failure does. Ends with a summary table and the decision
  inputs, also written to <check folder>\stage1-summary.md. The hotfix or new-build decision
  (step 6) is never made here.

hotfix (a hotfix was decided; the game must be closed):
  Finishes the check so that it is the baseline of the next update, and Stage 0 finds nothing to do:
  copies the new descriptors to capture\toolchain; adds the client entry to BUILD.json, its check
  results written from comparison.json and hotfix-check\summary.json (--why explains what changed);
  copies the check's collection to capture\pre-update-<Head>-<check date>; takes a loaded-cache catalog,
  graph bodies, sight files, toolchain, strings and multiplayer copies; record; verify. It stops when the
  layouts differ, or when the installed game is not the one the check read. A second run does only
  what is missing; for a client already in BUILD.json, --label, --label-source and --why are not used.

newbuild (a new build was decided; the game must be closed; takes seconds):
  Creates builds\<label> with the descriptors the check read and a BUILD.json whose client entry is written
  from the check folder's files (--why is the decision), then the run folder and the update record. It stops when
  builds\<label> exists for another client, or when the installed game is not the one the check read. The old
  build stays open until `window` has printed that the game can start.

window (newbuild has run; the game must be closed):
  Every Frosty job of the update in one go, so the game is closed once: the Stage 1 capture
  (taken with --extend-from, so it is already the full capture) is copied in as
  capture\collection with its route list; toolchain copies; the build's own graph IDs file and
  graph bodies; strings; multiplayer copies; sight files; attachment icon atlas pages; the two
  material grids the hit zones are read from (raw capture, never an export). Then it
  prints YOU CAN PLAY NOW, and after that writes the catalog files, runs record and verify, and records and
  seals the previous build.

stage3 (no Frosty): writes the run folder's shared inputs (raw-index-old.tsv, raw-index-new.tsv,
  changed-routes.tsv, changed-not-held.tsv, new-assets.tsv, removed-assets.txt, all read through buildpaths.py) and runs
  the always-run scripts on the new build and, as the control, the old one: multi-package scan,
  bug rules, check-all; then the visual recoil census, vehicle archetypes, update extras, the
  consistency scans (frosty-update-scans.py) and the game logic (frosty-graph-diff.py).
  Writes stage3-summary.md.
lists (no Frosty): the four change lists (weapon diff, equipment lists, registry diff, sight list)
  with their controls on the saved 2.1.1.0 to 2.1.2.0 pair, then every row sorted (assign-start.tsv) and the
  lines left to judge (to-read.md), lists-counts.json and lists-summary.md. --selftest replays 2.1.2.5 to 2.1.3.0 into a temporary folder and compares
  with scripts\update-expected-2.1.2.5-2.1.3.0.json: run it after changing any list script.

Baseline (stage0 and stage1): the open build's newest capture\pre-update-*\collection, else
capture\collection; its descriptors are the descriptorsFile of the BUILD.json client whose
frostyArchiveHead is the baseline's gameHead.

Nothing is ever deleted or overwritten: a target that exists stops the step.
"""
import argparse
import collections
import concurrent.futures
import datetime
import hashlib
import importlib.util
import json
import msvcrt
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from pathlib import Path

RESEARCH = Path(__file__).resolve().parent.parent
SCRIPTS = RESEARCH / "scripts"
COLLECTOR = RESEARCH.parent / "BF6 Weapon Analyzer" / "scripts" / "frosty-collect-raw.ps1"
DM = r"C:\Users\royal\Documents\BF6 Datamining"
GAME = r"C:\Program Files\EA Games\Battlefield 6"
RUNTIME = r"FrostyToolsuite-battlefield6\FrostyEditor\bin\Release\Final"
STRINGS_ASSET = "Common/Localization/Languages/fs_us_loc"
TOOLCHAIN = ("Profiles/BF6SDK.dll", "FrostySdk.dll", "SharedTypeDescriptors.ebx", "FrostyCmd.exe")
IGNORED_GAME_FILES = ("eaanticheat", "preloader")
# EA app install and repair logs (repair of 4 Dec 2026 wrote ten); no game data
INSTALLER_LOG = "installlog.txt"
DATE = re.compile(r"(\d{4}-\d{2}-\d{2})([a-z]?)")

DRY = False
POOL = concurrent.futures.ThreadPoolExecutor(max_workers=5)   # each step is its own process holding a build in memory
STEPS = []  # (step, exit code or None, output file or "", note)
SECONDS = {}  # step -> how long its command ran


# ---------- small helpers ----------

def say(text=""):
    print(text, flush=True)


def py(script, *args, isolated=False):
    return [sys.executable, *(["-I"] if isolated else []), str(SCRIPTS / script), *[str(a) for a in args]]


def build_tool(a, *args):
    return py("frosty-build.py", "--datamining", a.datamining, *args)


def execute(cmd, cwd=RESEARCH):
    begun = time.monotonic()
    done = subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=True, errors="replace")
    done.seconds = round(time.monotonic() - begun)
    return done


def start(cmd):
    """Start a command that no other running step writes to or reads from; give the result to run(started=)."""
    return None if DRY else POOL.submit(execute, cmd)


def run(step, cmd, save=None, expected=(0,), marker=None, cwd=RESEARCH, started=None):
    """Run one command, or report one begun with start(). Returns (exit code, output); (None, "") under --dry-run.

    The output is printed and, with save, written to that file (stdout then stderr).
    A code in expected with marker in the output is a result; anything else is noted UNEXPECTED.
    """
    say(f"\n[{step}]")
    say(("WOULD RUN: " if DRY else "RUN: ") + subprocess.list2cmdline([str(c) for c in cmd]))
    if save:
        say(("WOULD WRITE: " if DRY else "OUTPUT TO: ") + str(save))
    if DRY:
        STEPS.append((step, None, str(save or ""), "dry run"))
        return None, ""
    done = started.result() if started else execute(cmd, cwd)
    text = done.stdout + (("\n" + done.stderr) if done.stderr.strip() else "")
    say(text.rstrip())
    say(f"exit code {done.returncode}")
    if save:
        if Path(save).exists():
            say(f"NOT WRITTEN: {save} exists; the output above is the only copy.")
        elif Path(save).parent.is_dir():
            Path(save).write_text(text, encoding="utf-8")
        else:
            say(f"NOT WRITTEN: folder {Path(save).parent} does not exist.")
    SECONDS[step] = done.seconds
    ok = done.returncode in expected and (marker is None or done.returncode == 0 or marker in text)
    STEPS.append((step, done.returncode, str(save or ""), "" if ok else "UNEXPECTED"))
    return done.returncode, text


def quiet(cmd):
    """Run a read-only command (also under --dry-run) and return (exit code, output)."""
    done = subprocess.run([str(c) for c in cmd], cwd=RESEARCH, capture_output=True, text=True, errors="replace")
    return done.returncode, (done.stdout.strip() or done.stderr.strip())


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def stamp(seconds):
    return datetime.datetime.fromtimestamp(seconds).strftime("%Y-%m-%d %H:%M:%S")


def ps_quote(text):
    return "'" + str(text).replace("'", "''") + "'"


def running(*names):
    """Names of running processes among names (PowerShell Get-Process); None if the check failed."""
    command = "@(Get-Process -Name " + ",".join(names) + " -ErrorAction SilentlyContinue | ForEach-Object { $_.ProcessName }) -join ','"
    done = subprocess.run(["powershell", "-NoProfile", "-Command", command], capture_output=True, text=True)
    if done.returncode:
        return None
    return [n for n in done.stdout.strip().split(",") if n]


def file_version(exe):
    done = subprocess.run(["powershell", "-NoProfile", "-Command",
                           f"(Get-Item -LiteralPath {ps_quote(exe)}).VersionInfo.FileVersion"],
                          capture_output=True, text=True)
    return done.stdout.strip() or f"(not read: {done.stderr.strip()[:200]})"


def summary_table():
    rows = ["| Step | Exit code | Output file | Note |", "|---|---|---|---|"]
    for step, code, out, note in STEPS:
        rows.append(f"| {step} | {'-' if code is None else code} | {out or '-'} | {note or '-'} |")
    return rows


def save_steps(folder, command):
    """<folder>\\<command>-steps.json for the update record (frosty-update-record.py). A step a re-run found done keeps its first result."""
    if DRY:
        return
    path = Path(folder) / f"{command}-steps.json"
    before = {s["step"]: s for s in load_json(path)} if path.is_file() else {}
    rows = [before[step] if note == "already there" and step in before else
            {"step": step, "exit": code, "seconds": SECONDS.get(step), "note": note} for step, code, _, note in STEPS]
    path.write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")


# ---------- build facts ----------

def open_build(a):
    code, text = quiet(build_tool(a, "status"))
    if code:
        sys.exit(f"STOP: frosty-build.py status failed: {text}")
    opened = [line.split()[0] for line in text.splitlines() if len(line.split()) > 1 and line.split()[1] == "open"]
    if len(opened) != 1:
        sys.exit(f"STOP: status lists {len(opened)} open builds {opened}; give --build.")
    return opened[0]


def guard(a):
    cmd = build_tool(a, "guard", a.build, "--game", a.game)
    code, text = quiet(cmd)
    say("RAN (read-only): " + subprocess.list2cmdline(cmd))
    say(f"  {text}\n  exit code {code}")
    return code == 0


def route_list(capture):
    """Newest capture\\raw-routes*.txt by the date in its name; plain raw-routes.txt is oldest."""
    def key(path):
        found = DATE.search(path.name)
        return (found.group(1), found.group(2), path.name) if found else ("", "", path.name)
    lists = [p for p in capture.glob("raw-routes*.txt") if "fresh-cache-only" not in p.name]
    if not lists:
        sys.exit(f"STOP: no raw-routes*.txt in {capture}")
    newest = max(lists, key=key)
    grids = sum(1 for line in open(newest, encoding="utf-8-sig") if line.strip().lower().endswith("materialgrid_win32"))
    if grids:
        sys.exit(f"STOP: {newest} holds {grids} level materialgrid_win32 routes (guide, Ground rules: never export them).")
    return newest


def baseline(bdir):
    """(collection, fresh-cache collection or None) of the build's current baseline."""
    def key(path):
        found = DATE.search(path.name)
        return (found.group(1), found.group(2), path.name) if found else ("", "", path.name)
    folders = [p for p in (bdir / "capture").glob("pre-update-*") if (p / "collection").is_dir()]
    parent = max(folders, key=key) if folders else bdir / "capture"
    fresh = parent / "collection-fresh-cache"
    return parent / "collection", (fresh if (fresh / "asset-catalog.json").is_file() else None)


def installed_client(info, exe_hash):
    return next((c for c in info.get("clients", []) if c.get("exeSha256") == exe_hash), None)


def baseline_descriptors(bdir, info, collection):
    """The descriptors file BUILD.json names for the client the baseline was captured on."""
    clients = info.get("clients", [])
    head = None
    identity = collection / "capture-identity.json"
    if identity.is_file():
        head = load_json(identity).get("gameHead")
    match = [c for c in clients if head is not None and c.get("frostyArchiveHead") == head]
    client = match[-1] if match else clients[-1]
    why = (f"client '{client.get('label')}' has frostyArchiveHead {head}, the baseline's gameHead" if match
           else f"no client has the baseline's gameHead {head}; used the last client '{client.get('label')}'")
    return bdir / client["descriptorsFile"], why


# ---------- stage 0 ----------

def need_check(a, bdir, collection):
    """(needed, lines) for the Stage 0 need check. Guard must already have passed."""
    catalog = collection / "asset-catalog.json"
    if not catalog.is_file():
        return True, [f"no baseline catalog at {catalog}"]
    cut = catalog.stat().st_mtime
    newer, newest, count = [], None, 0
    for folder, _, files in os.walk(a.game):
        for name in files:
            if name.lower().startswith(IGNORED_GAME_FILES):
                continue
            if name.lower() == INSTALLER_LOG and "__installer" in folder.lower():
                continue
            count += 1
            full = os.path.join(folder, name)
            try:
                mtime = os.stat(full).st_mtime
            except OSError:
                continue
            if newest is None or mtime > newest[0]:
                newest = (mtime, full)
            if mtime > cut:
                newer.append((mtime, full))
    lines = [f"baseline catalog: {catalog} (written {stamp(cut)})",
             f"game files checked: {count} under {a.game} (EAAntiCheat*, preloader* and __Installer InstallLog.txt left out); "
             f"newest is {newest[1]} ({stamp(newest[0])})" if newest else f"no files found under {a.game}",
             f"game files newer than the baseline catalog: {len(newer)}"]
    lines += [f"  newer: {path} ({stamp(mtime)})" for mtime, path in sorted(newer, reverse=True)[:10]]
    return bool(newer) or newest is None, lines


def sights_condition(bdir, info):
    """(run it, reason, mesh list or None) for the reference's Stage 0 step 3 condition."""
    def key(path):
        found = DATE.search(path.name)
        return found.group(1) if found else ""
    folders = [p for p in (bdir / "reports").glob("sight-files-*")
               if re.fullmatch(r"sight-files-\d{4}-\d{2}-\d{2}[a-z]?", p.name) and (p / "mesh-list.txt").is_file()]
    if not folders:
        previous = info.get("previousBuild")
        old = []
        if previous:
            old = [p for p in (bdir.parent / previous / "reports").glob("sight-files-*") if (p / "mesh-list.txt").is_file()]
        meshes = max(old, key=key) / "mesh-list.txt" if old else None
        return True, f"{bdir.name} has no reports\\sight-files-<date> folder", meshes
    newest = max(folders, key=key)
    meshes = newest / "mesh-list.txt"
    later = [c for c in info.get("clients", []) if c.get("checkedUtc", "")[:10] > key(newest)]
    if later:
        return True, (f"client '{later[-1].get('label')}' (checked {later[-1]['checkedUtc'][:10]}) was added after "
                      f"{newest.name}"), meshes
    return False, (f"{newest} is the baseline: no client was added after it. Sights drawn since then cannot be "
                   "detected here; if any were, add their meshes to a new list and pass --sights"), meshes


def copy_file(source, target):
    say(("WOULD COPY: " if DRY else "COPY: ") + f"{source} -> {target}")
    if not Path(source).is_file():
        say("  MISSING SOURCE")
        return False
    if Path(target).exists():
        say("  NOT COPIED: target exists")
        return False
    if not DRY:
        Path(target).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    return True


def export_strings(a, target):
    """FrostyCmd export-strings under the capture lock (one Frosty process at a time)."""
    exe = Path(a.runtime) / "FrostyCmd.exe"
    cmd = [exe, "export-strings", "bf6", a.game, STRINGS_ASSET, target]
    if DRY:
        say(f"WOULD TAKE the capture lock {Path(a.datamining) / '.frosty-capture.lock'} and check that no FrostyCmd is running")
        return run("strings export", cmd, cwd=exe.parent)
    if Path(target).exists():
        say(f"\n[strings export]\nNOT RUN: {target} exists")
        STEPS.append(("strings export", None, str(target), "UNEXPECTED: target exists"))
        return None, ""
    lock = open(Path(a.datamining) / ".frosty-capture.lock", "a+")
    try:
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError:
        say("\n[strings export]\nNOT RUN: the capture lock is held")
        STEPS.append(("strings export", None, str(target), "UNEXPECTED: capture lock held"))
        return None, ""
    try:
        busy = running("FrostyCmd")
        if busy is None or busy:
            say(f"\n[strings export]\nNOT RUN: FrostyCmd process check gave {busy}")
            STEPS.append(("strings export", None, str(target), "UNEXPECTED: FrostyCmd running or check failed"))
            return None, ""
        Path(target).parent.mkdir(parents=True, exist_ok=True)
        result = run("strings export", cmd, cwd=exe.parent)
        if result[0] == 0 and not Path(target).is_file():
            STEPS[-1] = ("strings export", 0, str(target), "UNEXPECTED: no file written")
        elif result[0] == 0:
            STEPS[-1] = ("strings export", 0, str(target), "")
        return result
    finally:
        lock.close()


def there(step, path):
    """True when a job's output is already on disk: a second run does only what is missing."""
    if Path(path).exists():
        say(f"\n[{step}]\nALREADY THERE: {path}")
        STEPS.append((step, None, str(path), "already there"))
        return True
    return False


def job(a, step, made, finished, work):
    """A Frosty job that a second run repeats unless it finished: `finished` is the last file it writes.

    What an interrupted or failed job left of `made` moves to reports\\interrupted, out of the build and its
    manifest, so that it is neither taken for a result nor in the way of the next try."""
    if there(step, finished):
        return
    def set_aside():
        if not DRY and made.exists():
            target = Path(a.datamining) / "reports" / "interrupted" / f"{a.build}-{made.name}-{datetime.datetime.now():%Y-%m-%d-%H%M%S-%f}"
            target.parent.mkdir(parents=True, exist_ok=True)
            made.rename(target)
            say(f"MOVED: the unfinished {made} -> {target}")
    set_aside()
    work()
    if not DRY and (STEPS[-1][3].startswith("UNEXPECTED") or not Path(finished).exists()):
        if made.exists():
            STEPS[-1] = (*STEPS[-1][:3], "UNEXPECTED")
        set_aside()


def adopt_check(source, parent):
    """Copy a Stage 1 check's collection to parent\\collection. Its catalog comes from a rebuilt cache and goes to
    parent\\collection-fresh-cache; its extended route list becomes parent\\raw-routes.txt."""
    collection, fresh = parent / "collection", parent / "collection-fresh-cache" / "asset-catalog.json"
    if collection.exists():
        say(f"{collection} exists: used as it is.")
        return
    partial = parent / "collection.copying"
    if partial.exists():
        sys.exit(f"STOP: {partial} is left from an interrupted copy. Remove it and run this again.")
    say(("WOULD COPY: " if DRY else "COPY: ") + f"{source} -> {collection}")
    say("  its catalog, which comes from a rebuilt cache, goes to " + str(fresh))
    if not DRY:
        shutil.copytree(source, partial)
        for folder, _, names in os.walk(partial):   # a sealed build's files are read-only; these are not sealed
            for name in names:
                os.chmod(Path(folder) / name, stat.S_IREAD | stat.S_IWRITE)
        fresh.parent.mkdir(parents=True)
        shutil.move(str(partial / "asset-catalog.json"), fresh)
        shutil.copyfile(partial / "capture-identity.json", fresh.parent / "capture-identity.json")
        shutil.copyfile(partial / "routes-extended.txt", parent / "raw-routes.txt")
        partial.rename(collection)
    STEPS.append(("copy capture", None, str(collection), "dry run" if DRY else ""))


def loaded_catalog(a, bdir, parent):
    """parent\\collection's catalog from the cache the Stage 1 capture built, now a loaded cache.

    The adopted catalog gives one file GUID to two assets in places (2.1.3.0: 1,195 GUIDs), and the site
    checks stop on that. A loaded cache's catalog does not: one catalog-only pass writes it."""
    target = parent / "collection" / "asset-catalog.json"
    if there("loaded-cache catalog", target):
        return
    made, rel = parent / "loaded-catalog", parent.relative_to(bdir).as_posix()
    job(a, "loaded-cache catalog", made, made / "asset-catalog.json", lambda: run(
        "loaded-cache catalog", py("frosty-capture.py", "loaded-catalog", "--build", a.build, "--into",
                                   f"{rel}/loaded-catalog", "--catalog", "--datamining", a.datamining, "--game", a.game)))
    if DRY or not made.is_dir():
        return
    shutil.copyfile(parent / "loaded-catalog" / "asset-catalog.json", target)
    run("record", build_tool(a, "record", a.build))


def copy_toolchain(a, target):
    sources = [Path(a.runtime) / part for part in TOOLCHAIN] + [COLLECTOR]
    for source_file in sources:
        copy_file(source_file, target / source_file.name)
    absent = [f.name for f in sources if not f.is_file()]
    STEPS.append(("toolchain copies", None, str(target),
                  "UNEXPECTED: missing " + ", ".join(absent) if absent else "dry run" if DRY else ""))


def graph_bodies(a, bdir, parent, name, more_raw=()):
    """The graph bodies of parent\\collection: a re-baked body has a new ID, so the IDs are read from it."""
    ids = parent / "expression-graph-resource-ids.txt"
    if ids.is_file():
        say(f"{ids} exists: used as it is.")
    else:
        run("graph IDs", py("frosty-graph-ids.py", ids, parent / "collection" / "raw", *more_raw, "--descriptors",
                            Path(a.runtime) / "SharedTypeDescriptors.ebx"))
    made = parent / "graph-bodies"
    job(a, "graph bodies", made, made / "resource-status.jsonl", lambda: run(
        "graph bodies", py("frosty-capture.py", name, "--build", a.build, "--into",
                           f"{parent.relative_to(bdir).as_posix()}/graph-bodies",
                           "--resource-ids-file", ids, "--datamining", a.datamining, "--game", a.game)))


def mp_copies(a, bdir, since):
    """Multiplayer copies, unless a folder dated since or later is there."""
    held = [p.parent for p in sorted((bdir / "reports").glob("mp-copies-*/raw-status.jsonl"))
            if (DATE.search(p.parent.name) or [""])[0] >= since]
    if held and there("multiplayer copies", held[-1]):
        return
    def work():
        code, text = run("multiplayer copies", py("frosty-mp-copies.py", f"mp-copies-{a.date}", "--build", a.build,
                                                  "--datamining", a.datamining, "--game", a.game))
        if code and "Nothing to write" in text:
            STEPS[-1] = (STEPS[-1][0], code, "", "result: the capture already holds every multiplayer copy")
    made = bdir / "reports" / f"mp-copies-{a.date}"
    job(a, "multiplayer copies", made, made / "raw-status.jsonl", work)


def sight_files(a, bdir, meshes):
    made = bdir / "reports" / f"sight-files-{a.date}"
    job(a, "sight files", made, made / "sight-values.tsv", lambda: run(
        "sight files", py("frosty-sight-diff.py", "export", made.name, "--build", a.build, "--meshes", meshes,
                          "--datamining", a.datamining, "--game", a.game, isolated=True)))


def finish_baseline(a, bdir, info, folder, exe_hash, since, note):
    """Everything a baseline holds beside its collection, its BUILD.json entry, record and verify."""
    rel = folder.relative_to(bdir).as_posix()
    say("\n== Graph bodies ==")
    graph_bodies(a, bdir, folder, f"{folder.name}-graph-bodies", [] if DRY else reversed(paths().raw_roots(a.build, a.datamining)))

    say("\n== Sight files ==")
    wanted, reason, meshes = sights_condition(bdir, info)
    force = getattr(a, "sights", False)
    say(f"  {'RUN' if wanted else 'SKIP'}: {reason}" + ("; --sights forces it" if force and not wanted else ""))
    if not (wanted or force):
        STEPS.append(("sight files", None, "", "skipped: the existing folder is the baseline"))
    elif meshes is None:
        say("NOT RUN: no mesh-list.txt found in this build or the previous one.")
        STEPS.append(("sight files", None, "", "UNEXPECTED: no mesh list"))
    else:
        sight_files(a, bdir, meshes)

    say("\n== Toolchain and strings ==")
    copy_toolchain(a, folder / "toolchain")
    strings = folder / "fs_us_loc.strings.tsv"
    job(a, "strings export", strings, strings, lambda: export_strings(a, strings))

    say("\n== Multiplayer copies ==")
    mp_copies(a, bdir, since)

    say("\n== BUILD.json, record and verify ==")
    entry = {"capturedUtc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "folder": rel}
    for key, name in (("routesFile", "raw-routes.txt"), ("freshCacheRoutesFile", "raw-routes-fresh-cache-only.txt"),
                      ("catalogFile", "collection-fresh-cache/asset-catalog.json"),
                      ("loadedCacheCatalogFile", "collection/asset-catalog.json"),
                      ("graphBodiesFolder", "graph-bodies"), ("stringsFile", "fs_us_loc.strings.tsv")):
        if (folder / name).exists():
            entry[key] = f"{rel}/{name}"
    entry["note"] = note
    say(("WOULD ADD" if DRY else "ADD") + f" preUpdateCapture to the client's entry in {bdir / 'BUILD.json'}: {rel}")
    if not DRY:
        info = load_json(bdir / "BUILD.json")
        installed_client(info, exe_hash)["preUpdateCapture"] = entry
        save_build(bdir, info)
    run("record", build_tool(a, "record", a.build))
    run("verify", build_tool(a, "verify", a.build))


def save_build(bdir, info):
    (bdir / "BUILD.json").write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def stage0(a):
    bdir = Path(a.datamining) / "builds" / a.build
    info = load_json(bdir / "BUILD.json")
    say(f"Stage 0 for open build {a.build} ({bdir}), date {a.date}" + (" [DRY RUN: nothing is changed]" if DRY else ""))

    say("\n== Need check ==")
    if not guard(a):
        sys.exit(f"STOP: guard fails, so the installed bf6.exe is not a recorded client of {a.build}. The game has "
                 "already updated: Stage 0 can no longer be run, Stage 1 applies "
                 "(python scripts/frosty-update-run.py stage1).")
    collection, fresh = baseline(bdir)
    needed, facts = need_check(a, bdir, collection)
    say("  guard passes: the installed client is a recorded client of the open build")
    for line in facts:
        say("  " + line)
    if not needed:
        say(f"\nStage 0 not needed: {collection} is the pre-update baseline")
        say(f"  (rebuilt-cache part: {fresh})" if fresh else "  (it has no collection-fresh-cache)")
        if not a.force:
            return 0
        say("--force given: running Stage 0 anyway.")
    else:
        say("\nStage 0 is needed: the baseline is missing or the game files are newer than it.")

    exe_hash = sha256(Path(a.game) / "bf6.exe")
    client = installed_client(info, exe_hash) or {}
    client_id = a.client or str(client.get("frostyArchiveHead") or "")
    if not client_id:
        sys.exit("STOP: the installed client's BUILD.json entry has no frostyArchiveHead; give --client <id>.")
    say(f"\nInstalled client: '{client.get('label')}', bf6.exe SHA-256 {exe_hash}, file version "
        f"{client.get('exeFileVersion')}, Frosty archive Head {client.get('frostyArchiveHead')}, "
        f"SDK {client.get('sdkVersion')}")
    name = f"pre-update-{client_id}-{a.date}"
    folder = bdir / "capture" / name
    rel = f"capture/{name}"
    if folder.exists():
        message = f"{folder} exists. Captures never reuse a folder: use another --date or --client."
        if not DRY:
            sys.exit("STOP: " + message)
        say("WOULD STOP: " + message)
    routes = route_list(bdir / "capture")
    notes = info.get("notes", "")
    say(f"Route list: {routes}")
    say("  BUILD.json notes " + ("name this file." if routes.name in notes else
                                 "do NOT name this file; check it is the list for the next update."))
    if Path(a.runtime) != Path(a.datamining) / RUNTIME:
        say(f"NOTE: --runtime {a.runtime} is used for the toolchain copies and the strings export only; "
            f"frosty-capture.py and frosty-sight-diff.py always use {Path(a.datamining) / RUNTIME}.")

    say("\n== Baseline capture ==")
    code, _ = run("baseline capture", py("frosty-capture.py", name, "--build", a.build, "--into", f"{rel}/collection",
                                         "--catalog", "--routes-file", routes, "--datamining", a.datamining,
                                         "--game", a.game))
    if code:
        say("\nSTOP: the baseline capture failed. Nothing else was run. Check for a stuck FrostyCmd or powershell process.")
        return 1
    status = folder / "collection" / "raw-status.jsonl"
    fresh_routes = folder / "raw-routes-fresh-cache-only.txt"
    cache = Path(a.runtime) / "Caches" / "bf6.cache"
    cache_aside = cache.with_name(f"bf6-{client_id}-{a.date}.cache")
    follow_up = py("frosty-capture.py", f"{name}-fresh-cache", "--build", a.build, "--into",
                   f"{rel}/collection-fresh-cache", "--catalog", "--routes-file", fresh_routes,
                   "--datamining", a.datamining, "--game", a.game)
    absent = []
    if DRY:
        say(f"WOULD READ: {status} and count the failures whose reason is 'not in current catalog'")
        say(f"WOULD WRITE (only if there are any): {fresh_routes}")
    else:
        other = []
        for line in open(status, encoding="utf-8-sig"):
            row = json.loads(line)
            if row["status"] != "success":
                (absent if "not in current catalog" in (row.get("reason") or "").lower() else other).append(row)
        say(f"Baseline failures: {len(absent)} 'not in current catalog', {len(other)} other")
        for row in other[:20]:
            say(f"  OTHER FAILURE {row['path']}: {row.get('reason')}")
        if absent and not fresh_routes.exists():
            fresh_routes.write_text("\n".join(row["path"] for row in absent) + "\n", encoding="ascii")
            say(f"WROTE: {fresh_routes} ({len(absent)} routes)")
    if DRY or absent:
        say("Follow-up for the 'not in current catalog' routes (reference, Stage 0 step 1; NOT done by this script):")
        say("  a loaded cache does not list them. Routes also absent from a rebuilt cache are simply not in the game;")
        say("  compare with the last capture's failures. With the game and Frosty closed:")
        say(f"  1. rename {cache} to {cache_aside}")
        say("  2. " + subprocess.list2cmdline([str(c) for c in follow_up]))
        say("     (it runs record itself; Stage 1 then uses collection-fresh-cache as --baseline-catalog)")

    finish_baseline(a, bdir, info, folder, exe_hash, a.date,
                    f"Stage 0 baseline from a loaded cache; route list {routes.name}.")

    say("\n== Summary ==")
    for row in summary_table():
        say(row)
    say("\nLeft for the session:")
    say("  - The follow-up capture on a rebuilt cache printed under the baseline capture, if any route failed as not in catalog.")
    say("  - Gate: failures are only routes absent from the catalog (compare with the last capture's); re-hash a")
    say("    sample of raw files against raw-status.jsonl; verify is clean.")
    say("  - If sights were drawn since the newest sight-files folder: extend the mesh list and run with --sights.")
    bad = [s for s in STEPS if s[3].startswith("UNEXPECTED")]
    if bad:
        say(f"\n{len(bad)} step(s) did not finish as expected: " + ", ".join(s[0] for s in bad))
    return 1 if bad else 0


# ---------- stage 1 ----------

def decision_inputs(check, identity, cache_note):
    """Lines for the decision's inputs, read from the files the steps wrote."""
    lines = ["## Decision inputs (reference, 'Hotfix or new build')", "", f"- Executable: {identity}", f"- Cache: {cache_note}"]
    codes = {step: code for step, code, _, _ in STEPS}
    layout = {0: "identical (exit 0)", 1: "DIFFER (exit 1): a new build is needed"}.get(codes.get("client-check"), "not known")
    lines.append(f"- Type layouts (client-check): {layout}")
    for label, name in (("Comparison", "comparison.json"), ("Fresh-cache comparison", "comparison-fresh-cache.json")):
        path = check / name
        if not path.is_file():
            continue
        data = load_json(path)
        cat, raw = data["catalog"], data["raw"]
        lines.append(f"- {label} ({name}): Head {data['baseline']['gameHead']} -> {data['new']['gameHead']}; "
                     f"catalog {data['baseline']['assets']} -> {data['new']['assets']} assets, added {len(cat['added'])}, "
                     f"removed {len(cat['removed'])}, "
                     + ", ".join(f"{k} changed {len(v)}" for k, v in cat["changed"].items())
                     + f"; changed by area {cat['changedAnyByArea']}")
        lines.append(f"  raw: {raw['comparedRoutes']} compared, SHA-256 changed {len(raw['sha256Changed'])} "
                     f"{raw['sha256ChangedByArea']}; new failures {len(raw['newFailures'])}, new successes "
                     f"{len(raw['newSuccesses'])}, failing in both {len(raw['failuresInBoth'])}; missing in new "
                     f"{len(raw['missingInNew'])}, missing in baseline {len(raw['missingInBaseline'])}; disk mismatches "
                     f"{len(raw['diskHashMismatch']['baseline'])} / {len(raw['diskHashMismatch']['new'])}; "
                     f"coverage complete: {raw['coverageComplete']}")
    hot = check / "hotfix-check" / "summary.json"
    meaning = {0: "nothing gameplay changed", 1: "a registry row, watched mutator or gameplay path changed",
               2: "nothing changed but coverage is incomplete"}.get(codes.get("hotfix-check"), "not known")
    lines.append(f"- Hotfix check: exit {codes.get('hotfix-check')} ({meaning})")
    if hot.is_file():
        data = load_json(hot)
        lines.append(f"  changed: {data.get('changed')}; incomplete: {data.get('incomplete')}")
    watched = check / "watched-values.md"
    if watched.is_file():
        lines += ["- Watched mutator values (default / min / max):", ""]
        lines += [l for l in watched.read_text(encoding="utf-8-sig").splitlines() if l.startswith("|")]
    lines += ["", "The decision (hotfix, new build, or held) is not made by this script: reference, 'Hotfix or new build'.",
              "Explain every comparison exit 1 (missing routes, new failures) before deciding, and record",
              "catalogCheck, rawCheck and hotfixCheck in the client entry."]
    return lines


def stage1(a):
    bdir = Path(a.datamining) / "builds" / a.build
    info = load_json(bdir / "BUILD.json")
    label = re.sub(r"[^A-Za-z0-9._-]+", "-", a.previous_label or a.build)
    check_name = f"{a.name}-check-{a.date}"
    check = bdir / "reports" / check_name
    say(f"Stage 1 for open build {a.build} ({bdir}), date {a.date}" + (" [DRY RUN: nothing is changed]" if DRY else ""))

    say("\n== Guard must fail ==")
    if guard(a):
        message = (f"guard passes: the installed bf6.exe is a recorded client of {a.build}. The client is unchanged; "
                   "Stage 1 does not apply.")
        if not DRY:
            say(message)
            return 0
        say("WOULD STOP HERE: " + message + " (dry run: the plan below is printed anyway)")

    say("\n== 1. Executable identity ==")
    exe = Path(a.game) / "bf6.exe"
    identity = f"{exe}: SHA-256 {sha256(exe)}, file version {file_version(exe)}"
    say(identity)
    say("  (do not order builds by the file version; use the hash for identity and the Frosty archive Head for order)")

    say("\n== Game and Frosty must be closed ==")
    busy = running("bf6", "FrostyCmd")
    message = "the process check failed" if busy is None else f"running: {', '.join(busy)}"
    if busy is None or busy:
        if not DRY:
            sys.exit(f"STOP: {message}. Close the game and any FrostyCmd, then run stage1 again.")
        say(f"WOULD STOP HERE: {message}")
    else:
        say("No bf6 or FrostyCmd process is running.")

    collection, fresh = baseline(bdir)
    descriptors, why = baseline_descriptors(bdir, info, collection)
    runtime_descriptors = Path(a.runtime) / "SharedTypeDescriptors.ebx"
    routes = route_list(bdir / "capture")
    new = check / "collection"
    say(f"\nBaseline: {collection}")
    say(f"Baseline rebuilt-cache collection: {fresh or 'none (the baseline catalog is used as it is)'}")
    say(f"Baseline descriptors: {descriptors} ({why})")
    say(f"Route list: {routes}")
    say(f"Check folder: {check}")
    for path in (collection / "asset-catalog.json", collection / "raw-status.jsonl", descriptors):
        if not path.is_file():
            sys.exit(f"STOP: {path} is missing.")
    if check.exists():
        if not DRY:
            sys.exit(f"STOP: {check} exists. Use another --name or --date.")
        say(f"WOULD STOP: {check} exists.")
    if Path(a.runtime) != Path(a.datamining) / RUNTIME:
        say(f"NOTE: frosty-capture.py always uses {Path(a.datamining) / RUNTIME}; --runtime {a.runtime} reaches "
            "only the cache rename, client-check and the descriptor arguments.")

    say("\n== 2. Fresh cache ==")
    cache = Path(a.runtime) / "Caches" / "bf6.cache"
    aside = cache.with_name(f"bf6-{label}-{a.date}.cache")
    say(("WOULD RENAME: " if DRY else "RENAME: ") + f"{cache} -> {aside}")
    if aside.exists():
        if not DRY:
            sys.exit(f"STOP: {aside} exists; nothing is overwritten. Use another --previous-label.")
        say("  WOULD STOP: the target exists.")
    if not cache.is_file():
        cache_note = f"{cache} was not there; Frosty builds a full cache anyway"
        say("  " + cache_note)
    else:
        if not DRY:
            cache.rename(aside)
        cache_note = f"renamed to {aside} (disposable: offer its deletion in the final report)"
    STEPS.append(("cache rename", None, str(aside), "dry run" if DRY else ""))

    say("\n== 3. Capture the new client ==")
    code, text = run("capture", py("frosty-capture.py", check_name, "--build", a.build, "--into",
                                   f"reports/{check_name}/collection", "--catalog", "--routes-file", routes,
                                   "--extend-from", (fresh or collection) / "asset-catalog.json",
                                   "--update-check", "--datamining", a.datamining, "--game", a.game))
    if code:
        say(f"\nSTOP: the capture failed. Nothing after it was run. The cache: {cache_note}.")
        return 1
    if not DRY:
        (check / "capture.txt").write_text(text, encoding="utf-8")
        STEPS[-1] = ("capture", code, str(check / "capture.txt"), "")

    say("\n== 4. Type layouts ==")
    run("client-check", build_tool(a, "client-check", a.build, "--game", a.game, "--runtime", a.runtime),
        save=check / "client-check.txt", expected=(0, 1), marker="Type layouts")

    say("\n== 5. Catalog and raw comparison ==")
    cmd = py("frosty-capture-compare.py", collection, new, check / "comparison.json")
    if fresh:
        cmd += ["--baseline-catalog", str(fresh)]
    run("compare", cmd, save=check / "comparison.txt", expected=(0, 1), marker="Written:")
    fresh_raw = fresh if fresh and (fresh / "raw-status.jsonl").is_file() else None
    if fresh_raw:
        say("\nThe baseline's rebuilt-cache-only routes are compared separately. Exit 1 is expected here: every")
        say("route outside collection-fresh-cache counts as 'missing in baseline'.")
        run("compare fresh-cache", py("frosty-capture-compare.py", fresh, new, check / "comparison-fresh-cache.json"),
            save=check / "comparison-fresh-cache.txt", expected=(0, 1), marker="Written:")

    say("\n== 5b. Watched mutator values ==")
    # The new collection's catalog comes from a rebuilt cache and can give one file GUID to two
    # assets; the baseline's loaded-cache catalog, read first, decides those (2.1.2.5: MUT_CHIITest
    # and MUT_PVE).
    run("watched values", py("frosty-mutator-values.py", collection, new, "--descriptors", descriptors,
                             runtime_descriptors, "--catalog", collection / "asset-catalog.json"),
        save=check / "watched-values.md")

    say("\n== 5c. Hotfix check ==")
    cmd = py("frosty-hotfix-check.py", collection, new, "--out-dir", check / "hotfix-check",
             "--old-descriptors", descriptors, "--new-descriptors", runtime_descriptors)
    for extra in ([str(fresh_raw)] if fresh_raw else []) + a.old_extra:
        cmd += ["--old-extra", extra]
    for extra in a.new_extra:
        cmd += ["--new-extra", extra]
    if fresh:
        cmd += ["--old-catalog", str(fresh)]
    run("hotfix-check", cmd, save=check / "hotfix-check.txt", expected=(0, 1, 2))
    if not DRY and not (check / "hotfix-check" / "summary.json").is_file():
        STEPS[-1] = (*STEPS[-1][:3], "UNEXPECTED: no hotfix-check\\summary.json")

    say("\n== Summary ==")
    lines = [f"# Stage 1 summary: {check_name} (open build {a.build})", "", *summary_table(), "",
             "Exit codes that are results, not failures: client-check 1 (layouts differ), compare 1 (coverage",
             "incomplete), hotfix-check 1 (gameplay changed) or 2 (coverage incomplete).", ""]
    if DRY:
        lines += ["## Decision inputs (reference, 'Hotfix or new build')", "",
                  "(dry run: read after the run from client-check.txt, comparison.json, comparison-fresh-cache.json,",
                  "watched-values.md and hotfix-check\\summary.json)"]
    else:
        lines += decision_inputs(check, identity, cache_note)
    for line in lines:
        say(line)
    target = check / "stage1-summary.md"
    say(("\nWOULD WRITE: " if DRY else "\nWRITTEN: ") + str(target))
    if not DRY:
        target.write_text("\n".join(lines) + "\n", encoding="utf-8")
        save_steps(check, "stage1")
    say("\nStopped before the decision. Next: reference, 'Hotfix or new build' (hotfix, new build, or held); record comes after it.")
    say("For a hotfix: keep the game closed and run")
    say(f"  python scripts/frosty-update-run.py hotfix --check \"{check}\" --label <label> --label-source <text> --why <text>")
    say("which records the client and makes this capture the baseline of the next update.")
    say("For a new build: keep the game closed and run")
    say(f"  python scripts/frosty-update-run.py newbuild --check \"{check}\" --label <new build> --label-source <text> --why <text>")
    say(f"  python scripts/frosty-update-run.py window --build <new build> --check \"{check}\"")
    say("which create the build, copy this capture in (no second capture) and run the other Frosty jobs.")
    return 1 if any(s[3].startswith("UNEXPECTED") for s in STEPS) else 0


# ---------- a hotfix client ----------

def check_is_whole(source):
    for name in ("raw-status.jsonl", "asset-catalog.json", "capture-identity.json", "routes-extended.txt"):
        if not (source / name).is_file():
            sys.exit(f"STOP: {source / name} is missing; the check capture was not an extended one. Capture again (reference, Stage 2).")


def check_covers_game(a, bdir, check):
    """(what client-check printed, bf6.exe hash); stops unless the check read the game as it is installed now."""
    say("\n== The check covers the installed game ==")
    text = (check / "client-check.txt").read_text(encoding="utf-8")
    if "{" not in text:
        sys.exit(f"STOP: {check / 'client-check.txt'} holds no client entry.")
    printed = json.JSONDecoder().raw_decode(text[text.index("{"):])[0]
    exe_hash = sha256(Path(a.game) / "bf6.exe")
    if exe_hash != printed["exeSha256"]:
        sys.exit(f"STOP: the installed bf6.exe is {exe_hash}, the check read {printed['exeSha256']}. Run stage1 again.")
    newer, facts = need_check(a, bdir, check / "collection")
    for line in facts:
        say("  " + line)
    if newer:
        sys.exit("STOP: the game files changed after the check capture. Run stage1 again.")
    busy = running("bf6", "FrostyCmd")
    if busy is None or busy:
        message = "the process check failed" if busy is None else "running: " + ", ".join(busy)
        if not DRY:
            sys.exit(f"STOP: {message}. Close the game and any FrostyCmd, then run this again.")
        say("WOULD STOP HERE: " + message)
    return printed, exe_hash


def runtime_descriptors(a, printed):
    source = Path(a.runtime) / "SharedTypeDescriptors.ebx"
    if sha256(source) != printed["descriptorsSha256"]:
        sys.exit(f"STOP: {source} is not the file client-check read. Run stage1 again.")
    return source


def client_entry(a, bdir, check, printed, identity, new_build=False):
    """The BUILD.json entry of a new client, its check results read from the check folder's files."""
    rel = check.relative_to(bdir if not new_build else bdir.parent.parent).as_posix()
    by_area = lambda counts: ", ".join(f"{k} {v}" for k, v in counts.items()) or "none"
    data = load_json(check / "comparison.json")
    cat, raw = data["catalog"], data["raw"]
    moved = sorted(set().union(*(cat["changed"][k] for k in cat["changed"])))
    hot = load_json(check / "hotfix-check" / "summary.json")
    names = lambda rows: ": " + ", ".join(rows) if 0 < len(rows) <= 12 else ""
    was, now = data["baseline"], data["new"]
    entry = {"label": a.label, "labelSource": a.label_source, "exeSha256": printed["exeSha256"],
             "exeFileVersion": file_version(Path(a.game) / "bf6.exe"),
             "descriptorsFile": f"capture/toolchain/SharedTypeDescriptors-{identity['gameHead']}-{check_date(check)}.ebx",
             "descriptorsSha256": printed["descriptorsSha256"], "layoutEquivalentTo": printed["layoutEquivalentTo"],
             "frostyArchiveHead": identity["gameHead"], "sdkVersion": identity.get("sdkVersion"),
             "checkedUtc": printed["checkedUtc"],
             "layoutCheck": f"client-check against {bdir.name}: type layouts {'identical' if printed['layoutEquivalentTo'] else 'differ'}. "
                            f"See {rel}/client-check.txt.",
             "catalogCheck": f"Archive Head {was['gameHead']} to {now['gameHead']}. {was['assets']} to {now['assets']} assets; "
                             f"{len(cat['added'])} added, {len(cat['removed'])} removed, {len(moved)} changed{names(moved)}. "
                             f"See {rel}/comparison.json.",
             "rawCheck": f"{raw['comparedRoutes']} routes compared by SHA-256, {len(raw['sha256Changed'])} changed "
                         f"({by_area(raw['sha256ChangedByArea'])}); {len(raw['newFailures'])} new failures, "
                         f"{len(raw['missingInNew'])} missing in the new capture; disk mismatches "
                         f"{len(raw['diskHashMismatch']['baseline'])} / {len(raw['diskHashMismatch']['new'])}.",
             "hotfixCheck": f"Changed: {hot.get('changed') or 'nothing'}; incomplete: {hot.get('incomplete') or 'nothing'}. "
                            f"{'New build' if new_build else 'Explained'}: {a.why}"}
    if new_build:
        entry["descriptorsFile"] = "capture/toolchain/SharedTypeDescriptors.ebx"
        del entry["labelSource"], entry["layoutEquivalentTo"]   # the build holds the first; there is no older layout here
    elif a.patch_notes:
        entry["patchNotes"] = a.patch_notes
    return entry


def check_date(check):
    found = DATE.search(check.name)
    if not found:
        sys.exit(f"STOP: {check.name} has no date in its name; a baseline is ordered by it.")
    return found[0]


def hotfix(a):
    """Record a decided hotfix client and make its check capture the baseline of the next update."""
    bdir = Path(a.datamining) / "builds" / a.build
    check = Path(a.check).resolve()
    source = check / "collection"
    say(f"Hotfix client of open build {a.build} from {check}" + (" [DRY RUN: nothing is changed]" if DRY else ""))
    if bdir.resolve() not in check.parents:
        sys.exit(f"STOP: {check} is not in {bdir}.")
    check_is_whole(source)

    printed, exe_hash = check_covers_game(a, bdir, check)
    if not printed.get("layoutEquivalentTo"):
        sys.exit("STOP: client-check found different type layouts, so this is a new build, not a hotfix (reference).")

    say("\n== The client's entry ==")
    info = load_json(bdir / "BUILD.json")
    identity = load_json(source / "capture-identity.json")
    client = installed_client(info, exe_hash)
    if client:
        say(f"Already in BUILD.json as '{client['label']}'.")
    else:
        if not (a.label and a.label_source and a.why):
            sys.exit("Give --label, --label-source and --why: the client is not in BUILD.json yet.")
        client = client_entry(a, bdir, check, printed, identity)
        say(json.dumps(client, indent=2, ensure_ascii=False))
        copy_file(runtime_descriptors(a, printed), bdir / client["descriptorsFile"])
        info["clients"].append(client)
        say(("WOULD WRITE: " if DRY else "WRITTEN: ") + str(bdir / "BUILD.json"))
        if not DRY:
            save_build(bdir, info)

    say("\n== The check capture becomes the baseline ==")
    folder = bdir / "capture" / f"pre-update-{identity['gameHead']}-{check_date(check)}"
    if not DRY:
        folder.mkdir(exist_ok=True)
    adopt_check(source, folder)
    loaded_catalog(a, bdir, folder)
    finish_baseline(a, bdir, info, folder, exe_hash, check_date(check)[:10],
                    f"The Stage 1 check of this client ({check.relative_to(bdir).as_posix()}), kept as the baseline of the next update.")

    bad = [s for s in STEPS if s[3].startswith("UNEXPECTED")]
    say("\n" + "=" * 72)
    say("FROSTY JOBS NOT ALL DONE: " + ", ".join(s[0] for s in bad) + ". Run hotfix again with the game closed." if bad
        else "DRY RUN: nothing was done." if DRY else "YOU CAN PLAY NOW: the next update has its baseline; Stage 0 is not needed until the game changes again.")
    say("=" * 72)
    for row in summary_table():
        say(row)
    return 1 if bad else 0


# ---------- a new build ----------

def newbuild(a):
    """Open a decided new build: its folder and BUILD.json, the run folder and the update record."""
    old, check, root = Path(a.datamining) / "builds" / a.build, Path(a.check).resolve(), Path(a.datamining).resolve()
    bdir = root / "builds" / a.label
    say(f"New build {a.label} after {a.build}, from {check}" + (" [DRY RUN: nothing is changed]" if DRY else ""))
    check_is_whole(check / "collection")
    printed, exe_hash = check_covers_game(a, old, check)

    say("\n== The build ==")
    if bdir.exists():
        file = bdir / "BUILD.json"
        if not (file.is_file() and installed_client(load_json(file), exe_hash)):
            sys.exit(f"STOP: {bdir} exists and is not a build of the installed game.")
        say(f"{bdir} is already there for this client.")
    else:
        info = load_json(old / "BUILD.json")
        identity = load_json(check / "collection" / "capture-identity.json")
        client = client_entry(a, old.resolve(), check, printed, identity, new_build=True)
        build = {"build": a.label, "label": f"Update {a.label}", "state": "open", "labelSource": a.label_source,
                 "previousBuild": a.build, "previousClient": info["clients"][-1]["label"],
                 "decisionEvidence": f"{check.relative_to(root).as_posix()}/comparison.json",
                 **({"patchNotes": a.patch_notes} if a.patch_notes else {}), "clients": [client]}
        say(json.dumps(build, indent=2, ensure_ascii=False))
        copy_file(runtime_descriptors(a, printed), bdir / client["descriptorsFile"])
        say(("WOULD WRITE: " if DRY else "WRITTEN: ") + str(bdir / "BUILD.json"))
        if not DRY:
            save_build(bdir, build)
    run("record", build_tool(a, "record", a.label))

    say("\n== The run folder and the update record ==")
    run_dir = Path(a.run) if a.run else root / "reports" / "weapon-analyzer-research" / f"{a.date}-update-{a.label.replace('.', '')}"
    if not DRY:
        run_dir.mkdir(parents=True, exist_ok=True)
    if not there("update record", RESEARCH / "docs" / "updates" / f"{a.label}.md"):
        run("update record", py("frosty-update-record.py", "new", "--build", a.label, "--old-build", a.build, "--check", check,
                                "--run", run_dir, "--datamining", a.datamining))
    say("")
    for row in summary_table():
        say(row)
    say(f"\nRun folder: {run_dir}\nKeep the game closed and run")
    say(f"  python scripts/frosty-update-run.py window --build {a.label} --check \"{check}\"")
    return 1 if any(s[3].startswith("UNEXPECTED") for s in STEPS) else 0


def close_previous(a, info):
    """Record and seal the build before this one. Last, because the check folder in it gets the window's steps."""
    previous = info.get("previousBuild")
    file = Path(a.datamining) / "builds" / str(previous) / "BUILD.json"
    if not file.is_file() or load_json(file)["state"] != "open":
        return
    say(f"\n== 9. Record and seal {previous} (no Frosty) ==")
    if run("record previous build", build_tool(a, "record", previous))[0] == 0:
        run("seal previous build", build_tool(a, "seal", previous))


# ---------- capture window of a new build ----------

ATLAS_PAGE = re.compile(r"/AttachmentAtlases/[^/]+_atlas\d+$", re.I)


def export_atlas_pages(a, bdir, catalog):
    """FrostyCmd export-textures of every attachment icon atlas page the catalog lists."""
    target = bdir / "reports" / f"attachment-icon-atlases-{a.date}"
    exe = Path(a.runtime) / "FrostyCmd.exe"
    cmd = [exe, "export-textures", "bf6", a.game, target / "routes.txt", target / "chunks"]
    if DRY:
        say(f"WOULD WRITE: {target / 'routes.txt'} (atlas pages in {catalog})")
        return run("atlas pages", cmd, cwd=exe.parent)
    if target.exists():
        say(f"\n[atlas pages]\nNOT RUN: {target} exists")
        STEPS.append(("atlas pages", None, str(target), "UNEXPECTED: target exists"))
        return None, ""
    pages = sorted(e["path"] for e in load_json(catalog)["assets"] if ATLAS_PAGE.search(e["path"]))
    lock = open(Path(a.datamining) / ".frosty-capture.lock", "a+")
    try:
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        busy = running("FrostyCmd")
        if busy is None or busy:
            raise OSError
    except OSError:
        say("\n[atlas pages]\nNOT RUN: the capture lock is held or a FrostyCmd is running")
        STEPS.append(("atlas pages", None, str(target), "UNEXPECTED: lock held or FrostyCmd running"))
        lock.close()
        return None, ""
    try:
        target.mkdir(parents=True)
        (target / "routes.txt").write_text("\n".join(pages) + "\n", encoding="ascii")
        say(f"WROTE: {target / 'routes.txt'} ({len(pages)} pages)")
        return run("atlas pages", cmd, cwd=exe.parent)
    finally:
        lock.close()


def window(a):
    """Every Frosty job of a new build in one window, then the message that the game can start."""
    bdir = Path(a.datamining) / "builds" / a.build
    capture = bdir / "capture"
    collection = capture / "collection"
    say(f"Capture window for new build {a.build} ({bdir}), date {a.date}" + (" [DRY RUN: nothing is changed]" if DRY else ""))
    if not guard(a) and not DRY:
        sys.exit(f"STOP: guard fails: the installed bf6.exe is not a recorded client of {a.build}. "
                 "Run newbuild first (reference, 'Hotfix or new build').")
    busy = running("bf6", "FrostyCmd")
    if (busy is None or busy) and not DRY:
        sys.exit(f"STOP: {'the process check failed' if busy is None else 'running: ' + ', '.join(busy)}. "
                 "Close the game and any FrostyCmd, then run window again.")

    say("\n== 1. The Stage 1 capture becomes the build's capture ==")
    fresh_catalog = capture / "collection-fresh-cache" / "asset-catalog.json"
    if a.check:
        source = Path(a.check) / "collection"
        check_is_whole(source)
        head = load_json(bdir / "BUILD.json")["clients"][-1].get("frostyArchiveHead")
        taken = load_json(source / "capture-identity.json").get("gameHead")
        if head != taken:
            message = (f"BUILD.json gives the newest client frostyArchiveHead {head}, and {source} was captured at Head "
                       f"{taken}. Set frostyArchiveHead and sdkVersion from its capture-identity.json, or give the right --check.")
            if not DRY:
                sys.exit("STOP: " + message)
            say("WOULD STOP: " + message)
    if a.check:
        adopt_check(source, capture)
    elif not collection.exists():
        sys.exit(f"STOP: {collection} is missing. Give --check <the Stage 1 check folder>.")

    say("\n== 1b. Loaded-cache catalog ==")
    loaded_catalog(a, bdir, capture)

    say("\n== 2. Toolchain ==")
    copy_toolchain(a, capture / "toolchain")

    say("\n== 3. Graph bodies ==")
    graph_bodies(a, bdir, capture, "graph-bodies")

    say("\n== 4. Strings ==")
    strings = capture / "fs_us_loc.strings.tsv"
    job(a, "strings export", strings, strings, lambda: export_strings(a, strings))

    say("\n== 5. Multiplayer copies ==")
    mp_copies(a, bdir, "")

    say("\n== 6. Sight files ==")
    meshes = None
    for build in sorted((p.name for p in bdir.parent.iterdir() if (p / "BUILD.json").is_file() and p.name != a.build),
                        key=lambda n: [int(x) for x in re.findall(r"\d+", n)], reverse=True):
        lists = sorted(p for p in (bdir.parent / build / "reports").glob("sight-files-*/mesh-list.txt")
                       if re.fullmatch(r"sight-files-\d{4}-\d{2}-\d{2}[a-z]?", p.parent.name))
        if lists:
            meshes = lists[-1]
            break
    if meshes is None:
        say("NOT RUN: no earlier build has a sight-files mesh-list.txt.")
        STEPS.append(("sight files", None, "", "UNEXPECTED: no mesh list"))
    else:
        sight_files(a, bdir, meshes)

    say("\n== 7. Attachment icon atlas pages ==")
    pages = bdir / "reports" / f"attachment-icon-atlases-{a.date}"
    job(a, "atlas pages", pages, pages / "chunks" / "export-status.tsv", lambda: export_atlas_pages(
        a, bdir, fresh_catalog if fresh_catalog.is_file() else collection / "asset-catalog.json"))

    # Level grids are in no route list (an export of one can exhaust memory), so they are captured raw here.
    say("\n== 7b. Material grids ==")
    held = sorted((bdir / "reports").glob("material-grids-*/raw-status.jsonl"))
    if not (held and there("material grids", held[-1].parent)):
        routes = (RESEARCH / "scripts" / "update-material-grids.txt").read_text(encoding="utf-8").split()
        made = bdir / "reports" / f"material-grids-{a.date}"
        job(a, "material grids", made, made / "raw-status.jsonl", lambda: run(
            "material grids", py("frosty-capture.py", made.name, *routes, "--build", a.build,
                                 "--datamining", a.datamining, "--game", a.game)))

    bad = [s for s in STEPS if s[3].startswith("UNEXPECTED")]
    say("\n" + "=" * 72)
    if bad:
        say("FROSTY JOBS NOT ALL DONE: " + ", ".join(s[0] for s in bad) + ". Keep the game closed until they are.")
    else:
        say("YOU CAN PLAY NOW: every Frosty job of this update is done. The rest of the run reads saved files.")
    say("=" * 72)

    say("\n== 8. Catalog files, record, verify (no Frosty) ==")
    job(a, "catalog files", capture / "catalog", capture / "catalog" / "ebx_directories.txt", lambda: run(
        "catalog files", py("frosty-catalog-files.py", collection / "asset-catalog.json", capture / "catalog")))
    run("record", build_tool(a, "record", a.build))
    run("verify", build_tool(a, "verify", a.build))
    if a.check:
        save_steps(a.check, "window")
    close_previous(a, load_json(bdir / "BUILD.json"))
    say("\n== Summary ==")
    for row in summary_table():
        say(row)
    say("\nNot done here: the multiplayer atlas pages and the atlas decode (docs/GAME_UPDATE_NEW_CONTENT.md), the missing")
    say("descriptor check (reference, Stage 2 step 1), and compressing the sealed build and verifying it.")
    return 1 if any(s[3].startswith("UNEXPECTED") for s in STEPS) else 0


# ---------- stage 3 inputs and the change lists (no Frosty; the game can run) ----------

SITE = RESEARCH.parent / "BF6 Weapon Analyzer"
CONTROL_PAIR = ("2.1.1.0", "2.1.2.0")   # the saved pair every list control runs on
CONTROL_ROWS = {"controlWeaponDiffRows": 4105, "controlSightRows": 140}


def paths():
    spec = importlib.util.spec_from_file_location("buildpaths", SCRIPTS / "buildpaths.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_folder(a):
    if not a.run:
        sys.exit("Give --run <run folder>.")
    folder = Path(a.run)
    if not DRY:
        folder.mkdir(parents=True, exist_ok=True)
    return folder


def rebuilt_catalog(bp, a, build):
    """Route set of the build's rebuilt-cache catalog (the fresh-cache part when it has one)."""
    capture = bp.build_dir(build, a.datamining) / "capture"
    fresh = capture / "collection-fresh-cache" / "asset-catalog.json"
    doc = load_json(fresh if fresh.is_file() else capture / "collection" / "asset-catalog.json")
    return {e["path"].lower(): (e["path"], e.get("sha1"), e.get("originalBytes")) for e in doc["assets"]}


def write_inputs(a, run_dir):
    """raw-index-old/new.tsv, changed-routes.tsv, new-assets.tsv, removed-assets.txt; returns their counts."""
    bp = paths()
    old = bp.write_index(a.old_build, run_dir / "raw-index-old.tsv", a.datamining)
    new = bp.write_index(a.new_build, run_dir / "raw-index-new.tsv", a.datamining)
    shutil.copyfile(run_dir / "raw-index-new.tsv", run_dir / "raw-index.tsv")   # the name the worker briefs use
    changed = sorted(k for k in old.keys() & new.keys() if old[k][2] != new[k][2])
    with open(run_dir / "changed-routes.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("route\told_path\tnew_path\n")
        for k in changed:
            f.write(f"{new[k][0]}\t{old[k][1]}\t{new[k][1]}\n")
    was, now = rebuilt_catalog(bp, a, a.old_build), rebuilt_catalog(bp, a, a.new_build)
    added, removed = sorted(now[k][0] for k in now.keys() - was.keys()), sorted(was[k][0] for k in was.keys() - now.keys())
    # Changed by the catalog, captured now, and not held by the old build: no old copy to diff against.
    not_held = sorted(now[k][0] for k in now.keys() & was.keys() & new.keys() - old.keys() if now[k][1:] != was[k][1:])
    with open(run_dir / "changed-not-held.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("route\tnew_path\n")
        for route in not_held:
            f.write(f"{route}\t{new[route.lower()][1]}\n")
    with open(run_dir / "new-assets.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("route\tnew_path\n")
        for route in added:
            f.write(f"{route}\t{new.get(route.lower(), ('', 'not captured'))[1]}\n")
    (run_dir / "removed-assets.txt").write_text("\n".join(removed) + "\n", encoding="utf-8", newline="\n")
    counts = {"oldRoutes": len(old), "newRoutes": len(new), "changedRoutes": len(changed),
              "catalogAdded": len(added), "catalogAddedCaptured": sum(r.lower() in new for r in added),
              "catalogRemoved": len(removed), "changedOldCopyNotCaptured": len(not_held)}
    say("Inputs: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
    for folder in bp.folders(a.old_build, a.datamining):
        say(f"  old folder: {folder}")
    for folder in bp.folders(a.new_build, a.datamining):
        say(f"  new folder: {folder}")
    return counts


def write_summary(run_dir, name, title, extra=()):
    lines = [f"# {title}", "", *summary_table(), "", *extra]
    for line in lines:
        say(line)
    if not DRY:
        (run_dir / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        save_steps(run_dir, name.removesuffix("-summary.md"))
        say(f"WRITTEN: {run_dir / name}")


def stage3(a):
    """Shared inputs and the always-run scripts of a new build against the build before it."""
    run_dir = run_folder(a)
    say(f"Stage 3 inputs and always-run scripts: {a.old_build} -> {a.new_build}, run folder {run_dir}"
        + (" [DRY RUN]" if DRY else ""))
    extra = []
    if not DRY:
        counts = write_inputs(a, run_dir)
        extra = ["Inputs: " + ", ".join(f"{k} {v}" for k, v in counts.items())]
    builds = Path(a.datamining) / "builds"
    label = a.new_build.replace(".", "")
    jobs = []
    for build, tag in ((a.new_build, "new"), (a.old_build, "old (control)")):
        name = build.replace(".", "")
        jobs.append((f"multi-package scan {tag}", py("frosty-multi-package-scan.py", "--build", build, "--out",
                                                     run_dir / f"multi-package-{name}.json", isolated=True), (0,)))
        # The bug list describes the old build until the update is read, so there every rule must agree with it.
        jobs.append((f"bug rules {tag}", py("frosty-bug-rules.py", "--build", build, "--out", run_dir / f"bug-rules-{name}.json",
                                            *(["--expect-match"] if build == a.old_build else []), isolated=True), (0,)))
    jobs.append(("visual recoil census", py("frosty-visual-recoil-census.py", "--build", a.new_build, "--out",
                                            run_dir / f"visual-recoil-census-{label}.json", "--compare",
                                            RESEARCH / "reference-data/frosty/visual-recoil-census.json", isolated=True), (0, 1)))
    jobs.append(("vehicle archetypes", py("frosty-vehicle-archetypes.py", "--build", a.new_build, "--out",
                                          run_dir / f"vehicle-archetypes-{label}.json", "--compare",
                                          RESEARCH / "reference-data/frosty/vehicle-archetypes.json", isolated=True), (0, 1)))
    jobs.append(("update extras", py("frosty-update-extras.py", "--old", builds / a.old_build, "--new", builds / a.new_build,
                                     "--out", run_dir / f"update-extras-{label}.md"), (0,)))
    pair = ["--old-build", a.old_build, "--new-build", a.new_build, "--run", run_dir]
    jobs.append(("consistency scans", py("frosty-update-scans.py", *pair), (0,)))
    jobs.append(("game logic", py("frosty-graph-diff.py", *pair), (0,)))
    # Each writes its own file, so they run side by side; check-all starts its own processes and runs alone.
    begun = [start(cmd) for _, cmd, _ in jobs]
    for (step, cmd, expected), started in zip(jobs, begun):
        run(step, cmd, expected=expected, started=started)
    for build, tag in ((a.new_build, "new"), (a.old_build, "old (control)")):
        run(f"check-all {tag}", [sys.executable, SITE / "scripts" / "frosty-check-all.py", "--build", builds / build,
                                 "--research", RESEARCH, "--out", run_dir / f"check-all-{build.replace('.', '')}"], expected=(0, 1))
    write_summary(run_dir, "stage3-summary.md", f"Stage 3 inputs and always-run scripts: {a.old_build} to {a.new_build}",
                  [*extra, "", "Exit 1 from check-all or a --compare script is a result to read, not a failure."])
    return 1 if any(s[3].startswith("UNEXPECTED") for s in STEPS) else 0


def tsv_rows(path, column=None):
    """Data row count of a TSV, or a count per value of one column."""
    rows = [l.rstrip("\n").split("\t") for l in open(path, encoding="utf-8")][1:]
    return dict(sorted(collections.Counter(r[column] for r in rows).items())) if column is not None else len(rows)


def newest_sights(a, build):
    found = sorted(p.parent for p in (Path(a.datamining) / "builds" / build / "reports").glob("sight-files-*/sight-files.tsv")
                   if re.fullmatch(r"sight-files-\d{4}-\d{2}-\d{2}[a-z]?", p.parent.name))
    return found[-1] if found else None


def lists(a):
    """The four change lists of a build pair with their controls, and their counts."""
    bp = paths()
    if a.selftest:
        a.old_build, a.new_build = EXPECTED_PAIR
        os.environ["BF6_CAPTURES_UNTIL"] = EXPECTED_UNTIL
        a.run = tempfile.mkdtemp(prefix="update-lists-selftest-")
        a.expect = str(SCRIPTS / f"update-expected-{a.old_build}-{a.new_build}.json")
    run_dir = run_folder(a)
    controls = run_dir / "controls"
    say(f"Change lists: {a.old_build} -> {a.new_build}, run folder {run_dir}" + (" [DRY RUN]" if DRY else ""))
    counts = {}
    if not DRY:
        controls.mkdir(exist_ok=True)
        counts.update(write_inputs(a, run_dir))   # always written again: a capture may have been added since stage3
        for side, build in zip(("old", "new"), CONTROL_PAIR):
            # 2.1.1.0 has no multiplayer copies, so the control compares campaign copies on both sides
            bp.write_index(build, controls / f"raw-index-{side}.tsv", a.datamining, mp_copies=False)
    pair = ["--old-build", a.old_build, "--new-build", a.new_build]
    control = ["--old-build", CONTROL_PAIR[0], "--new-build", CONTROL_PAIR[1]]
    descriptors = lambda old, new: ["--old-descriptors", bp.descriptors(old, a.datamining),
                                    "--new-descriptors", bp.descriptors(new, a.datamining)]

    read = lambda name: ["--routes-read", run_dir / f"routes-read-{name}.tsv"]
    control_inputs = ["--old-index", controls / "raw-index-old.tsv", "--new-index", controls / "raw-index-new.tsv",
                      *descriptors(*CONTROL_PAIR)]
    old_sights, new_sights = newest_sights(a, a.old_build), newest_sights(a, a.new_build)
    sights = Path(a.datamining) / "builds" / CONTROL_PAIR[1] / "reports"
    # Each command writes its own files and reads only the inputs above, so they run side by side.
    commands = {
        "weapon diff": py("frosty-weapon-semdiff.py", *pair, "--out", run_dir / "sem-changes.tsv", *read("weapon-diff"), isolated=True),
        "weapon diff control": py("frosty-weapon-semdiff.py", "--controls", "2.1.2.0", *control_inputs,
                                  "--out", controls / "sem-control.tsv", isolated=True),
        "equipment lists": py("frosty-equipment-list-diff.py", *pair, "--out", run_dir / "equipment-list-diff.tsv",
                              *read("equipment-lists"), isolated=True),
        "equipment lists control": py("frosty-equipment-list-diff.py", *control, "--out", controls / "equip-control.tsv", isolated=True),
        "registry diff": py("frosty-registry-diff.py", *pair, "--out", run_dir / "registry-diff.tsv", *read("registry-diff")),
        "sight list control": py("frosty-sight-diff.py", "compare", sights / "sight-files-2026-11-18", sights / "sight-files-check-2026-11-18",
                                 *control_inputs, "--out", controls / "sight-control.tsv", isolated=True),
        # Every other changed, added or removed gameplay file gets the same reader, so the ledger can count it
        # as decoded: vehicles, gadgets, soldier and the new weapon files. Its rows are read only when in scope.
        "other gameplay diff": py("frosty-weapon-semdiff.py", *pair, "--prefix", "common/hardware/", "--prefix", "common/gameplay/",
                                  "--include-added", "--out", run_dir / "sem-changes-other.tsv", *read("other-gameplay-diff"), isolated=True),
    }
    if old_sights and new_sights:
        commands["sight list"] = py("frosty-sight-diff.py", "compare", old_sights, new_sights,
                                    "--old-index", run_dir / "raw-index-old.tsv", "--new-index", run_dir / "raw-index-new.tsv",
                                    *descriptors(a.old_build, a.new_build), "--out", run_dir / "sight-changes.tsv",
                                    *read("sight-list"), isolated=True)
    begun = {step: start(commands[step]) for step in sorted(commands, key=lambda s: s != "other gameplay diff")}   # the longest first
    finish = lambda step: run(step, commands[step], started=begun[step])

    finish("weapon diff")
    finish("weapon diff control")
    finish("equipment lists")
    code, text = finish("equipment lists control")
    if code == 0 and not re.search(r"M27IAR\tremoved\t\S*BallisticTip", text):
        STEPS[-1] = (*STEPS[-1][:3], "UNEXPECTED: the control's removed M27IAR Ballistic Tip row is missing")
    finish("registry diff")
    if "sight list" in commands:
        finish("sight list")
    else:
        say("\n[sight list]\nNOT RUN: a build has no reports\\sight-files-<date> folder")
        STEPS.append(("sight list", None, "", "UNEXPECTED: no sight-files folder"))
    finish("sight list control")
    finish("other gameplay diff")
    # The four lists sorted: new content one line per item, explained rows settled, the rest grouped in to-read.md.
    assign = py("frosty-update-assign.py", "--run", run_dir, *pair, "--datamining", a.datamining)
    build_rules = RESEARCH / "docs" / "updates" / f"{a.new_build}-assign-rules.json"
    if build_rules.is_file():
        assign += ["--build-rules", str(build_rules)]
    code, text = run("change lists sorted", assign)
    if code == 0 and not DRY:
        counts["changeListsSorted"] = json.loads([l for l in text.splitlines() if l.startswith("{")][-1])
    ledger = py("frosty-update-ledger.py", "--run", run_dir)
    acks = RESEARCH / "docs" / "updates" / f"{a.new_build}-route-acks.json"
    if acks.is_file():
        ledger += ["--acks", str(acks)]
    run("route ledger", ledger, expected=(0, 1))

    extra = []
    if not DRY:
        ledger_counts = run_dir / "route-ledger-counts.json"
        if ledger_counts.is_file():
            counts["routeLedger"] = load_json(ledger_counts)
        for key, name, column in (("weaponDiffRows", "sem-changes.tsv", None), ("weaponDiffKinds", "sem-changes.tsv", 4),
                                  ("otherGameplayDiffRows", "sem-changes-other.tsv", None),
                                  ("equipmentListRows", "equipment-list-diff.tsv", None),
                                  ("equipmentListChanges", "equipment-list-diff.tsv", 1),
                                  ("registryRows", "registry-diff.tsv", None), ("registryChanges", "registry-diff.tsv", 1),
                                  ("sightRows", "sight-changes.tsv", None),
                                  ("controlWeaponDiffRows", "controls/sem-control.tsv", None),
                                  ("controlSightRows", "controls/sight-control.tsv", None)):
            if (run_dir / name).is_file():
                counts[key] = tsv_rows(run_dir / name, column)
        (run_dir / "lists-counts.json").write_text(json.dumps(counts, indent=1) + "\n", encoding="utf-8")
        # The controls run on a sealed pair, so their row counts never move: checked on every run.
        for key, want in CONTROL_ROWS.items():
            if counts.get(key) != want:
                STEPS.append((f"control count {key}", None, "", f"UNEXPECTED: {counts.get(key)} rows, {want} expected"))
        extra = ["Counts (lists-counts.json):", "", "```json", json.dumps(counts, indent=1), "```"]
        if a.expect:
            expected = load_json(a.expect)
            wrong = {k: (v, counts.get(k)) for k, v in expected.items() if counts.get(k) != v}
            extra += ["", f"Expected counts ({a.expect}): " + ("all equal" if not wrong else "DIFFERENT")]
            extra += [f"  {k}: expected {v[0]}, got {v[1]}" for k, v in wrong.items()]
            STEPS.append(("expected counts", None, a.expect, "UNEXPECTED: counts differ" if wrong else ""))
    write_summary(run_dir, "lists-summary.md", f"Change lists: {a.old_build} to {a.new_build}", extra)
    bad = any(s[3].startswith("UNEXPECTED") for s in STEPS)
    if a.selftest:
        say("\nSELF-TEST " + ("FAILED" if bad else "PASSED") + f" (outputs in {run_dir})")
    return 1 if bad else 0


EXPECTED_PAIR = ("2.1.2.5", "2.1.3.0")
EXPECTED_UNTIL = "2026-12-08"   # the day the expected counts were taken; later captures of 2.1.3.0 are left out


def main():
    global DRY
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--datamining", default=argparse.SUPPRESS)
    common.add_argument("--game", default=argparse.SUPPRESS)
    common.add_argument("--runtime", default=argparse.SUPPRESS)
    common.add_argument("--date", default=argparse.SUPPRESS, help="yyyy-mm-dd (default today)")
    common.add_argument("--build", default=argparse.SUPPRESS, help="default: the open build")
    common.add_argument("--dry-run", action="store_true", default=argparse.SUPPRESS)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, parents=[common])
    sub = ap.add_subparsers(dest="command", required=True)
    s0 = sub.add_parser("stage0", parents=[common])
    s0.add_argument("--force", action="store_true", help="run even when the need check says Stage 0 is not needed")
    s0.add_argument("--sights", action="store_true", help="run the sight-files export whatever its condition says")
    s0.add_argument("--client", help="client id in the folder name pre-update-<client>-<date> "
                                     "(default: the installed client's frostyArchiveHead)")
    s1 = sub.add_parser("stage1", parents=[common])
    s1.add_argument("--name", default="client-new", help="check folder is reports\\<name>-check-<date>")
    s1.add_argument("--previous-label", help="label in the renamed cache file name (default: the open build name)")
    s1.add_argument("--old-extra", action="append", default=[], help="extra baseline capture folder for the hotfix check")
    s1.add_argument("--new-extra", action="append", default=[], help="extra new capture folder for the hotfix check")
    h = sub.add_parser("hotfix", parents=[common])
    h.add_argument("--check", required=True, help="the Stage 1 check folder")
    h.add_argument("--label", help="the client's label, e.g. 2.1.3.1")
    h.add_argument("--label-source", help="where the label comes from")
    h.add_argument("--why", help="what the changed files are, and why this is a hotfix")
    h.add_argument("--patch-notes", help="what EA said about it, or that nothing was said")
    n = sub.add_parser("newbuild", parents=[common])
    n.add_argument("--check", required=True, help="the Stage 1 check folder")
    n.add_argument("--label", required=True, help="the new build, e.g. 2.2.1.0")
    n.add_argument("--label-source", required=True, help="where the label comes from, and the release date")
    n.add_argument("--why", required=True, help="why this is a new build")
    n.add_argument("--patch-notes", help="address of the patch notes")
    n.add_argument("--run", help="run folder (default reports\\weapon-analyzer-research\\<date>-update-<label>)")
    w = sub.add_parser("window", parents=[common])
    w.add_argument("--check", help="the Stage 1 check folder whose collection becomes capture/collection")
    for name in ("stage3", "lists"):
        part = sub.add_parser(name, parents=[common])
        part.add_argument("--old-build")
        part.add_argument("--new-build")
        part.add_argument("--run", help="run folder the outputs are written to")
    part.add_argument("--expect", help="JSON of expected counts; a difference is reported and fails the command")
    part.add_argument("--selftest", action="store_true",
                      help="run the saved pair into a temporary folder and compare with its stored counts")
    a = ap.parse_args()
    a.datamining = getattr(a, "datamining", DM)
    a.game = getattr(a, "game", GAME)
    a.runtime = getattr(a, "runtime", str(Path(a.datamining) / RUNTIME))
    a.date = getattr(a, "date", datetime.date.today().isoformat())
    DRY = getattr(a, "dry_run", False)
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.date):
        sys.exit("--date must be yyyy-mm-dd")
    if a.command in ("stage3", "lists"):
        if not getattr(a, "selftest", False) and not (a.old_build and a.new_build):
            sys.exit("Give --old-build and --new-build.")
        sys.exit({"stage3": stage3, "lists": lists}[a.command](a))
    if a.command == "newbuild":
        builds, check = (Path(a.datamining) / "builds").resolve(), Path(a.check).resolve()
        if builds not in check.parents or not re.fullmatch(r"\d+(\.\d+){3}", a.label):
            sys.exit(f"STOP: --check must be a folder in a build under {builds}, and --label a version such as 2.2.1.0.")
        a.build = check.relative_to(builds).parts[0]   # a second run finds two open builds
    a.build = getattr(a, "build", None) or open_build(a)
    if not (Path(a.datamining) / "builds" / a.build / "BUILD.json").is_file():
        sys.exit(f"STOP: no BUILD.json for build {a.build} under {a.datamining}")
    sys.exit({"stage0": stage0, "stage1": stage1, "hotfix": hotfix, "newbuild": newbuild, "window": window}[a.command](a))


if __name__ == "__main__":
    main()
