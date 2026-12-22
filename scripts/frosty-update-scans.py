#!/usr/bin/env python3
r"""The consistency scans of a new build, each run on the old build too, reporting only what is new.

  python scripts/frosty-update-scans.py --old-build <old> --new-build <new> --run <run folder>
  python scripts/frosty-update-scans.py --selftest

Diffing finds what changed; these find what is wrong. frosty-update-run.py stage3 runs this; it needs no Frosty.
Both builds are read (one process each, about a minute), and an item flagged in both is a known one: it is
counted, not listed. Writes <run folder>\update-scans.md (what to judge) and update-scans.json.

Scans:
  text       Every attachment's description against its stored effects. A claim is a phrase of the text with a
             direction; an effect is a modifier behind the attachment's selectors. Flags a claim with no such
             effect, an effect in the other direction, and an effect the text does not state.
  default    Magazines, ammunition and barrels against the weapon's DEFAULT one, never against zero (default
             magazines usually carry a draw penalty). Same flags. The default option is judged on its own.
  bounds     Every live ammunition x magazine pair: base penetration and protection row plus both steps,
             outside the shared tables (rows 0..9 and 0..14). The registry row wins over the file.
  precision  The fallback row (no key set) of every Precision table, where it is not its class's usual value.
  ladder     The camera-recoil files (GCR_*), one value per magnification: the single-magnification files must
             rise with magnification, and every step of a zoom or magnifier file must sit on that ladder, end at
             the magnifications in its name and hold the same value in its two paired fields.
  names      The text shown for every attachment, weapon package and weapon: changed wording, and ids that
             now show another text. Not a flag scan: every changed text is listed, weapon skins only counted.

A flag is a candidate, not a defect: a +1 tier can be a benefit, and an effect the site does not model
(bipod deployment, match triggers) is not missing. "not live" marks an attachment behind its kill switch.
--selftest runs the saved pair 2.1.2.5 to 2.1.3.0 and requires the findings of that update.
"""
import argparse
import collections
import concurrent.futures
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
EPS = 1e-4
PEN_CLS, PROT_CLS, CAP_CLS = "Class_d11a23a2", "Class_e85fff64", "Class_e7d2410a"
RECOIL_CLS, BLOOM_CLS = "Class_bb838ff6", "Class_5e5631ff"
ROWS = {"penetration": 10, "protection": 15}   # rows of the shared collateral and headshot tables
DEFAULT_CATS = {"Magazine": "magazine", "Ammunition": "ammunition", "Barrel": "barrel"}


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def signed(v):
    return v - (1 << 32) if isinstance(v, int) and v >= 1 << 31 else v


# ================================================================ reading one build
def effects(attachment):
    """[(token, effect)] of an attachment: the shared modifier's file name, or a name for a value stored in a package."""
    out, seen = [], set()
    for b in attachment["branches"]:
        for s in b["selectors"]:
            for e in s["effects"]:
                key = (e["src"], e["asset"], e.get("class"), e.get("bindIndex"), json.dumps([e.get("operand"), e.get("values")], sort_keys=True))
                if key in seen or e.get("missing"):
                    continue
                seen.add(key)
                out.append((token(e), e))
    return out


def token(e):
    """None for an effect no description speaks of (sound, visuals, camera recoil, optics)."""
    n, op, vals = e["asset"], e.get("operand") or {}, e.get("values") or {}
    if re.match(r"WME_(MuzzleVFX|SuppressedSFX|SubsonicSFX|SupersonicSFX)|GCR_", n):
        return None
    if re.match(r"(WME|GID|GDM|GRM|GBM)_", n):
        return n
    step = {"Class_303a33cc": ("ADSMOVESTEP", op.get("adsMoveSpeed")), "Class_4aac041b": ("DRAWSTEP", op.get("deployTime")),
            "Class_03db7a68": ("DRAWSTEP", op.get("sprintRecovery")), PEN_CLS: ("PENSTEP", signed(vals.get("fbfacac9"))),
            PROT_CLS: ("PROTSTEP", signed(vals.get("fbfacac9"))), "Class_5830cb87": ("REGENDELAYADD", vals.get("8359723e"))}.get(e["class"])
    if step:
        return "%s[%s]" % (step[0], round(step[1] or 0, 4))
    if e["class"] in ("Class_28d25398", "Class_2fea847d"):   # sights and barrels carry one near 1 with their weight: not a step
        return "SWAYMULT" if (op.get("weaponSway") or op.get("cameraSway") or 1) < 0.8 else None
    return {CAP_CLS: "CAPACITY", "Class_3e93759b": "VELOCITYFACTOR", "Class_0045e7fa": "SPOTFACTOR", "Class_b1afeb65": "PROJECTILESWAP",
            "Class_032c7d25": "FIREMODE"}.get(e["class"])


