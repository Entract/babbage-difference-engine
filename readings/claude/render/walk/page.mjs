// The web page's own code, run in Node without a screen. Nothing here knows how the engine works: it only loads what the pages load.
import fs from 'fs'; import { register } from 'module'; import { pathToFileURL, fileURLToPath } from 'url'; import path from 'path'; import { createRequire } from 'module';
const here = path.dirname(fileURLToPath(import.meta.url)), { createCanvas } = createRequire(path.join(here,'../package.json'))('@napi-rs/canvas');
export const WEB = pathToFileURL(path.join(here,'../../../../site')+'/'), three = new URL('./vendor/three.module.min.js',WEB).href;
const shim = `export * from ${JSON.stringify(three)}; import * as T from ${JSON.stringify(three)}; export class WebGLRenderer { constructor() { this.xr = {}; this.domElement = {}; } setPixelRatio() {} } export class PMREMGenerator { fromScene() { return {}; } }`, SHIM = 'data:text/javascript,'+encodeURIComponent(shim);
register('data:text/javascript,'+encodeURIComponent(`export const resolve = (s,c,n) => s === 'three' ? { url: ${JSON.stringify(SHIM)}, shortCircuit: true } : n(s,c)`),import.meta.url);
globalThis.document = { createElement: () => createCanvas(300,150) }; globalThis.devicePixelRatio = 1; globalThis.fetch = async n => ({ json: async () => JSON.parse(fs.readFileSync(new URL(n,WEB))) });
export const W = n => import(new URL(n,WEB).href), J = n => JSON.parse(fs.readFileSync(new URL(n+'.json',WEB)));
// the whole engine with its printer, set for a table of sines from 30 degrees on, as table.html sets it
export async function sines(from = 1800) { const { makeColumns } = await W('train.js'), { makeOutput } = await W('printer.js'), { linked, linked2 } = await W('links.js'), { setup, sine, through } = await W('sums.js'), D = J('engine-data'), V = J('drive'), L = J('links');
  const Columns = makeColumns(D,undefined,makeOutput(D,J('printer'),J('printer-cams'),{ paper: J('printer-paper'), punch: J('printer-punch'), table: J('printer-table'), clutch: J('clutch') })), start = setup(through([...Array(8).keys()].map(i => sine(from+i,30))),0n,8,10n**31n).map(v => String(v).padStart(31,'0'));
  return { m: new Columns(start,{ timing: linked(D,V,L), timing2: linked2(D,V,L), size: 31 }), start, truth: n => String(sine(from+n,30)).padStart(31,'0') }; }
