// When may the carry drive start, and how may the arms be set on it? node carry_window.mjs tables.json   ({name: {timing, late}})
// Prints when each carry lands: a first pass that misses can be hidden by the second pass (about 52 degrees later).
import fs from 'fs'; import { makeEngine, Jam, read } from '../../site/engine.js';
const { Machine } = makeEngine({ ...JSON.parse(fs.readFileSync(new URL('../../site/engine-data.json',import.meta.url))), OUT: 6.2 });
for (const [n,{ timing, late }] of Object.entries(JSON.parse(fs.readFileSync(process.argv[2])))) { const r = [[199,1],[995,7],[903,847]].map(([a,b]) => { try { const m = new Machine(a,b,{ timing, late }); let last = '', at = []; while (m.i < 1440) { m.step(); const v = read(m.l,-1); if (v !== last && m.i > 288) at.push(m.i/4); last = v; } return (+last === (a+b)%1000 ? 'ok' : 'WRONG '+last)+' carries at '+at.slice(0,3).join(', '); } catch (e) { if (!(e instanceof Jam)) throw e; return `${e.message} ${m_(e)}`; } }); console.log(n.padEnd(26), r.join(' | ')); }
function m_(e) { return e.where?.crank ?? ''; }