def metrics(effs, capacity):
    """The option's stored effects as numbers. Positive = faster or better, except penetration, protection and regeneration steps."""
    m = dict(reload=1.0, ads=0, draw=0, sprint=0, adsMove=0, sway=1.0, movingAds=0, hip=0, vel=1.0, regen=0.0, pen=0, prot=0,
             cap=capacity, recoil=[0, 0], spot=[], sustained=[])
    fov = 0
    for _, e in effs:
        op, vals, cls = e.get("operand") or {}, e.get("values") or {}, e["class"]
        for key, name in (("adsAnimation", "ads"), ("deployTime", "draw"), ("sprintRecovery", "sprint"), ("adsMoveSpeed", "adsMove"),
                          ("movingAdsSpread", "movingAds"), ("hipSpread", "hip")):
            m[name] += op.get(key) or 0
        fov += op.get("adsFov") or 0
        m["reload"] *= op.get("reloadSpeed") or 1
        m["sway"] *= op.get("weaponSway") or 1
        if op.get("magCapacityRaw") is not None:
            m["cap"] = op["magCapacityRaw"]
        if cls == "Class_3e93759b":
            m["vel"] *= vals.get("6a5c4efd", 1)
        elif cls == "Class_5830cb87":
            m["regen"] += vals.get("8359723e", 0)
        elif cls == PEN_CLS:
            m["pen"] += signed(vals.get("fbfacac9", 0))
        elif cls == PROT_CLS:
            m["prot"] += signed(vals.get("fbfacac9", 0))
        elif cls == "Class_0045e7fa":
            m["spot"].append(e["asset"])
        elif cls == BLOOM_CLS:
            m["sustained"].append(e["asset"])
        elif cls == RECOIL_CLS:
            m["recoil"][0] += op.get("adsRecoil") or 0
            m["recoil"][1] += op.get("hipRecoil") or 0
    m["ads"] = m["ads"] or fov
    m["spot"], m["sustained"] = sorted(set(m["spot"])), sorted(set(m["sustained"]))
    return m


def text_roles(rawlib):
    """{(asset, owner, field path): [string id]} of every attachment, weapon package and weapon text."""
    out = collections.defaultdict(list)
    for k in rawlib.held:
        last = k.rsplit("/", 1)[-1]
        if not (last.startswith(("ad_", "aam_", "pkg_", "uiweapon", "uiplayerability")) or "/ui/static/metadata/attachments/" in k):
            continue
        objs = rawlib.load(k)[0]

        def walk(v, path, owner):
            if isinstance(v, dict):
                t = objs[v["$ref"]] if set(v) == {"$ref"} else v
                if "Field_3d34898a" in t:
                    out[(rawlib.route_case[k], owner, path)].append(rawlib.sid(t["Field_3d34898a"]))
                elif t is v:
                    for f, x in v.items():
                        if not f.startswith("$"):
                            walk(x, path + "." + f, owner)
            elif isinstance(v, list):
                for x in v:
                    walk(x, path + "[]", owner)
        for i, o in enumerate(objs):
            owner = o.get("Field_55aded8d") if isinstance(o.get("Field_55aded8d"), str) else "root" if i == 0 else o["$class"]
            for f, x in o.items():
                if f != "Field_3d34898a" and not f.startswith("$"):
                    walk(x, f, owner)
    return out


