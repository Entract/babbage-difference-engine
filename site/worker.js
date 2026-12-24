// Runs the contact engine away from the page, so the picture stays smooth. Works a little ahead of the crank.
import { makeEngine, Jam, read } from './engine.js'; import { altered, METAL } from './metal.js'; import { linked } from './links.js';
let base = 10, E, D, m = null, goal = 0, id = 0, busy = false;
const ready = Promise.all(['engine-data','drive','links'].map(n => fetch(n+'.json').then(r => r.json()))).then(([d,v,l]) => { D = d; D.cams = linked(d,v,l); D.keyed = linked(d,v,l,6);      // the locks' movements come through the metal links; the rest from the cams' own tables
  E = { '': makeEngine(d) }; postMessage({ ready: true, V: d.V_, D: d.D_, C1: d.C1, OUT: d.OUT, SEAT: d.SEAT }); });
const frame = () => ({ i: m.i, l: [...m.l], g: [...m.g], s: [...m.s], v: [...m.v], now: m.now, read: [read(m.l,-1,base), read(m.g,1,base)] });
function pump() {
  if (!m) { busy = false; return; } const out = [], t = performance.now(); let jam = null;
  try { while (m.i < goal && performance.now()-t < 40) { m.step(); out.push(frame()); } } catch (e) { if (!(e instanceof Jam)) throw e; jam = { message: e.message, ...e.where }; out.push(frame()); }
  if (out.length || jam) postMessage({ id, frames: out, jam }); if (jam) { m = null; busy = false; return; }
  if (m.i < goal) setTimeout(pump); else busy = false;
}
const rules = { late: t => { t.even = t.even.map(([a,b,v]) => a > 73 && a < 160 ? [a+8,b+8,v] : [a,b,v]); }, reset: t => { t.a = [[294,295,0]]; } };      // late: the lock leaving before the carry
onmessage = async ({ data: q }) => {
  await ready;
  if (q.start) { const t = structuredClone(D[q.fault === 'key' ? 'keyed' : q.timing]); if (rules[q.fault]) rules[q.fault](t); id = q.id; goal = 0; base = METAL[q.metal || ''].base || 10;
    const e = E[q.metal || ''] ??= makeEngine(altered(D,q.metal)); m = new e.Machine(q.left, q.right, { timing: t, levers: q.fault === 'units' ? [0] : q.fault === 'tens' ? [1] : [0,1] }); postMessage({ id, frames: [frame()], first: true }); }
  if (q.goal !== undefined && q.id === id) { goal = q.goal; if (!busy && m) { busy = true; pump(); } }
};
