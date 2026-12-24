// What turns the shafts: strokes and times from the lengths, against the museum's table; do the teeth stay out of each other, and how much play have they? node turns_test.mjs
import fs from 'fs'; import { linked, rest, swing, turner } from './links.js'; import { makeEngine, overlap, toShape, turn, move } from './engine.js';
const J = n => JSON.parse(fs.readFileSync(new URL(n+'.json',import.meta.url))), D = J('engine-data'), R = J('drive'), L = J('links'), { value } = makeEngine(D), T = linked(D,R,L);
for (const [n,C] of Object.entries(L.turns)) { const f = R.followers[C.cams], s0 = turner(C,rest(C,f,R.step)), seg = toShape(C.segment), rk = toShape(C.rack); let lo = 9e9, hi = -9e9, d = [0], O = [0], dip = 0;
  const free = (q, a) => overlap(turn(seg,a),move(rk,q,0)); let play = [9,0];
  for (let th = 0; th < 360; th += 1) { const v = value(n,th,T), m = value(n,th,D.museum), c = turner(C,swing(f,R.step,th)); lo = Math.min(lo,v); hi = Math.max(hi,v); if (Math.abs(v-m) > d[0]) d = [Math.abs(v-m),th,v,m];
    const x = c.slide-s0.slide, a = c.turn-s0.turn, o = free(x,a); if (o > O[0]) O = [o,th]; dip = Math.max(dip,Math.abs(c.tilt));
    if (th%12 === 0) { const go = s => { let k = 0; while (k < 3 && free(x,a+s*(k+.05)) < .15) k += .05; return k; }, w = go(1)+go(-1); play = [Math.min(play[0],w),Math.max(play[1],w)]; } }
  console.log(n.padEnd(4),`turns ${lo.toFixed(1)} to ${hi.toFixed(1)} degrees in ${T[n].length} pieces; most different from the museum's times by ${d[0].toFixed(1)} at crank ${d[1]}; teeth share at most ${O[0].toFixed(2)} mm2 at ${O[1]}; play ${play.map(x => x.toFixed(2))} degrees; link tilts ${dip.toFixed(1)}`); }