def read(build, datamining):
    """Everything the scans need from one build, as plain data."""
    rules = module("bug_rules", HERE / "frosty-bug-rules.py")
    paths = module("buildpaths", HERE / "buildpaths.py")
    rules.setup(paths.build_dir(build, datamining) / "capture" / "collection" / "raw")
    rules.load_readers()
    rawlib, F = rules.rawlib, rules.F
    c = rules.Ctx()
    registry = rawlib.registry()
    out = {"build": build, "attachments": [], "bounds": [], "precision": [], "capacity": {}, "shots": [], "cameraRecoil": {}}
    for w in c.W:
        fire = w.fire()
        shot, ammo = fire[F("58d70acb")], fire[F("4cc9e2ed")]
        out["capacity"][c.disp(w)] = ammo.get("Field_7f22bfb4")
        default = set()
        for k in (k for k in rawlib.held if k.startswith(w.base + "equipment_")):
            for preset in rawlib.load(k)[0][0].get("Field_6780584d") or []:
                if preset.get("Field_b656da95"):
                    ids = [x.get("Field_c1ad37da") for x in preset.get("Field_6bf3cb97") or []] or \
                          [(x.get("Field_5bed6412") or {}).get("Field_c1ad37da") for x in preset.get("Field_3538f6ad") or []]
                    default |= {i & 0xFFFFFFFF for i in ids if isinstance(i, int)}
        steps = {"Ammunition": [], "Magazine": []}
        for a in w.graph["attachments"]:
            effs, ui = effects(a), c.ui(w, a)
            m = metrics(effs, ammo.get("Field_7f22bfb4"))
            live = any(not b["kill"]["default"] for b in a["branches"])
            out["attachments"].append({"weapon": c.disp(w), "attachment": a["attachment"], "category": a["category"], "name": ui["name"], "text": ui["desc"],
                                       "tokens": sorted({t for t, _ in effs if t}), "metrics": m, "live": live,
                                       "default": isinstance(a["idHash"], int) and (a["idHash"] & 0xFFFFFFFF) in default})
            if live and a["category"] in steps:
                steps[a["category"]].append((a["stem"], m))
        wb = w.wb[0]["Field_0c59fa06"].rsplit("/", 1)[-1]
        for table, key, row, field in (("penetration", "pen", "DamagePenetrationMultiplierIndex", "7e2be65f"),
                                       ("protection", "prot", "DamageProtectionMultiplierIndex", "9ba8b76b")):
            stored = registry.get(wb + rules.SHOT + row)
            base = signed(stored if isinstance(stored, int) else shot.get(F(field)) or 0)
            for a_name, am in steps["Ammunition"]:
                for m_name, mm in steps["Magazine"] or [("-", {key: 0})]:
                    out["bounds"].append([c.disp(w), table, a_name, m_name, base + am[key] + mm[key]])
        load = fire[F("f8822efa")][F("d15a0c1c")][0]
        out["shots"].append([c.disp(w), w.cls, shot[F("0bf4f62b")][F("32a99b9c")],
                                            load[F("fc66e75e")] / (load[F("1c533b56")] or 1), ammo[F("7f22bfb4")]])
    settings = rawlib.load("common/gamesetup/gameconfigurations/glaciergameconfiguration/settings")[0]
    flags = module("precision", HERE / "frosty-precision-tables.py").ROW_FLAGS
    for ref in next(o for o in settings if o["$class"] == "Class_fe5894b1")[F("d0874615")]:
        t = rawlib.deref(ref, settings)[1]
        vel, tac, mag = t.get(F("e5bb1946")) or 0, t.get(F("85ff24a0")) or 0, t.get(F("7f22bfb4"))
        fits = [(n, cls) for n, cls, v, r, g in out["shots"] if abs(v - vel) < 1e-2 and abs(r - tac) < 2e-3 and g == mag]
        rows = t[F("4da34085")][F("f028b424")][F("59491962")]
        out["precision"].append({"weapons": sorted(n for n, _ in fits), "classes": sorted({cls for _, cls in fits}),
                                 "table": "velocity %g, reload %.3f, magazine %s" % (vel, tac, mag),
                                 "fallback": [r.get(F("aee62a28")) or 0 for r in rows if not any(r.get(f) is True for f in flags)]})
    zoomed, paired, on, value = F("9532eb28"), F("7f1bb9d4"), F("bbffe8bc"), F("bbbfe9cc")
    for k in (k for k in rawlib.held if "/camerarecoil/gcr_" in k):
        out["cameraRecoil"][k.rsplit("/", 1)[-1]] = [[s[F("1258dac5")], s[zoomed][value], s[paired][value], s[zoomed][on] and s[paired][on]]
                                                     for o in rawlib.load(k)[0] for s in o.get(F("9690d604")) or []]
    strings = rawlib.strings()
    out["names"] = [[*key, i, strings.get(i)] for key, ids in text_roles(rawlib).items() for i in ids]
    return out


