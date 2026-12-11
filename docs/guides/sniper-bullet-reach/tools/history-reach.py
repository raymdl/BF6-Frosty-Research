# Sniper reach history for the guide: best-case reach (Extended barrel x1.25, Match/Long-Range where the rifle has it) per period.
# Launch values: EA 1.3.3.0 notes (old velocities; drag before +40% / +100%). Later values: sniper-history.json (files).
import json, math, pathlib
DATA=pathlib.Path(__file__).resolve().parent.parent/'data'
h=json.load(open(DATA/'sniper-history.json'))
reach=lambda v,k,T=6: math.log1p(k*v*T)/k
launch={'M2010 ESR':(800,0.001),'Mini Scout':(800,0.0025),'SV-98':(720,0.001),'PSR':(720,0.001),'L115':(703,0.001)}
def best(b,w):
    r=h[b][w]; v=r['velocity']
    if v is None: return None
    k=min(x['drag'] for x in r['projectiles'].values()); T=list(r['projectiles'].values())[0]['ttl']
    return round(v*1.25), k, round(reach(v*1.25,k,T))
rows=[]
for w in ['M2010 ESR','Mini Scout','SV-98','PSR','L115','Interdictor','ELR-40']:
    lv=launch.get(w); l=(round(lv[0]*1.25),lv[1],round(reach(lv[0]*1.25,lv[1]))) if lv else None
    rows.append((w,l,best('1.4.2.5',w),best('2.1.1.0',w),best('2.1.3.0',w)))
for r in rows: print(r)
json.dump(rows,open(DATA/'history-reach.json','w'))
