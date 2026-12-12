"""Sector membership of gameplay objects on a map, read from the links stored in the map's
`_Layers_Gameplay/Gameplay` sub-level file (see docs/frosty/DATA_GRAPH.md, "Level layers").

Input: one or more JSON files written by frosty-ebx-decode.py that together hold, for each
map, the `Gameplay` file and the mode layers of interest (for example `Breakthrough/Breakthrough0`,
`MP_Operations0`, and their `_Schematic` files), and the build's asset-catalog.json.

Prints, per map, every sector object that the chosen mode layout includes, the objects
linked under it (counted by prefab name, split into the mode's own layer and other layers),
and the mode-layer objects that hang under no sector.

  python scripts/frosty-level-links.py --catalog <asset-catalog.json> --decoded a.json b.json
      --map MP_DryLake --mode-layer MP_Operations
"""
import argparse
import collections
import json

REFERENCE = 'Class_2f332f01'      # prefab instance placed in a layer
LINKS = 'Field_f7791e41'          # link list on the sub-level's first object
LINK_SOURCE, LINK_TARGET = 'Field_4676ba2c', 'Field_645b319c'
SHOW = ['GEM_CapturePoint', 'GEM_HQ', 'GEM_Objective_MCOM', 'GEM_Insertion', 'GEM_Reinforcement',
        'GEM_Reinforcement_Intro', 'GEM_VehicleSpawner']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--catalog', required=True)
    ap.add_argument('--decoded', nargs='+', required=True)
    ap.add_argument('--map', nargs='+', required=True, help='level folder name, e.g. MP_DryLake')
    ap.add_argument('--mode-layer', default='MP_Operations', help='layer name prefix of the mode')
    args = ap.parse_args()

    catalog = json.load(open(args.catalog, encoding='utf-8-sig'))['assets']
    name_of = {a['guid'].lower(): a['path'].rsplit('/', 1)[-1] for a in catalog}
    assets = {}
    for path in args.decoded:
        assets.update(json.load(open(path, encoding='utf-8'))['assets'])

    def prefab(obj):
        ref = obj.get('Field_cbd4eb97')
        return name_of.get(ref['$import']['fileGuid'].lower(), '?') if ref and '$import' in ref else '?'

    for level in args.map:
        root = f'/Levels/{level}/_Layers_Gameplay/'.lower()
        index, gameplay = {}, None
        for route, asset in assets.items():
            low = route.lower()
            if root not in low:
                continue
            layer = route.rsplit('/', 1)[-1]
            if low.endswith(root + 'gameplay'):
                gameplay = asset['objects']
            for i, obj in enumerate(asset['objects']):
                if not obj.get('$guid'):
                    continue
                if obj['$class'] == REFERENCE:
                    p = obj['Field_d6351ede']['Field_bc4b07b4']
                    kind, pos = prefab(obj), (round(p['Field_3901db14']), round(p['Field_32a99b9c']))
                else:
                    kind, pos = obj['$class'], None
                index[(asset['fileGuid'].lower(), obj['$guid'].lower())] = (layer, i, kind, pos)
        if gameplay is None:
            print(f'## {level}: no decoded Gameplay file')
            continue

        def end(value):
            if not value or '$import' not in value:
                return None
            imp = value['$import']
            return index.get((imp['fileGuid'].lower(), imp['classGuid'].lower()))

        children, parents = collections.defaultdict(set), collections.defaultdict(set)
        for link in gameplay[0][LINKS]:
            source, target = end(link.get(LINK_SOURCE)), end(link.get(LINK_TARGET))
            if source and target:
                children[source].add(target)
                parents[target].add(source)
        nodes = set(children) | set(parents)

        def is_mode(node):
            return node[0].startswith(args.mode_layer)

        def descendants(start):
            seen, stack = set(), [start]
            while stack:
                for child in children.get(stack.pop(), ()):
                    if child not in seen and child[2] != 'GEM_Sector':
                        seen.add(child)
                        stack.append(child)
            return seen

        print(f'## {level} (mode layer prefix {args.mode_layer})')
        under = set()
        sectors = [n for n in nodes if n[2] == 'GEM_Sector' and any(is_mode(p) for p in parents[n])]
        for sector in sorted(sectors, key=lambda n: n[3]):
            below = descendants(sector)
            under |= below
            count = collections.Counter((is_mode(n), n[2]) for n in below)
            cells = ' '.join(f"{k[4:]}:{count[(False, k)]}/{count[(True, k)]}" for k in SHOW)
            spots = sorted(n[3] for n in below if n[2] == 'GEM_CapturePoint')
            print(f'  sector {sector[0]}#{sector[1]} at {sector[3]}  [other/mode] {cells}  capture points {spots}')
        loose = sorted((n[2], n[3]) for n in nodes
                       if is_mode(n) and 'Schematic' not in n[0] and n not in under and n[2] in SHOW)
        print(f'  mode-layer objects under no sector: {loose or "none"}')
        placed = {v for v in index.values() if is_mode(v) and 'Schematic' not in v[0] and v[2] in SHOW}
        unlinked = sorted((n[2], n[3]) for n in placed - nodes)
        print(f'  mode-layer objects with no link at all: {unlinked or "none"}')


if __name__ == '__main__':
    main()
