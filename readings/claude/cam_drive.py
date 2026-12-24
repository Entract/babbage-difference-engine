"""The traced cams drive the restoring arms of the adder (t-127). Replaces one row of timing.py by metal.
The adder's giving column is ODD. Swade p. 159: odd and even circular-motion cams differ only by a turn on the shaft; the timing charts make it 180 deg.
The arm rests where it was left until a cam pushes it: position = previous one, clipped between the two rollers' limits."""
import copy, json, os, sys, numpy as np, timing
_a = sys.argv; SRC = os.environ.get('DE2_CAMS','outlines-cams.json'); sys.argv = [_a[0], SRC]; import cam_test as ct; sys.argv = _a
import rack_measure as rk
RATIO = rk.pitch(rk.gear()[1],9.)[0]/(rk.pitch(rk.rack().astype(float),94)[0]/rk.S/25.4)     # deg of shaft per inch of rack
END = -83.75                                                                                      # arm angle when the sector is home, from my A/171 outlines
class Squeezed(Exception): pass
def curve(offset=180., wrong=0.):
    """arm angle T for each degree of crank, -3 to 357"""
    if wrong: ct.off['cam28'] = ct.affinity.rotate(ct.cam['cam28'],wrong,origin=tuple(ct.C)).buffer(ct.rad['roller28'],64)
    T, hi, lo = ct.sweep(.5); p = 0.; pos = []
    q = float((lo-hi).max())          # both rollers pushing at once: the arm has nowhere to go. 0.3 deg allows for tracing error (0.1 as drawn)
    if q > .3: raise Squeezed(f'the two cams squeeze the arm by {q:.1f} deg')
    for th in np.tile(np.arange(len(T)),2): p = min(max(p,lo[th]),hi[th]); pos.append(p)
    pos = np.array(pos[len(T):]); pin = ct.c['link_pin']-ct.I; X = pin[0]*np.cos(np.radians(pos))-pin[1]*np.sin(np.radians(pos)); turn = (X-X.min())/25.4*RATIO     # 0 = one end
    crank = (T+ct.DRAWN+offset)%360; o = np.argsort(crank); z = np.interp(np.arange(-3,357.01,1.)%360, crank[o], turn[o], period=360)
    home = turn[np.argmax(pos)]; return np.arange(-3,357.01,1.), END+np.abs(z-home)
def tab(lock_late=0., base=timing.T, **k):
    x, y = curve(**k); t = copy.deepcopy(base); t['T'] = [(float(a),float(b),float(v)) for a, b, v in zip(x[:-1],x[1:],y[1:])]
    if lock_late: t['odd'] = [(a+lock_late,b+lock_late,v) if a == 174 else (a,b,v) for a, b, v in t['odd']]
    return t
if __name__ == '__main__':
    x, y = curve(); d = np.abs(np.diff(y)) > .15; e = np.flatnonzero(np.diff(d.astype(int))); print('=== arm moves between', [float(x[i+1]) for i in e], 'travel %.1f deg, rest at %.1f' % (np.ptp(y), y.max()), '| timing chart: 114-174, 186-246, 83.75')
