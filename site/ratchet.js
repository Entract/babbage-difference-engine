// The ratchet between the handle and the crank's shaft (A/159). The case turns with the handle and carries a sprung pawl; the toothed wheel is keyed to the shaft.
// Two rules only: metal can't share space, and the spring presses the pawl inwards. Nothing here says which way is forward. Outlines from ratchet.json.
import { Jam, overlap, toShape, turn } from './engine.js';
export function makeRatchet(R, { spring = true } = {}) {
  const wheel = toShape(R.wheel[0]), pawl = toShape(R.pawl[0]), room = toShape([R.case[0][0]]), size = overlap(pawl,pawl), [px,py] = R.pivot, TOL = .12, STEP = .05, D = 1/20;
  // seen from the handle, the wheel stands `back` degrees ahead. tilt: how far the pawl is swung out
  const at = p => turn(pawl,p,px,py), meets = (g, p) => overlap(at(p),turn(wheel,g)), inside = p => size-overlap(at(p),room);
  const rest = inside(0), most = (() => { let t = 0; while (t < 30 && inside(-t) < rest+.6) t += STEP; return t; })();      // until its back meets the case
  class Ratchet { constructor() { this.back = 0; this.tilt = 0; this.clicks = 0; this.shaft = 0; while (this.tilt < most && meets(0,-this.tilt) > TOL) this.tilt += STEP; this.settle(); }
    get handle() { return this.shaft-this.back; }
    settle() { if (spring) while (this.tilt > 0 && meets(this.back,-(this.tilt-STEP)) <= TOL) this.tilt = Math.max(0,this.tilt-STEP); }
    // move the handle by d degrees. The pawl gives way if a small swing frees it (a face steeper than about ten to one holds it); if not, the wheel has to go along
    move(d) { const n = Math.max(1,Math.round(Math.abs(d)/D)), s = d/n; for (let i = 0; i < n; i++) { const was = this.tilt; let b = this.back-s, t = this.tilt; while (meets(b,-t) > TOL && t < Math.min(most,this.tilt+.6)) t += STEP;
        if (meets(b,-t) > TOL) { if (s < 0 && t >= most) throw new Jam('the pawl can’t get out of the way',{ part: 'ratchet' }); this.shaft += s; continue; }
        this.back = b; this.tilt = t; this.settle(); if (was-this.tilt > 1) this.clicks++; } return this; } }
  return Object.assign(Ratchet,{ most }); }
