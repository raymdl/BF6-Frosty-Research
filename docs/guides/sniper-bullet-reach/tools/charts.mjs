import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
// Writes the SVG charts into ../img; values are the build-table and history-reach results.
const OUT=fileURLToPath(new URL('../img', import.meta.url));
const C={s1:'#257de0',s2:'#f47230',s3:'#00b894',ink:'#191919',ink2:'#666666',grid:'#e7e7e7',axis:'#c2c2c2',bg:'#ffffff'};
const F='font-family="system-ui,-apple-system,Segoe UI,sans-serif"';
const fmt=n=>Math.round(n).toLocaleString('en-US');
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');

// Chart 1: longest possible shot, current build
const rows=[
 ['ELR-40 (all ammo)',1174,1276],
 ['M2010 ESR, Long-Range',1007,1090],
 ['L115, Long-Range',998,1081],
 ['Interdictor, Long-Range',994,1076],
 ['SV-98 / PSR, Long-Range',966,1048],
 ['M2010 ESR / Mini Scout, other ammo',809,869],
 ['L115, other ammo',802,863],
 ['Interdictor, other ammo',799,859],
 ['SV-98 / PSR, other ammo',779,839],
 ['VSSM, Range Pen / Long-Range',756,null],
];
{
 const W=800, L=250, R=W-70, top=92, rowH=34, bh=11, max=1400;
 const H=top+rows.length*rowH+40; const x=v=>L+(R-L)*v/max;
 let s=`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" ${F}><rect width="100%" height="100%" fill="${C.bg}"/>`;
 s+=`<text x="20" y="30" font-size="17" font-weight="600" fill="${C.ink}">Longest possible shot before the bullet disappears</text>`;
 s+=`<text x="20" y="51" font-size="13" fill="${C.ink2}">Build 2.1.3.0. Distance covered in the bullet's lifetime (6 s; VSSM 7 s), level flight.</text>`;
 // legend
 s+=`<rect x="20" y="64" width="12" height="12" rx="2" fill="${C.s1}"/><text x="38" y="75" font-size="13" fill="${C.ink2}">Basic barrel</text>`;
 s+=`<rect x="130" y="64" width="12" height="12" rx="2" fill="${C.s2}"/><text x="148" y="75" font-size="13" fill="${C.ink2}">Extended barrel (+25% velocity)</text>`;
 const gBottom=top+rows.length*rowH;
 for(let v=0;v<=max;v+=200){ s+=`<line x1="${x(v)}" x2="${x(v)}" y1="${top-6}" y2="${gBottom}" stroke="${v?C.grid:C.axis}" stroke-width="1"/>`;
  s+=`<text x="${x(v)}" y="${gBottom+18}" font-size="12" fill="${C.ink2}" text-anchor="middle">${fmt(v)}${v===max?' m':''}</text>`; }
 rows.forEach(([n,a,b],i)=>{ const y=top+i*rowH+4;
  s+=`<text x="${L-10}" y="${y+bh+5}" font-size="13" fill="${C.ink}" text-anchor="end">${esc(n)}</text>`;
  const bar=(v,yy,c)=>`<path d="M${x(0)},${yy} H${x(v)-4} a4,4 0 0 1 4,4 V${yy+bh-4} a4,4 0 0 1 -4,4 H${x(0)} Z" fill="${c}"/><text x="${x(v)+6}" y="${yy+bh-1}" font-size="12" fill="${C.ink2}">${fmt(v)}</text>`;
  s+=bar(a,y,C.s1); if(b) s+=bar(b,y+bh+2,C.s2); });
 s+='</svg>'; writeFileSync(OUT+'/chart-max-distance.svg',s);
}

