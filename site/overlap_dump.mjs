// Random pairs of flat shapes, many with level edges that touch or nearly touch, for overlap_check.py to compare with shapely.
import { overlap, toShape } from './engine.js'; let s = 7; const r = () => (s = (s*16807)%2147483647)/2147483647, out = [];
const box = l => { const x = Math.round(r()*8), y = Math.round(r()*8), w = 1+Math.round(r()*6), h = 1+Math.round(r()*6); return [[x,y],[x+w,y],[x+w,y+h],[x,y+h]]; }, blob = () => { const n = 5+Math.floor(r()*9), x = r()*8, y = r()*8; return Array.from({ length: n },(_,i) => { const a = 2*Math.PI*i/n, q = 1+4*r(); return [x+q*Math.cos(a), y+q*Math.sin(a)]; }); };
const tilt = (p, a) => p.map(([x,y]) => [x*Math.cos(a)-y*Math.sin(a), x*Math.sin(a)+y*Math.cos(a)]);
for (let i = 0; i < 4000; i++) { const a = i%2 ? box() : blob(), b = i%4 < 2 ? box() : tilt(box(),(r()-.5)*.02); out.push([a,b,overlap(toShape([a]),toShape([b]))]); }
console.log(JSON.stringify(out));
