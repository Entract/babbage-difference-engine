"""Do the traced teeth mesh, and does the layout as drawn jam (Swade 3.6)?"""
from latch_test import *
R_ = (np.array([3752.41,6631.23])-O)/S; TH = float(np.degrees(np.arctan2(R_[1],R_[0]))); RUNS = [[-155.5+9*k for k in range(12)],[-38.5+9*k for k in range(12)]]
hub = Point(0,0).buffer(551.5/S,128)
sec_teeth = unary_union([hub]+[tooth(a) for r in RUNS for a in r])                       # as drawn, about its own axis
at = lambda g, c: affinity.translate(g, *c)
if __name__ == '__main__':
    print('=== mesh  axis distance px', round(float(np.hypot(*R_))*S,1), 'line angle', round(TH,2))
    ws = np.arange(0,9,1.)
    for w in ws:
        ov = [(rot(teeth,w).intersection(at(rot(sec_teeth,-w+e),R_)).area, e) for e in np.arange(-1.5,1.51,.1)]
        m = min(ov); fr = [e for o, e in ov if o <= TOL]; print(f' wheel {w}: least overlap {m[0]:.3f} mm2 at {m[1]:.1f}; free play {(round(float(max(fr)-min(fr)),1)) if fr else None}')
    # as drawn: left wheel is driven clockwise from 9 towards 0; does the claw give way?
    a = 0.; res = None
    for w in np.arange(-9,.01,.1):
        g = rot(nib,w); o = g.intersection(rot(claw,a,W))
        if o.area > TOL:
            b = [push(g, claw, W, a, s, 8) for s in (1,-1)]; res = (round(float(w),1), b); break
    print(' layout as drawn, wheel turning clockwise from 9: nib meets claw at', res)
    ph = [round(float(w),1) for w in np.arange(-45,45,.5) if rot(nib,w).intersection(claw).area > TOL]; print(' wheel angles where a nib overlaps the resting claw:', ph[:1], ph[-1:])