// Chart 2: distance vs time, M2010 ESR Extended + Long-Range, three builds
{
 const W=800,H=440,L=80,R=W-190,T=70,B=H-60, tmax=8, dmax=2500;
 const x=t=>L+(R-L)*t/tmax, y=d=>B-(B-T)*d/dmax;
 const series=[
  ['Oct 2025 (before 1.3.3.0)',1000,0.001,C.s1],
  ['Build 2.1.1.0',950,0.002,C.s2],
  ['Build 2.1.3.0 (now)',950,0.0025,C.s3],
 ];
 const d=(v,k,t)=>Math.log1p(k*v*t)/k;
 let s=`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" ${F}><rect width="100%" height="100%" fill="${C.bg}"/>`;
 s+=`<text x="20" y="30" font-size="17" font-weight="600" fill="${C.ink}">Why the record stops near 1,935 m: the 6-second lifetime</text>`;
 s+=`<text x="20" y="51" font-size="13" fill="${C.ink2}">M2010 ESR, Extended barrel, Long-Range ammo. Distance travelled against time; dotted = if the bullet were not deleted.</text>`;
 for(let v=0;v<=dmax;v+=500){ s+=`<line x1="${L}" x2="${R}" y1="${y(v)}" y2="${y(v)}" stroke="${v?C.grid:C.axis}"/><text x="${L-8}" y="${y(v)+4}" font-size="12" fill="${C.ink2}" text-anchor="end">${fmt(v)}${v===dmax?' m':''}</text>`; }
 for(let t=0;t<=tmax;t+=1){ s+=`<text x="${x(t)}" y="${B+18}" font-size="12" fill="${C.ink2}" text-anchor="middle">${t}${t===tmax?' s':''}</text>`; }
 s+=`<text x="${(L+R)/2}" y="${B+40}" font-size="12" fill="${C.ink2}" text-anchor="middle">Time since the shot (seconds)</text>`;
 // reference lines: records
 const ref=(v,label,lx,anchor)=>`<line x1="${L}" x2="${R}" y1="${y(v)}" y2="${y(v)}" stroke="${C.ink2}" stroke-width="1" stroke-dasharray="2 3"/><text x="${lx}" y="${y(v)-6}" font-size="12" fill="${C.ink}" text-anchor="${anchor}" stroke="${C.bg}" stroke-width="5" paint-order="stroke" stroke-linejoin="round">${label}</text>`;
 let refs=ref(1935,'1,935 m: his record (Oct 2025)',L+6,'start')+ref(1245,'~1,245 m: his quoted maximum after June 2026',x(6)-8,'end');
 // lifetime line
 s+=`<line x1="${x(6)}" x2="${x(6)}" y1="${T-6}" y2="${B}" stroke="${C.ink}" stroke-width="1.5"/><text x="${x(6)-6}" y="${T+6}" font-size="12" fill="${C.ink}" text-anchor="end">bullet deleted at 6 s</text>`;
 const path=(v,k,t0,t1)=>{let p='';for(let i=0;i<=80;i++){const t=t0+(t1-t0)*i/80;p+=(i?'L':'M')+x(t).toFixed(1)+','+y(d(v,k,t)).toFixed(1);}return p;};
 const labY=series.map(([n,v,k])=>y(d(v,k,tmax))); for(let i=1;i<labY.length;i++) if(labY[i]-labY[i-1]<40) labY[i]=labY[i-1]+40;
 series.forEach(([n,v,k,c],i)=>{
  s+=`<path d="${path(v,k,6,tmax)}" fill="none" stroke="${c}" stroke-width="2" stroke-dasharray="2 4" stroke-linecap="round"/>`;
  s+=`<path d="${path(v,k,0,6)}" fill="none" stroke="${c}" stroke-width="2" stroke-linejoin="round"/>`;
  const v6=d(v,k,6); s+=`<circle cx="${x(6)}" cy="${y(v6)}" r="5" fill="${c}" stroke="${C.bg}" stroke-width="2"/>`;
  const ly=labY[i];
  s+=`<text x="${R+10}" y="${ly-2}" font-size="12.5" fill="${C.ink}">${n}</text><text x="${R+10}" y="${ly+14}" font-size="12" fill="${C.ink2}">${fmt(v6)} m at 6 s</text>`;
 });
 s+=refs; s+='</svg>'; writeFileSync(OUT+'/chart-reach-by-build.svg',s);
}
console.log('ok');
