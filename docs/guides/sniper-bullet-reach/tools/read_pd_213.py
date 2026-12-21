# Reads TimeToLive (Field_5ef7b9a1, f32) from every PD_*.ebx projectile file of a raw capture and writes
# ../data/projectile-lifetime-2.1.3.0.json. Needs a raw 2.1.3.0 capture made with this repo's tools.
# Usage: python read_pd_213.py <build folder with capture/> <L4074 pd-read.json to compare against>
import importlib.machinery, json, pathlib, struct, sys
REPO=pathlib.Path(__file__).resolve().parents[4]
B=pathlib.Path(sys.argv[1])
OLD=pathlib.Path(sys.argv[2])
dec=importlib.machinery.SourceFileLoader('d',str(REPO/'site-scripts/frosty-ebx-decode.py')).load_module()
types=dec.type_descriptors(B/'capture/toolchain/SharedTypeDescriptors.ebx')
def fields(ebx,cls):
    for f in cls['fields']:
        if dec.debug_type(f['flags'])==dec.INHERITED:
            yield from fields(ebx,ebx.class_by_index(f['classRef']))
        else: yield f
new={}
for p in sorted((B/'capture/collection/raw/Common/Hardware/Weapons/_Bullets').glob('PD_*.ebx')):
    e=dec.Ebx(p,types); vals=[]
    for ix,inst in enumerate(e.instances):
        cls=e.class_by_key(e.class_keys[inst['classRef']])
        fs={f['hash'].lower():f for f in fields(e,cls)}
        if '5ef7b9a1' in fs:
            off=e.data_start+e.data_offsets[ix]+fs['5ef7b9a1']['offset']
            vals.append(struct.unpack('<f',e.data[off:off+4])[0])
    new[p.name]=vals
old={r['file']:[o['ttl']['value'] for o in r['objects'] if 'ttl' in o] for r in json.load(open(OLD,encoding='utf-8'))['files']}
same=[k for k in old if k in new and old[k]==new[k]]
changed=[(k,old[k],new[k]) for k in old if k in new and old[k]!=new[k]]
gone=[k for k in old if k not in new]; added=[(k,new[k]) for k in new if k not in old]
print('same',len(same)); print('changed',changed); print('only 2.1.1.0',gone); print('only 2.1.3.0',added)
json.dump(new,open(pathlib.Path(__file__).resolve().parent.parent/'data'/'projectile-lifetime-2.1.3.0.json','w'),indent=1)
