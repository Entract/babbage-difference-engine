// The sums that the first engine, written in Python, was tested with: does the page's engine get them right, with the timing it really uses (the cams, through their metal links)? node test.mjs [i/n]
// Broken engines are tried in links_faults.mjs, train_faults.mjs and metal_test.mjs.
import fs from 'fs'; import { makeEngine, Jam, stats, read } from './engine.js'; import { linked } from './links.js';
const J = n => JSON.parse(fs.readFileSync(new URL(n+'.json',import.meta.url))), D = J('engine-data'), { Machine } = makeEngine(D), timing = linked(D,J('drive'),J('links')), part = process.argv.find(x => /^\d+\/\d+$/.test(x))?.split('/').map(Number) ?? [0,1];
const sums = ['../../../plan/sources/de2/clean/claude/','../readings/claude/'].map(p => new URL(p+'crank-test-sums.json',import.meta.url)).find(p => fs.existsSync(p)), LIST = JSON.parse(fs.readFileSync(sums));      // the second place is the public copy's
let ok = 0, tot = 0, steps = 0; const t0 = performance.now();
for (const [i,[a,b,n]] of LIST.entries()) { if (i%part[1] !== part[0]) continue; let got = [];
  try { const m = new Machine(a,b,{ timing }); for (let k = 1; k <= n; k++) { while (m.i < k*1440) { m.step(); steps++; } got.push([read(m.l,-1),read(m.g,1)]); } } catch (e) { if (!(e instanceof Jam)) throw e; got = 'JAM '+e.message; }
  const good = typeof got === 'string' ? 0 : got.filter((x,k) => +x[0] === (a+b*(k+1))%1000 && +x[1] === b).length; ok += good; tot += n; if (good !== n) console.log('WRONG',a,b,n,got); }
console.log(`turns right ${ok} of ${tot}; ${((performance.now()-t0)/steps*1440).toFixed(0)} ms a turn, ${stats.calls} overlaps`); process.exit(+(ok !== tot));