# ================================================================ text: claims of a description against its modifiers
CLAIMS = [
    ("RELOAD", r"reload speed|faster reloads|quicker reloads|weapon reload|reload(?!ing)"),
    ("ADS_RELOAD", r"reloading while aiming"),
    ("RECHAMBER", r"rechambering"),
    ("DRAW", r"weapon draw speed|(?<!gadget )draw speed|movement and weapon draw"),
    ("ADS_TIME", r"transition to (?:aim down sights|ads)|aiming speed|aim(?:ing)? down sights \(ads\) speed|ads speed"),
    ("ADS_MOVE", r"movement speed while|ads movement speed|movement and weapon|movement speed|in movement"),
    ("ADS_ACC", r"(?:ads|aim down sights \(ads\)|aiming down sights \(ads\)) accuracy(?: while moving)?|accuracy while moving|accuracy while aiming down sights"),
    ("HIP_ACC", r"hip-fire accuracy|hip-fire recovery"),
    ("RECOIL", r"recoil"),
    ("SWAY", r"sway"),
    ("VELOCITY", r"projectile velocity|high-velocity|low-velocity"),
    ("PEN", r"penetration"),
    ("PROT", r"headshot damage"),
    ("REGEN", r"health regeneration"),
    ("SPOT", r"(?:fully|partially) hides in-world spotting|reduces the range where|extends the range at which|extends their minimap|reduces the intensity of muzzle|limits the intensity|hides in-world spotting"),
    ("HANDLING", r"\bhandling\b"),
]
TOKENS = [   # modifier name prefix -> category; the _P (benefit) or _M (penalty) step or the bracketed value gives the sign
    (("WME_ReloadSpeed",), "RELOAD"), (("WME_ADSReload",), "ADS_RELOAD"), (("WME_ADSBoltRechamber",), "RECHAMBER"),
    (("WME_Draw_", "DRAWSTEP"), "DRAW"), (("WME_ADSTime", "GID_ADSTime"), "ADS_TIME"), (("WME_ADSMoveSpeed", "ADSMOVESTEP"), "ADS_MOVE"),
    (("WME_DynamicPivot", "GDM_Array_ADSMoveDispersion"), "ADS_ACC"), (("GDM_Array_HipDispersion",), "HIP_ACC"), (("GRM_", "GBM_"), "RECOIL"),
    (("WME_WSway", "WME_CSway", "SWAYMULT"), "SWAY"), (("WME_MuzzleVelocity", "VELOCITYFACTOR"), "VELOCITY"),
    (("WME_Penetration", "PENSTEP"), "PEN"), (("WME_Protection", "PROTSTEP"), "PROT"), (("WME_HealthRegenDelay", "REGENDELAYADD"), "REGEN"),
    (("WME_SpotRange", "SPOTFACTOR", "WME_Flag_IsSilenced"), "SPOT"),
]
PRESENT = {"SPOT", "RECOIL", "PEN", "PROT", "REGEN", "RECHAMBER", "ADS_RELOAD"}   # claimed or not; the text gives no direction
HANDLING = {"RELOAD", "DRAW", "ADS_TIME", "ADS_MOVE", "ADS_ACC", "SWAY"}
LESS_IS_BETTER = {"RECOIL", "SWAY"}


def judge_ladder(files):
    """{(file, issue): evidence}. files: {name: [[zoom state, value, paired value, both switched on]]}."""
    out, ladder = {}, {}
    zoom = lambda n: float(n.replace("x", "."))
    for name, steps in files.items():
        single = re.fullmatch(r"gcr_(\d+x\d+)_p00", name)
        if single:
            ladder[zoom(single[1])] = steps[0][1]
    rungs = [ladder[z] for z in sorted(ladder)]
    if any(b <= a for a, b in zip(rungs, rungs[1:])):
        out["single-magnification files", "the values do not rise with magnification"] = str(dict(sorted(ladder.items())))
    for name, steps in files.items():
        values = [s[1] for s in steps]
        named = [zoom(z) * (2 if "magnifier" in name else 1) for z in re.findall(r"\d+x\d+", name)]
        wrong = {"paired fields differ": any(abs(s[1] - s[2]) > EPS for s in steps), "a value is switched off": not all(s[3] for s in steps),
                 "a step is not on the ladder": any(all(abs(v - r) > EPS for r in rungs) for v in values),
                 "two steps hold one value": len({round(v, 4) for v in values}) < len(values),
                 "the highest step is not the highest magnification in the name": abs(max(values) - ladder.get(max(named), 99)) > EPS,
                 "the lowest step is not the lowest magnification in the name": len(named) > 1 and abs(min(values) - ladder.get(min(named), 99)) > EPS}
        for issue in (i for i, bad in wrong.items() if bad):
            out[name, issue] = ", ".join(f"state {s[0]}: {s[1]:.4f}" for s in steps)
    return out


def token_effect(t):
    category = next((cat for prefixes, cat in TOKENS if t.startswith(prefixes)), None)
    step, value = re.search(r"_([PM])\d+(?:_|$)", t), re.search(r"\[(-?[\d.]+)\]", t)
    if category in ("RECOIL", "SPOT") or not (step or value):
        return category, 0
    if step:
        return category, 1 if step[1] == "P" else -1
    return category, (float(value[1]) > 0) - (float(value[1]) < 0)


