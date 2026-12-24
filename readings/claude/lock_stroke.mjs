// Does the lock's drawn stroke remove the 1 degree delay? node lock_stroke.mjs tables.json   ({name: {out, timing}}; out = mm the lock is withdrawn)
import fs from 'fs'; import { makeEngine, Jam, read } from '../../site/engine.js';
const raw = fs.readFileSync(new URL('../../site/engine-data.json',import.meta.url)), S = [[199,1],[995,7],[903,847],[0,37],[0,999],[123,456]], E = {};
for (const [n,{ out, timing }] of Object.entries(JSON.parse(fs.readFileSync(process.argv[2])))) {
  const { Machine } = E[out] ??= makeEngine({ ...JSON.parse(raw), OUT: out });
  const r = S.map(([a,b]) => { try { const m = new Machine(a,b,{ timing }); while (m.i < 1440) m.step(); return +read(m.l,-1) === (a+b)%1000 && +read(m.g,1) === b ? 'ok' : `WRONG ${read(m.l,-1)}`; } catch (e) { if (!(e instanceof Jam)) throw e; return `JAM ${e.where?.crank} ${e.message.slice(0,44)}`; } });
  console.log(n.padEnd(38), r.every(x => x === 'ok') ? 'ALL SIX RIGHT' : [...new Set(r)].join(' | ')); }
