r"""The one way to read a build: which capture folders it has, in which order, and its other files.

  python scripts/buildpaths.py folders <build>            print the capture folders in reading order
  python scripts/buildpaths.py index <build> <out.tsv>    write <route><TAB><.ebx path><TAB><sha256>

Import it (scripts\ is on the path of a script run from there): buildpaths.folders("2.1.3.0").

Reading order, a later folder winning on a route:
  1. capture\collection, then capture\collection-fresh-cache;
  2. capture\pre-update-<client>-<date>\collection with its collection-fresh-cache, and every
     reports\<name> and reports\<name>\collection that holds a raw-status.jsonl, together by the
     date in the name, then by name;
  3. reports\mp-copies-*, last, so no campaign copy replaces a multiplayer copy.
A folder is read only if its capture-identity.json names the archive Head of the build's newest
client (BUILD.json): the build is read as it last was. That leaves out the folders of an earlier
hotfix client and the Stage 1 check capture, which is taken on the next build's client. mp-copies folders
have no identity file: in a build with an earlier client, one dated before the newest client's first
capture is left out. A newest client with no frostyArchiveHead is an error, not an empty build.
BF6_CAPTURES_UNTIL=<yyyy-mm-dd> in the environment leaves out pre-update and reports folders dated later: a replay of a
saved build pair then reads the captures it read the first time, whatever was captured since.
"""
import json, os, re, sys
from pathlib import Path

DATAMINING = Path(r"C:\Users\royal\Documents\BF6 Datamining")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}[a-z]?")


def _until(path):
    """False for a folder dated after BF6_CAPTURES_UNTIL."""
    until, date = os.environ.get("BF6_CAPTURES_UNTIL"), _DATE.search(path.name)
    return not until or not date or date[0][:10] <= until


def _json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def build_dir(build, datamining=DATAMINING):
    """Accepts a build label or the path of a build folder."""
    path = Path(build)
    return path if (path / "BUILD.json").is_file() else Path(datamining) / "builds" / str(build)


def open_build(datamining=DATAMINING):
    """The label of the one open build: the default for anything that captures or reads "the current build"."""
    opened = [p.parent.name for p in sorted((Path(datamining) / "builds").glob("*/BUILD.json")) if _json(p).get("state") == "open"]
    if len(opened) != 1:
        sys.exit(f"STOP: {len(opened)} open builds {opened}; name the build.")
    return opened[0]


def folders(build, datamining=DATAMINING):
    """Capture folders (each holds raw-status.jsonl and a raw folder) in reading order."""
    bdir = build_dir(build, datamining)
    heads = [c.get("frostyArchiveHead") for c in _json(bdir / "BUILD.json")["clients"]]
    if not heads[-1]:
        sys.exit(f"STOP: the newest client in {bdir / 'BUILD.json'} has no frostyArchiveHead, so its capture folders "
                 "cannot be told from an earlier client's. Set it from the capture's capture-identity.json (gameHead).")
    found, copies = [], []
    # (group, pattern, the folder's name is its parent's, fresh-cache part)
    for group, pattern, nested, fresh in ((0, "capture/collection", False, 0), (1, "capture/collection-fresh-cache", False, 0),
                                          (2, "capture/pre-update-*/collection", True, 0),
                                          (2, "capture/pre-update-*/collection-fresh-cache", True, 1),
                                          (3, "reports/*", False, 0), (3, "reports/*/collection", True, 0)):
        for folder in bdir.glob(pattern):
            if not (folder / "raw-status.jsonl").is_file():
                continue
            if group >= 2 and not _until(folder.parent if nested else folder):
                continue
            name = folder.parent.name if nested else folder.name
            if group == 3 and name.startswith("mp-copies-"):
                copies.append((name, folder))
                continue
            identity = folder / "capture-identity.json"
            head = _json(identity).get("gameHead") if identity.is_file() else None
            if head != heads[-1]:   # an older client's files would read as changes that never happened
                continue
            date = _DATE.search(name)
            # pre-update captures and later captures of one client share one date order
            found.append(((heads.index(head), min(group, 2), date[0] if date else "", name, fresh), folder))
    if not found:
        sys.exit(f"STOP: no capture folder of {bdir} was taken at the newest client's Head {heads[-1]}.")
    # Multiplayer copies carry no identity file. In a build with an earlier client, a copies folder dated
    # before the newest client's first dated capture belongs to that earlier client and is left out.
    first = min((key[2] for key, _ in found if key[2]), default="")
    for name, folder in copies:
        date = _DATE.search(name)
        if len(heads) > 1 and date and first and date[0] < first:
            continue
        found.append(((len(heads), 4, "", name, 0), folder))
    return [folder for _, folder in sorted(found, key=lambda item: item[0])]


def raw_roots(build, datamining=DATAMINING):
    return [f / "raw" for f in folders(build, datamining) if (f / "raw").is_dir()]