def text_claims(text):
    """[(category, +1 benefit or -1 penalty)] and whether it speaks of sustained or semi-automatic fire."""
    out, special = [], False
    for sent in re.split(r"(?<=[a-z\)\"])\.\s+|;", text.lower()):
        found = sorted((m.start(), m.end(), cat) for cat, pattern in CLAIMS for m in re.finditer(pattern, sent))
        cost = re.search(r"at the cost of|at the detriment of|\bbut ", sent)
        end, sign = 0, 1
        for start, stop, cat in found:
            before, here = sent[end:start], sent[start:stop]
            if re.search(r"\b(slows|slower|slow)\b", before):
                sign = -1
            elif re.search(r"\b(reduces|reduced|reduce|lowers)\b", before):
                sign = 1 if cat in LESS_IS_BETTER else -1
            elif re.search(r"\b(increases|increased|increasing)\b", before):
                sign = -1 if cat in LESS_IS_BETTER else 1
            elif re.search(r"\b(improves|improved|improvement|enables|provides|faster|quick|quicker|greatly|slightly|marginally|minor|moderate)\b", before):
                sign = 1
            if cost and start > cost.start() and not re.search(r"\b(improves|improved|improvement|enables|provides|faster)\b", before):
                sign = -1
            if cat in PRESENT:
                sign = 1
            if cat == "SWAY" and re.search(r"increases[^,.]*sway|but increases", sent[:stop]) or cat == "VELOCITY" and (
                    "low-velocity" in here or re.search(r"reduces projectile velocity", sent[max(0, start - 12):stop])):
                sign = -1
            if cat == "ADS_MOVE" and "movement speed and accuracy" in sent[start:stop + 15]:
                out.append(("ADS_ACC", -1))
            if "movement and weapon" in here:
                if cat == "DRAW":
                    continue
                out.append(("DRAW", sign))
            out.append((cat, sign))
            end = stop
        special |= "sustained fire" in sent or "semi-auto" in sent
    return out, special


def judge_text(text, tokens):
    claimed, special = text_claims(text)
    stored = collections.defaultdict(set)
    for t in tokens:
        cat, sign = token_effect(t)
        if cat:
            stored[cat].add(sign)
    issues, spoken = set(), set()
    for cat, sign in claimed:
        if cat == "HANDLING":
            spoken |= HANDLING
            if sign > 0 and not any(1 in stored.get(c, ()) for c in HANDLING):
                issues.add("claims improved handling; no handling effect is a benefit")
            continue
        spoken.add(cat)
        want = "" if cat in PRESENT else " benefit" if sign > 0 else " penalty"
        if cat not in stored:
            issues.add(f"claims {cat}{want}; no such effect stored")
        elif cat not in PRESENT and sign not in stored[cat] and 0 not in stored[cat]:
            issues.add(f"claims {cat}{want}; the stored effect goes the other way")
    if not any(re.match("WME_[WC]Sway", t) for t in tokens):
        spoken.add("SWAY")   # a grip package's own multiplier may stay unstated
    for cat in set(stored) - spoken - {"SPOT", "ADS_RELOAD", "RECHAMBER"}:
        if cat != "RECOIL" or not (special or re.search(r"accuracy|mounted|burst|controllab|rate of fire", text.lower())):
            issues.add(f"{cat} effect not stated")
    return issues


# ================================================================ default: an option against the weapon's default one
COST = re.compile(r"\b(at the cost of|at the detriment of|but|reduces|slows|slow|prevents)\b")
AXES = [   # pattern, axis; each match is taken out of the text before the next pattern
    (r"(?:aim(?:ing)? down sights(?: \(ads\))?|ads) accuracy while moving|accuracy while moving", "movingAds"),
    (r"movement speed while (?:aiming down sights(?: \(ads\))?|ads)|(?:aim down sights \(ads\)|ads) movement speed|movement(?: speed)?", "adsMove"),
    (r"transition to (?:aim down sights|ads)(?: \(ads\))?|aiming speed|aim(?:ing)? down sights(?: \(ads\))?(?: speed)?|\bads\b", "ads"),
    (r"draw speed|weapon draw", "draw"), (r"reload", "reload"), (r"sway", "sway"), (r"capacity", "cap"), (r"handling", "handling"),
    (r"low-velocity", "vel-"), (r"high-velocity", "vel+"), (r"projectile velocity|velocity", "vel"), (r"hip-?fire accuracy", "hip"),
    (r"recoil", "recoil"), (r"improved[- ]penetration|greater damage to soldiers behind", "pen+"), (r"standard[- ]penetration", "pen0"),
    (r"headshot damage", "prot+"), (r"health regeneration", "regen+"), (r"sustained fire", "sustained"), (r"spotted|spotting", "spot"),
]
DIFFERS = ("recoil", "hip", "spot", "sustained")   # the text gives no direction the files can settle
HANDLING_AXES = ("ads", "draw", "adsMove", "movingAds")
MINOR = ("sway", "pen", "cap")   # left unstated by design in many texts


