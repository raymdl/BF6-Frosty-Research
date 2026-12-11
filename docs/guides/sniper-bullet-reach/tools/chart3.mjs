import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
// Writes the SVG charts into ../img; values are the build-table and history-reach results.
const OUT=fileURLToPath(new URL('../img', import.meta.url));
const C={ink:'#191919',ink2:'#666666',grid:'#e7e7e7',axis:'#c2c2c2',bg:'#ffffff'};
const F='font-family="system-ui,-apple-system,Segoe UI,sans-serif"';
const fmt=n=>Math.round(n).toLocaleString('en-US');
const periods=['Launch to Jun 2026','Jun 2026 (1.3.3.0)','Season 5 (2.1.1.0)','10 Nov 2026 (2.1.2.0) to now'];
const S=[
 ['M2010 ESR','#257de0',[1946,1259,1259,1090]],
 ['L115','#f47230',[1836,1248,1248,1081]],
 ['SV-98 / PSR','#00b894',[1856,1208,1208,1048]],
 ['ELR-40','#f2a600',[null,null,1276,1276]],
];
const W=800,H=460,L=80,R=W-150,T=80,B=H-70,dmin=600,dmax=2100;
const x=i=>L+(R-L)*(i+0.5)/periods.length, y=d=>B-(B-T)*(d-dmin)/(dmax-dmin);
let s=`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" ${F}><rect width="100%" height="100%" fill="${C.bg}"/>`;
s+=`<text x="20" y="30" font-size="17" font-weight="600" fill="${C.ink}">Longest possible sniper shot, patch by patch</text>`;
s+=`<text x="20" y="51" font-size="13" fill="${C.ink2}">Extended barrel and Long-Range ammo where the rifle has it, 6 s lifetime. Launch values from EA's 1.3.3.0 notes.</text>`;
for(let v=dmin;v<=dmax;v+=200){ if(v>dmax) break; s+=`<line x1="${L}" x2="${R}" y1="${y(v)}" y2="${y(v)}" stroke="${C.grid}"/><text x="${L-8}" y="${y(v)+4}" font-size="12" fill="${C.ink2}" text-anchor="end">${fmt(v)}${v===2000?' m':''}</text>`; }
periods.forEach((p,i)=>{ const [a,b]=p.includes('(')?[p.slice(0,p.indexOf(' (')),p.slice(p.indexOf('('))]:[p,'']; s+=`<text x="${x(i)}" y="${B+20}" font-size="12" fill="${C.ink2}" text-anchor="middle">${a}</text><text x="${x(i)}" y="${B+36}" font-size="12" fill="${C.ink2}" text-anchor="middle">${b}</text>`; });
const labY=[]; 
S.forEach(([n,c,v],si)=>{ let d=''; v.forEach((val,i)=>{ if(val==null) return; d+=(d?'L':'M')+x(i)+','+y(val); }); s+=`<path d="${d}" fill="none" stroke="${c}" stroke-width="2" stroke-linejoin="round"/>`;
 v.forEach((val,i)=>{ if(val!=null) s+=`<circle cx="${x(i)}" cy="${y(val)}" r="5" fill="${c}" stroke="${C.bg}" stroke-width="2"/>`; }); labY.push([y(v[3]),n,c,v[3]]); });
// first-period value labels
s+=`<text x="${x(0)+10}" y="${y(1946)-8}" font-size="12" fill="${C.ink2}">1,946 m (his record: 1,935 m)</text>`;
labY.sort((a,b)=>a[0]-b[0]); for(let i=1;i<labY.length;i++) if(labY[i][0]-labY[i-1][0]<32) labY[i][0]=labY[i-1][0]+32;
 const over=labY[labY.length-1][0]-(B-14); if(over>0) for(let i=labY.length-1;i>=0;i--){ labY[i][0]-=over; if(i&&labY[i][0]-labY[i-1][0]>=32) break; }
labY.forEach(([yy,n,c,val])=>{ s+=`<circle cx="${R-28}" cy="${yy-6}" r="5" fill="${c}"/><text x="${R-18}" y="${yy-2}" font-size="12.5" fill="${C.ink}">${n}</text><text x="${R-18}" y="${yy+13}" font-size="12" fill="${C.ink2}">${fmt(val)} m</text>`; });
s+='</svg>'; writeFileSync(OUT+'/chart-reach-history.svg',s); console.log('ok');