def catalogs(build, datamining=DATAMINING):
    """Catalog files in the order frosty-check-all.py reads them: the renamed-asset catalogs of the
    multiplayer copies first (they decide the GUIDs they list), then the capture's."""
    bdir = build_dir(build, datamining)
    return [*[p for p in sorted((bdir / "reports").glob("mp-*/asset-catalog.json")) if _until(p.parent)],
            *[p for p in (bdir / "capture/collection/asset-catalog.json",
                          bdir / "capture/collection-fresh-cache/asset-catalog.json") if p.is_file()]]


def descriptors(build, datamining=DATAMINING):
    """The SharedTypeDescriptors file of the build's newest client."""
    bdir = build_dir(build, datamining)
    return bdir / _json(bdir / "BUILD.json")["clients"][-1]["descriptorsFile"]


def strings(build, datamining=DATAMINING):
    return build_dir(build, datamining) / "capture" / "fs_us_loc.strings.tsv"


def index(build, datamining=DATAMINING, mp_copies=True):
    """{lower-case route: (route as stored, absolute .ebx path, sha256)} over folders(), later winning.

    mp_copies=False leaves the multiplayer copies out: needed when the other build of a comparison
    has none (2.1.1.0 and earlier), or campaign copies are compared with multiplayer ones."""
    held = {}
    for folder in folders(build, datamining):
        if not mp_copies and folder.name.startswith("mp-copies-"):
            continue
        for line in open(folder / "raw-status.jsonl", encoding="utf-8-sig"):
            row = json.loads(line)
            if row["status"] != "success":
                continue
            path = Path(row["file"])
            held[row["path"].lower()] = (row["path"], str(path if path.is_absolute() else folder / path), row["sha256"])
    return held


def write_index(build, out, datamining=DATAMINING, mp_copies=True):
    held = index(build, datamining, mp_copies)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for route, path, sha in sorted(held.values()):
            f.write(f"{route}\t{path.replace(chr(92), '/')}\t{sha}\n")
    return held


def expand(argv, shape, datamining=DATAMINING):
    """Rewrite --build <b>, or --old-build <a> --new-build <b>, into the arguments a script already takes.

    Shapes: "index" (--old-index/--new-index/--old-descriptors/--new-descriptors, the indexes written to
    a temporary folder), "folders" (positional old and new collection, --old-extra/--new-extra,
    descriptors), "raws" (--raw per folder, --descriptors), "raws+catalogs" (and --catalog per file),
    "collection-raw" (positional capture/collection/raw), "capture-dir" (--capture-dir, --descriptors).
    argv without those options is returned unchanged.
    """
    argv, given = list(argv), {}
    for option in ("--build", "--old-build", "--new-build"):
        if option in argv:
            at = argv.index(option)
            given[option] = argv[at + 1]
            del argv[at:at + 2]
    if not given:
        return argv
    pair = {"--old-build", "--new-build"} if shape in ("index", "folders") else {"--build"}
    if set(given) != pair:
        sys.exit("Give " + " and ".join(sorted(pair)) + ".")
    if shape == "index":
        import atexit, shutil, tempfile
        tmp = Path(tempfile.mkdtemp(prefix="buildpaths-"))
        atexit.register(shutil.rmtree, tmp, ignore_errors=True)
        for side in ("old", "new"):
            write_index(given[f"--{side}-build"], tmp / f"{side}.tsv", datamining)
            argv += [f"--{side}-index", str(tmp / f"{side}.tsv"),
                     f"--{side}-descriptors", str(descriptors(given[f"--{side}-build"], datamining))]
    elif shape == "folders":
        first = []
        for side in ("old", "new"):
            held = folders(given[f"--{side}-build"], datamining)
            first.append(str(held[0]))
            argv += [f"--{side}-descriptors", str(descriptors(given[f"--{side}-build"], datamining))]
            for folder in held[1:]:
                argv += [f"--{side}-extra", str(folder)]
        argv = first + argv
    elif shape in ("raws", "raws+catalogs"):
        build = given["--build"]
        for root in raw_roots(build, datamining):
            argv += ["--raw", str(root)]
        argv += ["--descriptors", str(descriptors(build, datamining))]
        if shape == "raws+catalogs":
            for catalog in catalogs(build, datamining):
                argv += ["--catalog", str(catalog)]
    elif shape == "collection-raw":
        argv = [str(build_dir(given["--build"], datamining) / "capture" / "collection" / "raw")] + argv
    elif shape == "capture-dir":
        build = given["--build"]
        argv += ["--capture-dir", str(build_dir(build, datamining) / "capture" / "collection"),
                 "--descriptors", str(descriptors(build, datamining))]
    else:
        raise ValueError(shape)
    return argv


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "folders":
        print(*folders(sys.argv[2]), sep="\n")
    elif len(sys.argv) == 4 and sys.argv[1] == "index":
        print(f"{len(write_index(sys.argv[2], sys.argv[3]))} routes -> {sys.argv[3]}")
    else:
        sys.exit(__doc__)