def axis_claims(text):
    out = []
    for sent in re.split(r"(?<=[a-z\)])\.\s+", text.lower().replace("\u00a0", " ")):
        cut = COST.search(sent)
        for part, sign in ((sent[:cut.start()] if cut else sent, "+"), (sent[cut.start():] if cut else "", "-")):
            for pattern, axis in AXES:
                if re.search(pattern, part):
                    out.append((axis.rstrip("+-0"), axis[-1] if axis[-1] in "+-0" else sign))
                    part = re.sub(pattern, " ", part)
    return out


def against(m, d):
    r = {k: m[k] / d[k] - 1 for k in ("reload", "vel")}
    r["sway"] = 1 - m["sway"] / d["sway"]
    r.update({k: m[k] - d[k] for k in ("ads", "draw", "sprint", "adsMove", "movingAds", "hip", "regen", "pen", "prot")})
    r["draw"] = r["draw"] if abs(r["draw"]) > EPS else r["sprint"]
    r["cap"] = (m["cap"] or 0) - (d["cap"] or 0)
    r.update({k: m[k] != d[k] for k in ("recoil", "spot", "sustained")})
    r["hip"] = abs(r["hip"]) > EPS
    return r


def judge_default(option, default, bare):
    """Issues of an option against the default one; the default itself is judged on its claims, against the bare weapon."""
    own = option is default
    rel = against(option["metrics"], bare if own else default["metrics"])
    mine, base = against(option["metrics"], bare), against(default["metrics"], bare)
    stated = {k for k, sign in axis_claims(default["text"] or "") if sign == "+"}
    issues, covered, claimed = set(), set(), axis_claims(option["text"])
    for axis, sign in claimed:
        if axis == "handling":
            covered |= set(HANDLING_AXES)
            if not any((rel[x] > EPS) if sign == "+" else (rel[x] < -EPS) for x in HANDLING_AXES):
                issues.add("claims handling %s; none stored" % ("improvement" if sign == "+" else "cost"))
            continue
        covered.add(axis)
        if axis in DIFFERS:
            if not rel[axis]:
                issues.add(f"claims {axis}; it does not differ from the default")
        elif sign == "0":
            if not own and abs(rel[axis]) > EPS:
                issues.add("claims standard penetration; its step differs from the default")
        elif rel[axis] * (1 if sign == "+" else -1) <= EPS:
            same = abs(rel[axis]) <= EPS
            if not (sign == "+" and same and not own and mine[axis] > EPS and axis in stated):   # both carry it and both say so
                issues.add("claims %s %s; %s" % (axis, "improvement" if sign == "+" else "cost", "unchanged" if same else "the stored effect goes the other way"))
    for axis in () if own else set(rel) - covered - set(MINOR) - {"sprint"}:
        if not (rel[axis] if axis in DIFFERS else abs(rel[axis]) > EPS):
            continue
        if axis not in DIFFERS and abs(mine[axis]) <= EPS and (axis == "draw" or base[axis] > EPS and axis in stated):
            continue   # the gap is the default's own effect missing here
        issues.add(f"{axis} differs from the default, not stated")
    # A package that carries the default's draw effect and reads right against the bare weapon is the design pattern.
    return issues


# ================================================================ the scans over one build's data
def flags(data):
    """{scan: {item: evidence}}; an item is a tuple that names the same thing in both builds."""
    out = collections.defaultdict(dict)
    by_weapon = collections.defaultdict(list)
    for a in data["attachments"]:
        by_weapon[a["weapon"], a["category"]].append(a)
        if a["text"] and a["text"].strip() != "[REDACTED]":
            for issue in judge_text(a["text"], a["tokens"]):
                out["text"][a["weapon"], a["attachment"], issue] = a
    for (weapon, category), options in by_weapon.items():
        default = next((o for o in options if o["default"]), None)
        if category not in DEFAULT_CATS or not default:
            continue
        bare = metrics([], data["capacity"][weapon])
        for o in options:
            if o["text"] and o["text"].strip() != "[REDACTED]":
                for issue in judge_default(o, default, bare):
                    out["default"][weapon, o["attachment"], issue] = o
    for weapon, table, ammo, mag, row in data["bounds"]:
        if not 0 <= row < ROWS[table]:
            out["bounds"][weapon, table, ammo, mag] = f"row {row}, table rows 0 to {ROWS[table] - 1}"
    out["ladder"].update(judge_ladder(data["cameraRecoil"]))
    usual = collections.defaultdict(collections.Counter)
    for t in data["precision"]:
        if len(t["classes"]) == 1:
            usual[t["classes"][0]][tuple(t["fallback"])] += 1
    for t in data["precision"]:
        name = ", ".join(t["weapons"]) or t["table"]
        # A table whose numbers the registry overrides matches no weapon; it is held to any class's usual value.
        fine = {usual[k].most_common(1)[0][0] for k in (t["classes"] if len(t["classes"]) == 1 else usual)}
        if tuple(t["fallback"]) not in fine:
            out["precision"][name, f"fallback {t['fallback'] or 'missing'}"] = f"usual {sorted(map(list, fine))}; {t['table']}"
    return out


