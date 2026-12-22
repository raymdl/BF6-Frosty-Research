#!/usr/bin/env python3
r"""Compare the game logic of two builds: every expression graph whose file changed.

  python scripts/frosty-graph-diff.py --old-build <old> --new-build <new> --run <run folder>
  python scripts/frosty-graph-diff.py --selftest

An expression graph is compiled game logic (spotting, health regeneration, traits, movement). Most of them
are re-baked in every update without a change, so their bytes prove nothing. This reads each graph as a list
of operations with the names of its inputs, imports and motion-machine variables, and compares those.
frosty-update-run.py stage3 runs it; it needs no Frosty. Sources: scripts/update-graph-sources.txt; their
bodies are the build's graph-bodies captures. How a body is laid out: docs/frosty/TOOLS.md, L4057.

Writes <run folder>\graph-diff.md (the graphs to read), graph-diff.json and, for each graph to read, both
listings under graph-diff\. Classes:
  same file     the source file is byte-equal in both builds, so its body is too
  same logic    the listings hold the same operations, values, inputs, imports and variables
  CHANGED       an operation, a value, an input, an import, a variable or a switch differs
  NOT READ      a body is missing, or the reader does not know its layout and the bodies differ
  new, gone     the source is in one build only
  in neither capture   nothing to compare; the list of sources is wider than the captures
--selftest runs the saved pair 2.1.2.5 to 2.1.3.0 and requires that update's changed graphs.
"""
import argparse
import collections
import concurrent.futures
import difflib
import hashlib
import importlib.util
import json
import os
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Function hashes named so far; "?" marks a name inferred from use.
FN = {0xEABFEC6F: "OR?", 0x8EB2196D: "AND?", 0x1B74206C: "NOT", 0xB2BDFDBC: "EQ", 0x30364D4D: "MUL", 0xAC642718: "CLAMP", 0x10E7EF91: "GetTweak",
      0x59F02977: "GetChanBool", 0x9556F0BF: "GetPerTeamBool", 0x9FEC1DB9: "GetPerTeamFloat", 0x17B8026A: "EnumEQ", 0x02C66B00: "QueryAffector",
      0x02DD315A: "GT", 0xF3918EE3: "LT", 0xCE900AFC: "ADD", 0x4A80CF2B: "DIV", 0x01106F97: "POW", 0x445F06CE: "IMUL", 0xE881624E: "IADD", 0x8E3F8BBF: "I2F",
      0x329770B8: "ApplyAffector", 0xC6485A8B: "GetKillSwitch", 0x14B3E15E: "ICLAMP", 0x8AEFC858: "MakeTable", 0xE68F1C89: "TableAt", 0x3EE9CB97: "SIN?", 0xCB74BBB0: "TAN?", 0x437BEC49: "SQRT?",
      0x7BEC9F8F: "SUB?", 0xE6117A11: "FLT?", 0x3042C4BD: "FGE?", 0xC58D8EA6: "DT?", 0x9AB86669: "MIN?", 0x0530F8A8: "MAX?",
      0xB569D9F2: "HasUpgrade?", 0x73AB0305: "VLEN?", 0xD8353A9B: "VSCALE?",
      0xC07CD1F5: "FNE?", 0x16F0B3AA: "FEQ?", 0x7072F0CC: "INE?", 0xC22C64F8: "IGT?", 0xBB9ECB3E: "IGE?", 0xF78BC893: "ILE?", 0xA46EA4FE: "ISUB?"}
# Motion-machine variable access: function hash -> (name, variable class)
VARIABLE = {0x63E71248: ("GetBool", "6b1a540c"), 0x16D34E05: ("SetBool", "6b1a540c"), 0xF4311C3D: ("GetFloat", "77e7467b"),
            0x371C27B1: ("SetFloat", "77e7467b"), 0x9FC488C4: ("GetEnum", "a83e3e31")}
