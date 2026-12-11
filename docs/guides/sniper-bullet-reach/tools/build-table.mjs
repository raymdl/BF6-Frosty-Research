import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL, fileURLToPath } from 'node:url';
// Writes ../data/bf6-bullet-lifetime-and-max-distance.csv from the site's data/ and sim/ (linked into this
// repo by scripts/setup-site-links.py) and ../data/projectile-lifetime-2.1.3.0.json.
// Run from anywhere: node docs/guides/sniper-bullet-reach/tools/build-table.mjs
const HERE=fileURLToPath(new URL('.', import.meta.url));
const SITE=fileURLToPath(new URL('../../../../', import.meta.url));
const { flightTimeAtDistance, trajectoryAtDistance } = await import(pathToFileURL(SITE+'sim/ballistics.js'));
const J=p=>JSON.parse(readFileSync(SITE+p,'utf8'));
const OUT=HERE+'../data';
const ttl=JSON.parse(readFileSync(OUT+'/projectile-lifetime-2.1.3.0.json','utf8'));
const W=J('data/weapons.json'), B=J('data/ballistics.json'), A=J('data/ammo.json'), AT=J('data/attachments.json');
const LADDER=J('data/balance_tables.json').VELOCITY_LADDER;
const ammoName=Object.fromEntries(A.AMMO.map(a=>[a.id,a.name]));
const barrel=Object.fromEntries(AT.BARRELS.map(b=>[b.id,b]));
const barMult=b=>LADDER**(-(b.velTierMod??0));
const reach=(v,k,t)=>k===0? v*t : Math.log1p(k*v*t)/k;           // level flight: d = ln(1 + k v t) / k
const r1=x=>Math.round(x*10)/10, r0=Math.round;
const rows=[]; const checks=[];
for (const w of W) {
  const bm=B.weapons[w.id]; if(!bm) continue;
  const wa=A.WEAPON_AMMO[w.id]||{}; const atts=AT.WEAPON_ATTS[w.id]||{};
  const bars=(atts.barrel||['basic']).map(id=>barrel[id]).filter(Boolean);
  const def=barrel[atts.barrelDef]||barrel.basic;
  const fast=bars.reduce((a,b)=>barMult(b)>barMult(a)?b:a, def);
  for (const [ammo,route] of Object.entries(bm.ammo)) {
    const p=B.projectiles[route]; const file=route.split('/').pop();
    const t=ttl[file+'.ebx']; if(!t||new Set(t).size!==1) throw new Error('ttl '+file);
    const tr=wa.velocityTreatments?.[ammo];
    let v=w.bulletVel;
    if(tr?.kind==='subsonic-tier') v=w.bulletVel*LADDER**tr.subsonicVelocityTier;
    else if(tr?.subsonicVelocityMps) v=tr.subsonicVelocityMps;
    const dmg=wa.projectileOverrides?.[ammo]?.dmg||w.dmg;
    const last=Math.max(...dmg.map(d=>d.r));
    const k=p.dragPerMeter, life=t[0];
    const vDef=v*barMult(def), vFast=v*barMult(fast);
    const dDef=reach(vDef,k,life), dFast=reach(vFast,k,life);
    // cross-check closed form against the site's own function
    const chk=Math.abs(flightTimeAtDistance({velocityMps:vFast,dragPerMeter:k,gravityMps2:p.gravityMps2},dFast)-life); checks.push(chk);
    rows.push({weapon:w.name,cls:w.cls,ammo:ammoName[ammo]||ammo,projectile:file,life,
      vDef:r0(vDef),barDef:def.name,dDef:r0(dDef),barFast:fast.name,vFast:r0(vFast),dFast:r0(dFast),
      last, ratio:r1(dDef/last), k, g:p.gravityMps2,
      t1935: w.cls==='Sniper Rifle'? flightTimeAtDistance({velocityMps:vFast,dragPerMeter:k,gravityMps2:p.gravityMps2},1935):null});
  }
}
const cols=[['weapon','Weapon'],['cls','Class'],['ammo','Ammo'],['projectile','Projectile file'],['life','Bullet lifetime (s)'],
 ['barDef','Basic barrel'],['vDef','Muzzle velocity, default barrel (m/s)'],['dDef','Max distance before bullet disappears, Basic barrel (m)'],
 ['barFast','Fastest barrel'],['vFast','Muzzle velocity, fastest barrel (m/s)'],['dFast','Max distance before bullet disappears, fastest barrel (m)'],
 ['last','Damage falloff ends at (m)'],['k','Drag k (per m)'],['g','Gravity (m/s2)']];
const q=x=>{x=String(x);return /[",]/.test(x)?'"'+x.replace(/"/g,'""')+'"':x};
writeFileSync(OUT+'/bf6-bullet-lifetime-and-max-distance.csv', [cols.map(c=>q(c[1])).join(','),...rows.map(r=>cols.map(c=>q(r[c[0]])).join(','))].join('\n')+'\n');
console.log('rows',rows.length,'max closed-form vs site error (s)',Math.max(...checks));
console.log('min ratio',Math.min(...rows.map(r=>r.ratio)), rows.filter(r=>r.ratio<5).map(r=>`${r.weapon}/${r.ammo} ${r.dDef}m vs ${r.last}m`).join('; '));
console.log('SNIPERS'); for(const r of rows.filter(r=>r.cls==='Sniper Rifle')) console.log([r.weapon,r.ammo,r.life+'s',r.vDef,r.dDef,r.barFast,r.vFast,r.dFast, r.t1935==null?'':('t@1935='+r.t1935.toFixed(2)+'s')].join(' | '));
console.log('OVERALL MAX', rows.sort((a,b)=>b.dFast-a.dFast).slice(0,5).map(r=>`${r.weapon}/${r.ammo} ${r.dFast}m`).join('; '));
