// The lock linkages: against Codex's own calculation, against the adder's old tables, and do the parts stay clear of each other? node links_test.mjs
import fs from 'fs'; import { chain, linked, rest, rocker, shut, swing } from './links.js'; import { overlap, toShape, turn, move } from './engine.js';
const J = n => JSON.parse(fs.readFileSync(new URL(n,import.meta.url))), D = J('engine-data.json'), R = J('drive.json'), L = J('links.json');
const W = { even: [7.15,-128.7615,11.281,174.91945], odd: [-7.15,-137.29094,12.07862,187.51318] };
for (const [n,[q,...w]] of Object.entries(W)) { const c = chain(L.chains[n],q); console.log(n,'bar, crank, lift',[c.bar*L.px,c.t,c.lift*L.px].map(x => +x.toFixed(2)),'Codex',w); }
const T = linked(D,R,L), val = (t,th) => { let v = t.at(-1)[2]; for (const [a,b,to] of t) { if (th >= b) v = to; else if (th > a) return v+(to-v)*(th-a)/(b-a); else break; } return v; };
for (const [n,C] of Object.entries(L.chains)) { const f = R.followers[C.cams], s0 = shut(f); let w = [0], hi = 0, lo = 9, A = [0], E = [0];
  for (let th = -3; th < 357; th += 1) { const a = val(T[n],th), b = val(D.cams[n],th); if (Math.abs(a-b) > w[0]) w = [Math.abs(a-b),th,a,b]; hi = Math.max(hi,a); lo = Math.min(lo,a);
    const q = swing(f,R.step,th)-s0, c = chain(C,q), arm = turn(toShape(C.arm),q,0,0,...C.pivot), toe = turn(toShape(C.toearm),-c.t,0,0,...C.G);
    for (const k of C.tops) { const o = overlap(arm,move(toShape(k),c.bar,0)); if (o > A[0]) A = [o,th]; }
    for (const [x0,x1] of [[-900,C.toe[0][0]],[C.toe[0][1],900]]) { const o = overlap(toe,move(toShape([[[x0,L.bar-C.depth],[x1,L.bar-C.depth],[x1,L.bar],[x0,L.bar]]]),c.bar,0)); if (o > E[0]) E = [o,th]; } }
  console.log(n,'segments',T[n].length,'range',lo.toFixed(3),hi.toFixed(3),'most different from old table',w.map(x => +x.toFixed(3)),'arm into bar mm2',A.map(x => +x.toFixed(2)),'toe into bar mm2',E.map(x => +x.toFixed(2))); }

const WL = { sz: [11.7,-210.90218,-6.95344,197.61701], gz: [-7.728,138.72784,-8.7888,93.12213], dz: [-9.4915,171.13839,null,99.95] };      // dz: ours, made to drop Babbage's .34 inch
for (const [n,C] of Object.entries(L.lifts)) { const f = R.followers[C.cams], s0 = rest(C,f,R.step), [q0,...w] = WL[n], c0 = rocker(C,q0); console.log(n,'bar, rocker, drop',[c0.bar*L.px,c0.t,c0.down*L.px].map(x => +x.toFixed(2)),'Codex',w);
  let d = [0], A = [0], E = [0], F = [0], hi = -99, lo = 99;
  for (let th = -3; th < 357; th += 1) { const a = val(T[n],th), b = val(D.cams[n],th); hi = Math.max(hi,a); lo = Math.min(lo,a); if (Math.abs(a-b) > d[0]) d = [Math.abs(a-b),th,a,b];
    const c = rocker(C,swing(f,R.step,th)-s0), arm = turn(toShape(C.arm),swing(f,R.step,th)-s0,0,0,...C.pivot), toe = turn(toShape(C.toearm),-c.t,0,0,...C.G), fork = turn(toShape(C.forkside),-c.t,0,0,...C.G);
    for (const k of C.tops) { const o = overlap(arm,move(toShape(k),c.bar,0)); if (o > A[0]) A = [o,th]; }
    for (const k of C.collarside) { const o = overlap(fork,move(toShape(k),C.G[0],C.G[1]-c.down)); if (o > F[0]) F = [o,th]; }
    if (C.toe) { const [[x0,x1],dp] = C.toe, z = C.top; for (const r of [[[-900,z-C.depth],[x0,z-C.depth],[x0,z],[-900,z]],[[x1,z-C.depth],[900,z-C.depth],[900,z],[x1,z]],[[x0,z-C.depth],[x1,z-C.depth],[x1,z-dp],[x0,z-dp]]]) { const o = overlap(toe,move(toShape([r]),c.bar,0)); if (o > E[0]) E = [o,th]; } } }
  console.log(n,'segments',T[n].length,'range mm',lo.toFixed(2),hi.toFixed(2),'most different from old table',d.map(x => +x.toFixed(2)),'| overlaps mm2: arm/bar',A.map(x => +x.toFixed(2)),'toe/bar',E.map(x => +x.toFixed(2)),'fork/collars',F.map(x => +x.toFixed(2))); }