def changed_texts(old, new):
    """{(old text, new text): [asset | owner]} over the text roles both builds have, and texts only one build shows."""
    def table(data):
        out = collections.defaultdict(list)
        for asset, owner, path, i, text in data["names"]:
            out[asset.lower(), owner, path].append(text or f"<id {i} has no text>")
        return {k: tuple(sorted(v)) for k, v in out.items()}
    was, now = table(old), table(new)
    changed, added, removed = (collections.defaultdict(list) for _ in range(3))
    where = lambda k: k[0].rsplit("/", 1)[-1] + ("" if k[1] == "root" else " | " + k[1])
    for k in was.keys() & now.keys():
        if was[k] != now[k]:
            a, b = collections.Counter(was[k]), collections.Counter(now[k])
            changed[" / ".join((a - b).elements()), " / ".join((b - a).elements())].append(where(k))
    skins = lambda d: {t: w for t, w in d.items() if not all(x.startswith("uiweaponpackage") for x in w)}
    shown_before, shown_now = ({t for v in side.values() for t in v} for side in (was, now))
    for k in now.keys() - was.keys():
        for t in set(now[k]) - shown_before:
            added[t].append(where(k))
    for k in was.keys() - now.keys():
        for t in set(was[k]) - shown_now:
            removed[t].append(where(k))
    cosmetic = sum(len(d) - len(skins(d)) for d in (changed, added, removed))
    return skins(changed), skins(added), skins(removed), cosmetic


TITLES = {"text": "Description against stored effects", "default": "Magazines, ammunition and barrels against the weapon's default",
          "bounds": "Ammunition and magazine pairs outside the shared tables", "precision": "Precision fallback rows unlike their class", "ladder": "Camera recoil off its magnification ladder"}


