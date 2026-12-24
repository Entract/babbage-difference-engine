// Is it the metal that adds? Change one traced shape, leave every line of code alone, and see what the wheels say. node change_the_metal.mjs
import fs from 'fs'; import { makeEngine, Jam, read } from '../../site/engine.js';
const D = JSON.parse(fs.readFileSync(new URL('../../site/engine-data.json',import.meta.url)));
const rot = (rs,a) => rs.map(r => r.map(([x,y]) => { const t = a*Math.PI/180; return [x*Math.cos(t)-y*Math.sin(t),x*Math.sin(t)+y*Math.cos(t)]; }));
const J = [['nothing changed',{}],['nibs filed off the wheels',{ nib: [] }],['pads filed off the carry levers',{ pad: [] }],['lugs filed off the sectors',{ s_lug: [] }],['lugs filed off the right wheels',{ g_inner: [] }],['right wheels’ lugs moved one tooth (+9)',{ g_inner: rot(D.shapes.g_inner,9) }],['right wheels’ lugs moved one tooth (-9)',{ g_inner: rot(D.shapes.g_inner,-9) }],['sector teeth filed off',{ s_all: [] }]];
for (const [n,ch] of J) { const { Machine } = makeEngine({ ...D, shapes: { ...D.shapes, ...ch } });
  console.log(n.padEnd(42), [[199,1],[125,37]].map(([a,b]) => { const m = new Machine(a,b,{ timing: D.cams }); try { while (m.i < 1440) m.step(); return `${a}+${b}: left ${read(m.l,-1)}, right ${read(m.g,1)}`; } catch (e) { if (!(e instanceof Jam)) throw e; return `${a}+${b}: jam at ${m.crank}, ${e.message}`; } }).join(' | ')); }