// The third column's own rockers and lock linkage: does each arm, toe and fork stay in its slot through a whole turn?
for (const [n,C] of Object.entries(L.second.lifts)) { const f = R.followers[C.cams], s0 = rest(C,f,R.step); let A = [0], E = [0], F = [0], hi = -99, lo = 99;
  for (let th = -3; th < 357; th += 1) { const q = swing(f,R.step,th)-s0, c = rocker(C,q), arm = turn(toShape(C.arm),q,0,0,...C.pivot), toe = turn(toShape(C.toearm),-c.t,0,0,...C.G), fork = turn(toShape(C.forkside),-c.t,0,0,...C.G); hi = Math.max(hi,-c.down); lo = Math.min(lo,-c.down);
    for (const k of C.tops) { const o = overlap(arm,move(toShape(k),c.bar,0)); if (o > A[0]) A = [o,th]; }
    for (const k of C.collarside) { const o = overlap(fork,move(toShape(k),C.G[0],C.G[1]-c.down)); if (o > F[0]) F = [o,th]; }
    if (C.toe) { const [[x0,x1],dp] = C.toe, z = C.top; for (const r of [[[-900,z-C.depth],[x0,z-C.depth],[x0,z],[-900,z]],[[x1,z-C.depth],[900,z-C.depth],[900,z],[x1,z]],[[x0,z-C.depth],[x1,z-C.depth],[x1,z-dp],[x0,z-dp]]]) { const o = overlap(toe,move(toShape([r]),c.bar,0)); if (o > E[0]) E = [o,th]; } } }
  console.log('second',n,'range mm',lo.toFixed(2),hi.toFixed(2),'| overlaps mm2: arm/bar',A.map(x => +x.toFixed(2)),'toe/bar',E.map(x => +x.toFixed(2)),'fork/collars',F.map(x => +x.toFixed(2))); }
{ const C = L.second.chains.odd, O = L.chains.odd, f = R.followers[C.cams], s0 = shut(f); let E = [0], d = 0; for (let th = -3; th < 357; th += 1) { const q = swing(f,R.step,th)-s0, c = chain(C,q), toe = turn(toShape(C.toearm),-c.t,0,0,...C.G); d = Math.max(d,Math.abs(c.lift-chain(O,q).lift),Math.abs(c.out-chain(O,q).out));
    for (const [x0,x1] of [[-900,C.toe[0][0]],[C.toe[0][1],900]]) { const o = overlap(toe,move(toShape([[[x0,L.bar-C.depth],[x1,L.bar-C.depth],[x1,L.bar],[x0,L.bar]]]),c.bar,0)); if (o > E[0]) E = [o,th]; } }
  console.log('second lock: differs from the seventh’s by at most',d.toFixed(4),'mm; toe into bar mm2',E.map(x => +x.toFixed(2))); }
