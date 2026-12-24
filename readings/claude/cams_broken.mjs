// Full traced cam set with one shaft turned out of step. node cams_broken.mjs <i/n> [far]. `far` pushes the shafts that 6 degrees did not upset, over two turns. Needs web/engine-data.json.
import fs from 'fs'; import { makeEngine, Jam, read } from '../../site/engine.js';
const D = JSON.parse(fs.readFileSync(new URL('../../site/engine-data.json',import.meta.url))), { Machine } = makeEngine(D), N = D.cams;
const S = [[199,1],[200,5],[0,99],[995,7]], name = { odd:'odd locks', even:'even locks', dz:'lever lift', sz:'sector lift', gz:'figure wheel lift', arm:'drive arm', T:'restoring arm', a:'lever reset', c:'carry shaft' };
const roll = (t,d) => { const R = t.map(([a,b,v]) => [a+d,b+d,v]); return R.map(([a,b,v]) => a >= 360 ? [a-360,b-360,v] : b <= 0 ? [a+360,b+360,v] : [a,b,v]).sort((p,q) => p[0]-q[0]); };
const J = [['CONTROL',null,0]]; for (const k of Object.keys(name)) if (N[k] && k !== 'c') for (const d of [-6,6]) J.push([`${name[k]} ${d > 0 ? 'late' : 'early'} 6`,k,d]);
if (process.argv[3] === 'far') { J.length = 0; for (const [k,ds] of [['sz',[-12,-20]],['dz',[12,20]],['gz',[-12,12,-25,25]],['a',[-15,15,-30,30]]]) for (const d of ds) J.push([`${name[k]} ${d > 0 ? 'late' : 'early'} ${Math.abs(d)}`,k,d]); }
// `borrowed`: how far may the four shafts still on half-turn copies start early or late?
if (process.argv[3] === 'borrowed') { J.length = 0; for (const k of ['even','arm','T','gz']) for (const d of [-5,-4,-3,-2,-1,1,2,3,4,5]) J.push([`${name[k]} ${d > 0 ? 'late' : 'early'} ${Math.abs(d)}`,k,d]); }
const turns = process.argv[3] === 'far' ? 2 : 1, [p,n] = (process.argv[2] ?? '0/1').split('/').map(Number);
for (const [i,[nm,k,d]] of J.entries()) if (i%n === p) {
  const out = S.map(([a,b]) => { try { const m = new Machine(a,b,{ timing: k ? { ...N, [k]: roll(N[k],d) } : N }); while (m.i < 1440*turns) m.step(); const r = [read(m.l,-1),read(m.g,1)]; return +r[0] === (a+b*turns)%1000 && +r[1] === b ? 'ok' : 'WRONG '+r; } catch (e) { if (!(e instanceof Jam)) throw e; return 'jam '+e.message.slice(0,60); } });
  console.log(nm.padEnd(28), out.every(x => x === 'ok') ? 'NOT NOTICED' : 'noticed', '|', out.join(' | '));
}
