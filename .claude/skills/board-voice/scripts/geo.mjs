// Эцсийн зураг (зураас, өнгө) git HEAD-тэй (эсвэл BASE=<cue тавихын өмнөх json>) ижил эсэх: cue тавихад зураг өөрчлөгдөх ёсгүй.
import { readFileSync } from 'node:fs'; import { execSync } from 'node:child_process'; import { tmpdir } from 'node:os'; import { fileURLToPath } from 'node:url';
const R = fileURLToPath(new URL('../../../../', import.meta.url)), W = (process.env.BV_WORK || `${tmpdir()}/board-voice-${process.getuid()}`) + '/';
const [p, ...ids] = process.argv.slice(2); if (!p) { console.error('хичээл: курс/weekNN [самбар …]'); process.exit(2); }
process.chdir(R); const { planBoard } = await import(R + 'src/engine/plan.js');
const pts=(b,l)=>planBoard(b,l).filter(i=>i.kind==='stroke').map(i=>({c:i.color,w:i.width,p:i.points}));
{
 const N=JSON.parse(readFileSync(`public/lessons/${p}.json`)),O=JSON.parse(process.env.BASE?readFileSync(process.env.BASE):execSync(`git show HEAD:public/lessons/${p}.json`,{maxBuffer:1e8}));
 for(const b of N.boards){const a=pts(O.boards.find(x=>x.id===b.id),O),c=pts(b,N);
  const box=s=>{const x=s.p.map(q=>q[0]),y=s.p.map(q=>q[1]);return [Math.min(...x),Math.min(...y),Math.max(...x),Math.max(...y)]};
  const cb=c.map(s=>({c:s.c,w:s.w,b:box(s)}));let worst=0,miss=0,cm=0;
  for(const s of a){const B=box(s);let best=null,d=1e9;for(const t of cb){if(t.u)continue;const e=Math.max(...B.map((v,i)=>Math.abs(v-t.b[i])));if(e<d){d=e;best=t}}
   if(!best){miss++;continue}best.u=1;worst=Math.max(worst,d);if(best.c!==s.c||best.w!==s.w)cm++}
  if(a.length!==c.length||worst>12||cm)console.log(p,b.id,'зураас',a.length,c.length,'шилжилт',worst.toFixed(1),'өнгө зөрсөн',cm)}}
console.log('зургийн тулгалт дууслаа');
