// The contact engine turns the crank, and its state is written down once for every degree: the same rows of numbers the worker sends to the page.
// node rows.mjs OUTDIR TURNS      writes rows.bin and rows.json; a run that was stopped starts again from the beginning
import fs from 'fs'; import path from 'path'; import { W, sines } from './page.mjs';
const [OUT,TURNS] = [process.argv[2],Number(process.argv[3] ?? 30)], { pack } = await W('frames.js'), { m, start, truth } = await sines(), t0 = performance.now(); fs.mkdirSync(OUT,{ recursive: true });
const f = fs.openSync(path.join(OUT,'rows.bin'),'w'); let width = 0, rows = 0; const put = () => { const r = pack(m); width = r.byteLength; fs.writeSync(f,Buffer.from(r.buffer,r.byteOffset,r.byteLength)); rows++; }; put(); const reads = [m.read.slice()], kind = pack(m).constructor.name;
for (let n = 1; n <= TURNS; n++) { for (let d = 0; d < 360; d++) { for (let k = 0; k < 4; k++) m.step(); put(); } reads.push(m.read.slice()); let same = 0; while (same < 31 && reads[n][0][same] === truth(n)[same]) same++; console.log(n,m.read[0],'the true sine to',same-1,'decimals',((performance.now()-t0)/1000).toFixed(0)+' s'); fs.writeFileSync(path.join(OUT,'rows.json'),JSON.stringify({ kind, width, rows, step: 4, start, turns: n, reads })); }
fs.closeSync(f);
