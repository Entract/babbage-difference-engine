// Where every part of the tray table stands, from one row of tray.js. The picture and the collision check both use this, so what is checked is what is shown.
import { ROW, tip } from './tray.js';
export const asRow = r => Object.fromEntries(ROW.map((k,i) => [k,r[i]]));
// leaf…: a leaf spring bends as far as the lug that presses on its eye goes: 19 mm below the catch's axis and 36 above the spring's foot; 11.7 and 30 at the trips
// turn: degrees, seen from the left end of the engine, plus = anticlockwise in a frame with y up. dx: to the front, dw: along the engine to the right, dy: up
export function place(T, s) { const N = T.teeth, a7 = s.a3*N.B3/N.U7, a4 = s.a3*N.B3/N.W4, g2 = s.a3*N.B3/N.S2, col = s.a6*T.mm.col, lev = lin(T.lever,s.th,.25), slide = -s.sh, at = (turn = 0, dx = 0, dw = 0, dy = 0) => ({ turn, dx, dw, dy });
  return { fixed: at(), cam: at(s.th), lever: at(lev), e: at(0,-s.e), f: at(0,-s.f), rockB: at(s.pB,-s.e), rockA: at(s.pA,-s.e), hookL: at(s.hL), hookC: at(s.hC), runL: at(s.rL), runC: at(s.rC), leafL: at(-s.hL*.527), leafC: at(-s.hC*.527), leafA: at(s.tA*.39), leafB: at(s.tB*.39), A3: at(-s.a3), A6: at(s.a6), A3arm: at(T.end3-s.a3), A6arm: at(s.a6-T.end6), A4: at(a4), A7: at(a7), A7x: at(a7,0,-col), S2: at(-g2), lugs: at(-g2+LUG(T)), M2: at(-s.a6*N.B3/N.M2),
    tripA: at(-s.tA), tripB: at(-s.tB), stop: at(-s.st), clutch: at(s.th,0,-slide), levV: at(Math.asin(slide/(T.centre.C4[1]-T.centre.V[1]))*180/Math.PI*-1), dx: at(0,0,-col), big: at(0,-s.a3*T.mm.big,-col), small: at(0,-s.a3*T.mm.small,-col), K1: at(col/(T.mm.col*180/Math.PI)*180/Math.PI), trough: at(tip(s.fell)) }; }
const lin = (t, x, d) => { x = (x/d)%t.length; const i = Math.floor(x); return t[i]+(t[(i+1)%t.length]-t[i])*(x-i); };
// where the lug of the winding wheel stands at the top of a page. printer_table.py finds it: just ahead of the clutch's lug at the moment the ramps part them, less the few degrees the weight then draws the wheel back
export const LUG = T => T.clutch.seat;
