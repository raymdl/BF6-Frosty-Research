"""Bug 35 / L4135 forward detector: the first-person hand-material setting 65a3e3c636f88bf4 per outfit, with the files behind it.

  table --depots <folder> [<folder> ...] --meshes <folder> --catalog <asset-catalog.json> --out <tsv>
      depots: export-res of every win32/pf/pf_cha*_bundle_1p_win32_shaderstate resource (substrings file: the names
      from an export-res '#list' run that match that pattern). <mesh folder>: export-meshes of every common/characters/
      *_1parms_mesh in the build's asset catalog (only the .res header is read). Hand block = the block whose
      _NX texture name holds 'hand' or 'glove' (as hand_flag.py). One row per outfit bundle: SHA-256 of the
      shader-block depot, the hand block's setting and content hash (the depot's tail-list hash), and, from the arms mesh
      whose hand section points at that block, the mesh header SHA-256 and whether its second (shadow) hand section has UVs.
  compare <old tsv> <new tsv>
      Rows added, removed or changed. A changed setting, or a changed depot or mesh hash on an outfit whose setting is 0, is
      what a fix for bug 35 would look like (L4135: on 2.1.3.0 setting 0 never comes with UVs in the shadow section).

Depot layout and section links as read in builds/2.1.3.0/reports/soldier-1p-arms-meshes-2026-12-09 (depot_struct.py,
mesh_sections.py)."""
import argparse, glob, hashlib, json, re, struct, sys, uuid
F = 0x65a3e3c636f88bf4
SIZES = {0x14a0b1c1: 4, 0x25f81af1: 12, 0x39ab6941: 8, 0xdef2e1a5: 16, 0xa1c34f4a: 4, 0x34791132: 4}
HEAD = ["outfit", "setting", "hand_block_hash", "depot_sha256", "arms_mesh", "arms_mesh_sha256", "shadow_uv"]

def depot(b):
    """(keys {key: tail offset}, blocks [(start, setting or None, is hand-like, tail hash)])."""
    pos = struct.unpack_from("<Q", b, 0)[0]; keys = {}
    while True:
        h, off = struct.unpack_from("<QQ", b, pos)
        if not (0 < off <= len(b)) or h < 1 << 32: break
        keys[h] = off; pos += 16
    blocks = []
    while pos + 4 <= len(b):
        n = struct.unpack_from("<I", b, pos)[0]
        if not 0 < n < 4096: break
        p, val, start, tex = pos + 4, None, pos, []
        for _ in range(n):
            name, typ, flags, rid = struct.unpack_from("<QIHH", b, p); p += 16
            if flags & 0x8000:
                cnt = struct.unpack_from("<I", b, p)[0]; p += 4
                if name == F: val = struct.unpack_from("<i", b, p)[0]
                p += 16 * (cnt - 1) + SIZES[typ]
            else:
                cnt = b[p]; p += 1
                tex += [str(uuid.UUID(bytes_le=b[p + 32 * k + 16:p + 32 * k + 32])) for k in range(cnt)]; p += 32 * cnt
        blocks.append([start, val, tex]); pos = p
    tail = {o: struct.unpack_from("<QQQ", b, o) for o in set(keys.values()) if o + 24 <= len(b)}
    for bl in blocks:
        bl[2:] = [bl[2]]
        bl.append(next(("%016x" % t[1] for t in tail.values() if t[0] == bl[0]), ""))
        bl.append(sorted(k for k, o in keys.items() if o in tail and tail[o][0] == bl[0]))
    return blocks

def sections(r):
    vb = struct.unpack_from("<I", r, 0x12C)[0]; rec, out = 0x1B0, []
    while rec + 368 <= len(r):
        prims, start, voff, vc = struct.unpack_from("<4I", r, rec)
        if not (0 < vc < 1 << 20 and 0 < prims and voff < vb): break
        us = []
        for k in range(16):
            e = r[rec + 0x44 + 4 * k:rec + 0x48 + 4 * k]
            if e.hex() == "0000ff00": break
            us.append(e[0])
        out.append((struct.unpack_from("<Q", r, rec + 0x110)[0], us)); rec += 368
    return out

def table(a):
    meshes = {}
    for p in glob.glob(a.meshes + "/**/*_1parms_mesh.res", recursive=True):
        r = open(p, "rb").read()
        try: secs = sections(r)
        except struct.error: continue
        meshes[p.replace("\\", "/").rsplit("/", 1)[-1][:-len("_1parms_mesh.res")]] = (hashlib.sha256(r).hexdigest(), secs)
    g = {x["guid"].lower(): x["path"].rsplit("/", 1)[-1] for x in json.load(open(a.catalog, encoding="utf-8-sig"))["assets"]}
    rows = []
    for p in sorted(q for d in a.depots for q in glob.glob(d + "/**/shaderblockdepot_*.res", recursive=True)):
        outfit = re.sub(r"_[a-z0-9]+_bundle_1p_win32_shaderstate$", "", p.replace("\\", "/").split("/")[-2])[3:]
        b = open(p, "rb").read()
        try: blocks = depot(b)
        except (struct.error, KeyError, ValueError): rows.append([outfit, "unread", "", hashlib.sha256(b).hexdigest(), "", "", ""]); continue
        def hand(tex):
            nx = next((g.get(t, "") for t in tex if g.get(t, "").upper().endswith("_NX")), "")
            return re.search(r"hand|glove", nx, re.I)
        keyed = [bl for bl in blocks if bl[1] is not None and bl[4] and hand(bl[2])]
        for start, val, tex, th, keys in keyed:
            hit = [(m, sha, [us for k, us in secs if k in keys]) for m, (sha, secs) in meshes.items() if any(k in keys for k, us in secs)]
            if not hit: rows.append([outfit, str(val), th, hashlib.sha256(b).hexdigest(), "", "", "no arms mesh"]); continue
            m, sha, uss = hit[0]
            uv = "none" if len(uss) < 2 else ("yes" if 0x21 in min(uss, key=len) else "no")
            rows.append([outfit, str(val), th, hashlib.sha256(b).hexdigest(), m, sha, uv])
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(HEAD) + "\n")
        for r in sorted(rows): f.write("\t".join(r) + "\n")
    print(len(rows), "rows ->", a.out)

def compare(a):
    def rd(p):
        L = open(p, encoding="utf-8").read().splitlines()[1:]
        return {(x.split("\t")[0], x.split("\t")[4]): x.split("\t") for x in L}
    o, n = rd(a.old), rd(a.new)
    for k in sorted(set(o) | set(n)):
        if k not in n: print("removed", *o[k])
        elif k not in o: print("added", *n[k])
        elif o[k] != n[k]:
            flag = " <- setting changed" if o[k][1] != n[k][1] else (" <- setting-0 outfit changed" if o[k][1] == "0" else "")
            print("changed", k[0], k[1], "|", " ".join(f"{h}:{x}->{y}" for h, x, y in zip(HEAD, o[k], n[k]) if x != y) + flag)

ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
t = sp.add_parser("table"); t.add_argument("--depots", nargs="+", required=True); t.add_argument("--meshes", required=True)
t.add_argument("--catalog", required=True); t.add_argument("--out", required=True)
c = sp.add_parser("compare"); c.add_argument("old"); c.add_argument("new")
a = ap.parse_args(); {"table": table, "compare": compare}[a.cmd](a)
