// The whole check in one go: what holds every part up, is there something in every hole, does anything run into anything, is any shape inside out?
// node check.mjs [FOLDER]      about four minutes. Needs Node and the .NET 9 SDK. Everything it writes goes into FOLDER (a temporary one if none is given)
// ROWS=folder with rows.bin from render/walk/rows.mjs: takes the moments from there instead of running the engine. ONLY=words: the crossing check looks at those parts only
// Broken engines, which must be caught (see dump.mjs): LEAVE='^stop_rail$' node check.mjs      PUSH='^zero_bar$:0,3,0' ONLY='^zero_bar$' node check.mjs
import fs from 'fs'; import os from 'os'; import path from 'path'; import { spawn } from 'child_process'; import { fileURLToPath } from 'url';
const H = path.dirname(fileURLToPath(import.meta.url)), OUT = path.resolve(process.argv[2] ?? fs.mkdtempSync(path.join(os.tmpdir(),'held-'))), t0 = Date.now(), wrong = [];
const run = (cmd, args, env = {}) => new Promise((ok,no) => { let s = ''; const p = spawn(cmd,args,{ cwd: H, env: { ...process.env, ...env }, stdio: ['ignore','pipe','pipe'] }); p.stdout.on('data',d => s += d); p.stderr.on('data',d => s += d); p.on('close',c => c ? no(Error(s.slice(-1500))) : ok(s)); });
// these are open on purpose: the inner end of a barrel, the lifting ring of a latch, and twelve windows between the spokes of print wheels that look like bores
const OPEN = { 'Barrel of the ink spring': 1, 'Drop latch, 2Z': 2, 'Print wheel': 12 };
fs.mkdirSync(path.join(OUT,'src'),{ recursive: true }); for (const f of ['held.cs','held.csproj']) fs.copyFileSync(path.join(H,f),path.join(OUT,'src',f));      // built there, so that nothing is left here
await run('dotnet',['build',path.join(OUT,'src','held.csproj'),'-c','Release','-o',path.join(OUT,'bin'),'-p:UseSharedCompilation=false','-nodeReuse:false']); console.log((await run('node',['--max-old-space-size=3000','dump.mjs',OUT,...(process.env.ROWS ? [process.env.ROWS] : [])])).trim());
const dll = path.join(OUT,'bin','held.dll'), [held,holes,cross,inside] = await Promise.all([run('dotnet',[dll,OUT,'held','1']),run('dotnet',[dll,OUT,'holes']),run('dotnet',[dll,OUT,'cross','.3'],{ BASE: path.join(H,'joints.tsv') }),run('node',['inside_out.mjs',OUT])]);
const say = (what, n, list) => { console.log(`${what}: ${n}`); if (n) { for (const l of list.slice(0,12)) console.log('  '+l.trim()); wrong.push(`${what}: ${n}`); } }, lines = (s, r) => s.split('\n').filter(l => r.test(l));
console.log(lines(held,/hang together/)[0].split(';')[1].split(',')[0].trim()); say('groups with nothing to hold them',+held.match(/(\d+) groups do not/)[1],lines(held,/^LOOSE/));
const empty = lines(holes,/^EMPTY/).filter(l => { const [,n,k] = l.match(/^EMPTY (.+?): r [\d.]+, (\d+) of/); return +k > (OPEN[n] ?? 0); }); console.log(holes.split(',')[0].trim()+', '+Object.values(OPEN).reduce((a,b) => a+b)+' of them open on purpose'); say('other holes with nothing in them',empty.length,empty);
const news = lines(cross,/ mm (moves|still) /); console.log(`${fs.readFileSync(path.join(H,'joints.tsv'),'utf8').trim().split('\n').length} pairs of names share space on purpose: shafts in their wheels, screws in their threads (joints.tsv)`); say('other pairs that run into each other',news.length,news);
const turned = lines(inside,/^ {2}\S/); say('shapes that are inside out',turned.length,turned);
console.log(wrong.length ? 'WRONG: '+wrong.join('; ') : 'right',`(${((Date.now()-t0)/1000).toFixed(0)} s)`); process.exit(wrong.length ? 1 : 0);