def report(old, new):
    """(markdown lines, counts)."""
    was, now = flags(old), flags(new)
    lines = [f"# Consistency scans: {old['build']} to {new['build']}", "",
             "New = flagged now and not in the old build. A flag is a candidate to judge, not a defect.", ""]
    counts = {"weapons": len({a["weapon"] for a in new["attachments"]}), "attachments": len(new["attachments"]),
              "loadoutPairs": len(new["bounds"]), "precisionTables": len(new["precision"])}

    def section(items, flagged):
        """One line per description, with every issue it raises, or per table entry."""
        groups, issues = collections.defaultdict(list), collections.defaultdict(list)
        for item in items:
            if isinstance(flagged[item], dict):
                issues[item[:2]].append(item)
            else:
                groups[f"{' | '.join(item[1:])}: {flagged[item]}"].append(item[0])
        for (weapon, attachment), found in issues.items():
            e = flagged[found[0]]
            what = f"{'; '.join(sorted(i[2] for i in found))}  \n  \"{e['text']}\"  \n  stored: {', '.join(e['tokens']) or 'nothing'}"
            groups[what].append(f"{weapon} {e['name'] or attachment}" + ("" if e["live"] else " (not live)"))
        for what, members in sorted(groups.items(), key=lambda g: (-len(g[1]), g[0])):
            lines.append(f"- {what}  \n  on: {', '.join(sorted(members))}")
    for scan, title in TITLES.items():
        fresh, gone = sorted(now[scan].keys() - was[scan].keys()), sorted(was[scan].keys() - now[scan].keys())
        counts[scan] = {"flagged": len(now[scan]), "new": len(fresh), "gone": len(gone)}
        lines += [f"## {title}", "", f"{len(now[scan])} flags, {len(fresh)} new, {len(gone)} gone.", ""]
        if fresh:
            lines.append("New:\n")
            section(fresh, now[scan])
            lines.append("")
        if gone:
            lines.append("Gone:\n")
            section(gone, was[scan])
            lines.append("")
    changed, added, removed, cosmetic = changed_texts(old, new)
    counts["names"] = {"changed": len(changed), "added": len(added), "removed": len(removed), "skinsNotListed": cosmetic}
    lines += ["## Changed names and descriptions", "", f"{cosmetic} more are the names and texts of weapon skins, not listed.", ""]
    some = lambda w: ", ".join(sorted(set(w))[:6]) + (f" and {len(set(w)) - 6} more" if len(set(w)) > 6 else "")
    lines += [f"- \"{a}\" -> \"{b}\"  \n  {some(w)}" for (a, b), w in sorted(changed.items())]
    for title, found in (("Texts no asset showed before", added), ("Texts no asset shows now", removed)):
        lines += ["", f"### {title}", ""] + [f"- \"{t}\"  \n  {some(w)}" for t, w in sorted(found.items())]
    return lines, counts, {s: {"new": [list(i) for i in sorted(now[s].keys() - was[s].keys())],
                               "gone": [list(i) for i in sorted(was[s].keys() - now[s].keys())],
                               "flagged": [list(i) for i in sorted(now[s])]} for s in TITLES}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--old-build")
    ap.add_argument("--new-build")
    ap.add_argument("--run", help="run folder the report is written to")
    ap.add_argument("--datamining", default=r"C:\Users\royal\Documents\BF6 Datamining")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--read", nargs=2, metavar=("BUILD", "OUT"), help=argparse.SUPPRESS)   # one build, in its own process
    a = ap.parse_args()
    if a.read:
        Path(a.read[1]).write_text(json.dumps(read(a.read[0], a.datamining)), encoding="utf-8")
        return 0
    if a.selftest:
        a.old_build, a.new_build = SELFTEST_PAIR
        os.environ["BF6_CAPTURES_UNTIL"] = "2026-12-08"
        a.run = tempfile.mkdtemp(prefix="update-scans-selftest-")
    if not (a.old_build and a.new_build and a.run):
        ap.error("give --old-build, --new-build and --run")
    with tempfile.TemporaryDirectory() as tmp, concurrent.futures.ThreadPoolExecutor(2) as pool:
        files = [Path(tmp) / f"{side}.json" for side in ("old", "new")]
        jobs = [pool.submit(subprocess.run, [sys.executable, str(HERE / Path(__file__).name), "--datamining", a.datamining, "--read", b, str(f)],
                            capture_output=True, text=True) for b, f in zip((a.old_build, a.new_build), files)]
        for job in jobs:
            if job.result().returncode:
                sys.exit(f"STOP: a build was not read:\n{job.result().stderr[-3000:]}")
        old, new = (json.loads(f.read_text(encoding="utf-8")) for f in files)
    lines, counts, found = report(old, new)
    run = Path(a.run)
    (run / "update-scans.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (run / "update-scans.json").write_text(json.dumps({"counts": counts, **found}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(counts))
    print("WRITTEN:", run / "update-scans.md")
    return selftest(found, new) if a.selftest else 0


SELFTEST_PAIR = ("2.1.2.5", "2.1.3.0")
MUST = [   # (scan, new or gone or flagged, weapon, part of the rest): what that update's review found and the bug list holds
    *[("text", "new", w, "MAG_Compact1") for w in ("Mk 24", "TR-7", "M277")],       # the compact magazine with the extended text
    ("default", "new", "Mk 1 Mod 0", "MAG_Regular"),
    *[("text", "gone", "M45A1", a) for a in ("AMO_Frangible", "AMO_HollowPoint")],  # special ammunition kept the FMJ package
    ("text", "gone", "PP-19", "MAG_Compact2"), ("text", "gone", "PP-19", "VityazFlashComp"),
    *[("bounds", "gone", "ELR-40", a) for a in ("AMO_FMJ", "AMO_Tungsten")],
    *[("text", "flagged", w, "IronSights") for w in ("BROD 3", "NSW4")],
    ("precision", "flagged", "Interdictor", "0.5"),
]


def selftest(found, new):
    missing = [m for m in MUST if not any(i[0].startswith(m[2]) and m[3].lower() in " ".join(i[1:]).lower().replace("iron_sights", "ironsights")
                                          for i in found[m[0]][m[1]])]
    # An unchanged attachment must not come out as new: that update had 19 and 11.
    noisy = [s for s in ("text", "default") if len(found[s]["new"]) > 30]
    # The camera recoil is clean in both builds, so the SU-230 LPVO's old defect (its 1x state at the 10x value) is put back.
    files = {**new["cameraRecoil"], "gcr_lpvo_4x00_1x00_p00": [[2, 0.762266, -0.5, True], [1, 0.5052, 0.5052, True]]}
    if found["ladder"]["flagged"] or not any(f == "gcr_lpvo_4x00_1x00_p00" for f, _ in judge_ladder(files)):
        missing.append(("ladder", "a clean ladder, and the SU-230 defect when it is put back"))
    for m in missing:
        print("NOT FOUND:", m)
    print("SELF-TEST", "FAILED" if missing or noisy else "PASSED")
    return 1 if missing or noisy else 0


if __name__ == "__main__":
    sys.exit(main())