VARIABLE_CLASSES = ("Class_6b1a540c", "Class_77e7467b", "Class_a83e3e31", "Class_1614950b", "Class_6c4301da")
FIXED = {0x21: 20, 0x22: 20, 0x24: 24, 0x25: 24, 0x27: 12, 0x2D: 4, 0x2F: 20, 0x34: 24, 0x32: 24, 0x2E: 16, 0x39: 36, 0x1B: 44, 0x3E: 40, 0x3D: 36}
MOTION_MACHINE = "common/gameplay/soldier/soldiermotionmachine"
GRAPH = "Class_25c12137"


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ================================================================ one body
class Body:
    """A SerializedExpressionNodeGraph resource: a data block, code words and a table of call sites."""

    def __init__(self, raw, variables):
        self.b, self.variables = raw, variables
        u = self.u
        self.size, table, calls = 4 * u(44), u(56), u(60) & 0xFFFF
        self.base, best = None, 0.0
        for c in range(64, len(raw) - self.size, 4):   # the code starts where every call site lands on a call
            r = c + self.size + 8 * table
            if r + 8 * calls > len(raw) or not calls:
                break
            offs = [u(r + 8 * i + 4) for i in range(calls)]
            if all(o < self.size and o % 4 == 0 for o in offs) and len(set(offs)) == len(offs) and u(r):
                score = sum(raw[c + o] <= 0x10 and (u(c + o) >> 8) == o + 20 + 8 * raw[c + o] for o in offs) / len(offs)
                if score > best:
                    self.base, rel, best = c, r, score
        if self.base is None:
            raise ValueError("layout not found")
        self.D = self.base - u(36)
        self.calls = {u(rel + 8 * i + 4): u(rel + 8 * i) for i in range(calls)}
        self.imports, self.kinds = {}, {}

    def u(self, o):
        return struct.unpack_from("<I", self.b, o)[0]

    def operand(self, kind, val):
        if kind == 0:
            if val in self.imports:
                return self.imports[val]
            at = val + self.D
            if 0 <= at <= len(self.b) - 4:
                return "d%x{%.6g|%d}" % (val, struct.unpack_from("<f", self.b, at)[0], struct.unpack_from("<i", self.b, at)[0])
            return "d%x" % val
        if kind >= 3 and kind in self.kinds:
            return "ARG:" + self.kinds[kind]
        return {2: "t", 4: "arg", 1: "s"}.get(kind, "k%d:" % kind) + "%x" % val

    def variable(self, key, cls):
        scope, idx = key >> 24, key & 0xFFFFFF
        d = self.variables.get((cls, scope), {})
        return d.get(idx if cls == "6b1a540c" or not d else min(d) + idx, "?%d.%d" % (scope, idx))

    def bind(self, inputs):
        """Names of the input kinds, from the op 0x2e words that open the code."""
        for o in range(0, self.size, 4):
            w = self.u(self.base + o)
            if w & 0xFF == 0x2E and (w >> 8) == o + 16:
                self.kinds[self.u(self.base + o + 12)] = inputs.get(self.u(self.base + o + 8), "frame%x" % self.u(self.base + o + 8))

    def listing(self):
        o, out, hi = 0, [], self.size
        W = lambda i: self.u(self.base + o + 4 * i)
        two = lambda i: self.operand(W(i), W(i + 1))
        while o < hi:
            w = W(0)
            op, to = w & 0xFF, w >> 8
            if o in self.calls and op <= 0x10:
                n, h = op + 1, self.calls[o]
                size = 12 + 8 * n
                ops = [(W(3 + 2 * i), W(4 + 2 * i)) for i in range(n)]
                if h in VARIABLE and n == 3 and ops[1][0] == 0 and 0 <= ops[1][1] + self.D <= len(self.b) - 4:
                    name, cls = VARIABLE[h]
                    line = "%s[%s] %s %s" % (name, self.variable(self.u(ops[1][1] + self.D), cls), "<-" if name[0] == "S" else "->", self.operand(*ops[2]))
                else:
                    line = "%s(%s) -> %s" % (FN.get(h, "%08x" % h), ", ".join(self.operand(*x) for x in ops[:-1]), self.operand(*ops[-1]))
            elif op == 0x3B:
                size, line = 36, "SELECT %s ? %s : %s -> %s" % (two(1), two(3), two(5), two(7))
            elif op in (0x20, 0x1E):
                size, line = 20, "MOV%s %s -> %s" % ("B" if op == 0x1E else "", two(1), two(3))
            elif op == 0x26:
                size, line = 16, "IFNOT %s GOTO %x" % (two(1), W(3))
                to = o + size
            elif op == 0x28 and W(3) <= 64 and o + 16 + 8 * W(3) <= hi:
                n = W(3)
                size = 16 + 8 * n
                line = "SWITCH %s : %s" % (two(1), ", ".join("%d->%x" % (W(4 + i), W(4 + n + i)) for i in range(n)))
            elif op == 0x23 and W(3) <= 64 and W(4 + 2 * W(3)) <= 64:
                n = W(3)
                m = W(4 + 2 * n)
                size = 24 + 8 * n + 8 * m
                line = "CALLX(%s) -> (%s)" % (", ".join(two(4 + 2 * i) for i in range(n)), ", ".join(two(5 + 2 * n + 2 * i) for i in range(m)))
            else:
                size = FIXED.get(op) or (to - o if o < to <= hi and to - o <= 400 else 4)
                line = "op%02x %s" % (op, " ".join("%x" % W(i) for i in range(1, size // 4)))
            out.append("%5x  %s%s" % (o, line, "" if to == o + size else " (goto %x)" % to))
            o += size
        return out


# ================================================================ one build
def name_hash(s):
    h = 5381
    for c in s.encode():
        h = ((h * 33) ^ c) & 0xFFFFFFFF
    return h


def read(build, routes, datamining):
    """{route: [{id, bodySha, header, listing or error}]} of the given graph sources, and the variable table."""
    paths = module("buildpaths", HERE / "buildpaths.py")
    rules = module("bug_rules", HERE / "frosty-bug-rules.py")
    bdir = paths.build_dir(build, datamining)
    rules.setup(bdir / "capture" / "collection" / "raw")
    rules.load_readers()
    rawlib = rules.rawlib
    variables = collections.defaultdict(dict)
    for o in rawlib.load(MOTION_MACHINE)[0]:
        if o["$class"] in VARIABLE_CLASSES:
            slot = o.get("Field_dfd68748")
            slot = (o.get("Field_de6f63b3") or {}).get("Field_dfd68748") if slot is None else slot
            variables[o["$class"][6:], slot][o.get("Field_91058a7f")] = o.get("Field_0c59fa06")
    bodies = {p.stem.lower(): p for part in ("capture", "reports") for p in sorted((bdir / part).glob("**/resources/*.res" if part == "capture" else "*/resources/*.res"))}
    named = {}

    def instance(route, guid):
        if route.lower() not in rawlib.held:
            return None
        if route not in named:
            named[route] = {}
            for g, o in rawlib.load(route)[1].items():
                named[route][g] = next((v for k, v in o.items() if k.startswith("Field_") and isinstance(v, str) and v and len(v) < 90), o["$class"])
        return named[route].get(guid)
    out = {}
    for route in routes:
        out[route] = []
        objs = rawlib.load(route)[0]
        names = {name_hash(o["Field_0c59fa06"]): o["Field_0c59fa06"] for o in objs if isinstance(o.get("Field_0c59fa06"), str)}
        for o in (o for o in objs if o["$class"] == GRAPH):
            rid = (o["Field_aa4fa860"] or {}).get("$resourceRef")
            if not rid:
                continue
            found = {"id": rid}
            out[route].append(found)
            path = bodies.get(rid.lower())
            if not path:
                found["error"] = "body not captured"
                continue
            raw = path.read_bytes()
            found["bodySha"] = hashlib.sha256(raw).hexdigest()
            ports = lambda field: {e["Field_ebfee2ee"]["Field_4ff541e4"]: names.get(e["Field_360b6c38"], "h%08x" % e["Field_360b6c38"]) for e in o.get(field, [])}
            inputs, outputs, imports = ports("Field_3bb8b649"), ports("Field_24f0f98e"), {}
            for e in o.get("Field_a2734e52", []):
                i = rawlib.imp(e["Field_8cf424e7"])
                if i:
                    where = i[0] or e["Field_8cf424e7"]["$import"]["fileGuid"]
                    label = where.rsplit("/", 1)[-1] + ":" + (instance(where, i[1]) or i[1][:8]).rsplit("/", 1)[-1]
                else:
                    label = json.dumps(e["Field_8cf424e7"])[:40]
                imports[e["Field_fc636c1f"]["Field_4ff541e4"]] = "IN:%s" % label
            found["header"] = [sorted(inputs.values()), sorted(outputs.values()), sorted(imports.values())]
            try:
                body = Body(raw, variables)
                body.imports = imports
                body.bind(inputs)
                found["listing"] = body.listing()
            except (ValueError, struct.error, IndexError) as e:
                found["error"] = f"not readable ({e})"
    return {"graphs": out, "variables": [[c, s, i, n] for (c, s), d in variables.items() for i, n in d.items()]}


# ================================================================ comparing two listings
LOWERED = ("AND?", "OR?", "NOT", "EQ")   # the compiler turns these into jumps and back between bakes
CONSTANT = re.compile(r"\bd([0-9a-f]+)\{[^|}]*\|(-?\d+)\}")


def fingerprint(graph):
    """What a graph does, without the order, offsets and temporaries a re-bake moves."""
    calls, consts, variables, imports = (collections.Counter() for _ in range(4))
    switches = []
    for line in graph["listing"]:
        body = re.sub(r"^\s*[0-9a-f]+  ", "", line)
        imports.update(re.findall(r"IN:[^\s,()]+", body))
        var = re.match(r"((?:Get|Set)(?:Bool|Float|Enum))\[([^\]]+)\]", body)
        if var:   # a variable of another machine has no name here; only how many are read is compared
            variables[var[1] + (" unnamed" if var[2].startswith("?") else ":" + var[2])] += 1
        call = re.match(r"([A-Za-z0-9_?]+)\(", body)
        name = call[1] if call else body.split(" ")[0]
        if name in LOWERED or body.startswith(("MOVB", "IFNOT", "op")):
            continue
        if name == "SWITCH":
            switches.append(len(re.findall(r"\d+->", body)))
            continue
        if call or name == "SELECT":
            calls[name] += 1
        for offset, value in CONSTANT.findall(body):
            if int(offset, 16) % 4 == 0:   # an unaligned read is a packed word, not a value
                consts[int(value)] += 1
    return {"header": graph["header"][:2] + [len(graph["header"][2])], "operations": calls, "imports": imports, "variables": variables,
            "constants": set(consts), "switches": sorted(switches)}


def as_float(v):
    return struct.unpack("<f", struct.pack("<i", v))[0]


def is_float(v):
    x = as_float(v)
    return x == x and 1e-6 < abs(x) < 1e7


def same_key(a, b, tables):
    """Two constants that are not values: ids packed in a word, or keys that name one variable in each build."""
    if is_float(a) or is_float(b):
        return False
    def shown(v, table):
        u = v & 0xFFFFFFFF
        return {d[j] for d in table.values() for idx in (u & 0xFFFF, u & 0xFFFFFF) for j in (idx, min(d) + idx) if j in d}
    return shown(a, tables[0]) & shown(b, tables[1]) or min(a & 0xFFFFFFFF, b & 0xFFFFFFFF) >= 0x10000


def differences(old, new, tables):
    a, b = fingerprint(old), fingerprint(new)
    out = []
    if a["header"] != b["header"]:
        out.append(f"inputs, outputs, import count: {a['header']} -> {b['header']}")
    for part in ("operations", "imports", "variables"):
        delta = {k: b[part][k] - a[part][k] for k in sorted(a[part].keys() | b[part].keys()) if a[part][k] != b[part][k]}
        if delta:
            out.append(f"{part}: " + ", ".join(f"{k} {v:+d}" for k, v in delta.items()))
    gone, came = sorted(a["constants"] - b["constants"]), sorted(b["constants"] - a["constants"])
    if (gone or came) and not (len(gone) == len(came) and all(same_key(x, y, tables) for x, y in zip(gone, came))):
        show = lambda vs: [float("%.6g" % as_float(v)) if is_float(v) else v for v in vs]
        out.append(f"constants: gone {show(gone)}, came {show(came)}")
    grown = len(a["switches"]) == len(b["switches"]) and all(y - x in (0, 1) for x, y in zip(a["switches"], b["switches"]))
    if a["switches"] != b["switches"] and not grown:   # one more case in a switch is a new enum entry, not logic
        out.append(f"switch sizes: {a['switches']} -> {b['switches']}")
    return out


def compare(old_build, new_build, datamining, run):
    paths = module("buildpaths", HERE / "buildpaths.py")
    sources = [l.strip() for l in open(HERE / "update-graph-sources.txt", encoding="utf-8-sig") if l.strip()]
    held = [paths.index(b, datamining) for b in (old_build, new_build)]
    classes, evidence = {}, {}
    to_read = [[], []]
    for route in sources:
        was, now = (h.get(route.lower()) for h in held)
        if not was or not now:
            classes[route] = "gone" if was else "new" if now else "in neither capture"
        elif was[2] == now[2]:
            classes[route] = "same file"
        else:
            to_read[0].append(route)
            to_read[1].append(route)
    with tempfile.TemporaryDirectory() as tmp, concurrent.futures.ThreadPoolExecutor(2) as pool:
        jobs = []
        for side, build in enumerate((old_build, new_build)):
            (Path(tmp) / f"{side}.txt").write_text("\n".join(to_read[side]), encoding="utf-8")
            jobs.append(pool.submit(subprocess.run, [sys.executable, str(HERE / Path(__file__).name), "--datamining", datamining, "--read", build,
                                                     str(Path(tmp) / f"{side}.txt"), str(Path(tmp) / f"{side}.json")], capture_output=True, text=True))
        for job in jobs:
            if job.result().returncode:
                sys.exit(f"STOP: a build was not read:\n{job.result().stderr[-3000:]}")
        read_builds = [json.loads((Path(tmp) / f"{side}.json").read_text(encoding="utf-8")) for side in (0, 1)]
    tables = []
    for data in read_builds:
        table = collections.defaultdict(dict)
        for c, s, i, n in data["variables"]:
            table[c, s][i] = n
        tables.append(table)
    listings = run / "graph-diff"
    for route in to_read[0]:
        old, new = (data["graphs"][route] for data in read_builds)
        found, unread = [], []
        if len(old) != len(new):
            found.append(f"graphs in the file: {len(old)} -> {len(new)}")
        for a, b in zip(old, new):
            if a.get("listing") and b.get("listing"):
                found += differences(a, b, tables)
            elif a.get("bodySha") != b.get("bodySha") or not a.get("bodySha"):
                unread.append(f"{a['id']} {a.get('error', 'read')}; {b['id']} {b.get('error', 'read')}")
            elif a["header"] != b["header"]:
                found.append(f"inputs, outputs or imports: {a['header']} -> {b['header']}")
        classes[route] = "CHANGED" if found else "NOT READ" if unread else "same logic"
        if found or unread:
            evidence[route] = found + unread
            listings.mkdir(exist_ok=True)
            texts = [[l for g in side for l in g.get("listing", [])] for side in (old, new)]
            name = route.replace("/", "__")
            for text, build in zip(texts, (old_build, new_build)):
                (listings / f"{name}.{build}.txt").write_text("\n".join(text) + "\n", encoding="utf-8")
            plain = [[re.sub(r"^\s*[0-9a-f]+  | \(goto [0-9a-f]+\)|\bd[0-9a-f]+(?=\{)|\b[ts][0-9a-f]+\b", "", l) for l in text] for text in texts]
            (listings / f"{name}.diff").write_text("\n".join(difflib.unified_diff(*plain, old_build, new_build, lineterm="", n=2)) + "\n", encoding="utf-8")
    return classes, evidence


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--old-build")
    ap.add_argument("--new-build")
    ap.add_argument("--run", help="run folder the report is written to")
    ap.add_argument("--datamining", default=r"C:\Users\royal\Documents\BF6 Datamining")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--read", nargs=3, metavar=("BUILD", "ROUTES", "OUT"), help=argparse.SUPPRESS)   # one build, in its own process
    a = ap.parse_args()
    if a.read:
        routes = [l for l in Path(a.read[1]).read_text(encoding="utf-8").splitlines() if l]
        Path(a.read[2]).write_text(json.dumps(read(a.read[0], routes, a.datamining)), encoding="utf-8")
        return 0
    if a.selftest:
        a.old_build, a.new_build = "2.1.2.5", "2.1.3.0"
        os.environ["BF6_CAPTURES_UNTIL"] = "2026-12-08"
        a.run = tempfile.mkdtemp(prefix="graph-diff-selftest-")
    if not (a.old_build and a.new_build and a.run):
        ap.error("give --old-build, --new-build and --run")
    run = Path(a.run)
    classes, evidence = compare(a.old_build, a.new_build, a.datamining, run)
    counts = dict(collections.Counter(classes.values()))
    lines = [f"# Game logic: {a.old_build} to {a.new_build}", "", ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ".", "",
             "Read the diff of every graph below (graph-diff folder); it leaves out offsets and temporaries.", ""]
    for cls in ("CHANGED", "NOT READ", "new", "gone", "in neither capture"):
        members = sorted(r for r, c in classes.items() if c == cls)
        if members:
            lines += [f"## {cls} ({len(members)})", ""]
            for r in members:
                lines += [f"- {r}"] + [f"  - {e}" for e in evidence.get(r, [])]
            lines.append("")
    (run / "graph-diff.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (run / "graph-diff.json").write_text(json.dumps({"counts": counts, "classes": classes, "evidence": evidence}, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(counts))
    print("WRITTEN:", run / "graph-diff.md")
    if a.selftest:
        missing = [r for r in MUST_CHANGE if not any(k.endswith("/" + r) and c == "CHANGED" for k, c in classes.items())]
        # 169 other graphs were re-baked in that update without a change; two of them still differ in an unnamed operation or import.
        noisy = counts.get("CHANGED", 0) > len(MUST_CHANGE) + 2
        print("NOT FOUND: " + ", ".join(missing) if missing else "every changed graph found", "| too many changed" if noisy else "")
        print("SELF-TEST", "FAILED" if missing or noisy else "PASSED")
        return 1 if missing or noisy else 0
    return 0


# The graphs that update's review read by hand and found changed.
MUST_CHANGE = ("ActSimEx_PlayerOwner_UpdateOnChange", "SimEx_KillCam", "SimEx_GetRevive", "SimEx_IsInMandown", "SimEx_DamageReceived",
               "SimEx_Reinforcement", "ActSimEx_Persistence_PlayerOwner", "SimEx_Persistence_PlayerObjectiveState",
               "SimEx_Persistence_LosingSquads_OutcomeXPBonus_Granite", "SimEx_Persistence_OutcomeXPBonus_Gauntlet",
               "SimEx_Persistence_OutcomeXPBonus_Granite")


if __name__ == "__main__":
    sys.exit(main())
