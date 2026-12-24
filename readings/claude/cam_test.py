"""Do the traced cams make the published timing? Only contact decides where the arm goes. No published time is used until the comparison.
Cam 27A pushes its roller outward (arm one way); cam 28A pushes the arm back. Swing + = clockwise on the sheet, about pivot I."""
import json, os, sys, numpy as np
from shapely.geometry import Polygon, Point, LineString
from shapely import affinity
H = os.path.dirname(os.path.abspath(__file__)); SRC = sys.argv[1] if len(sys.argv) > 1 else 'outlines-cams.json'
D = json.load(open(os.path.join(H,SRC))); S = D['px_per_mm']; c = {k: np.array(v[:2])/S for k, v in D['circles'].items()}; rad = {k: v[2]/S for k, v in D['circles'].items()}
C, I = c['shaft'], c['pivot_pin']; cam = {k: Polygon(np.array(D[k])/S).buffer(0) for k in ('cam27','cam28')}
off = {k: cam[k].buffer(rad['roller'+k[3:]], 64) for k in cam}                       # where a roller's centre may not go
SW = np.arange(-30,30.001,.01)
def path(n): v = c['roller'+n]-I; t = np.radians(SW); return np.c_[I[0]+v[0]*np.cos(t)-v[1]*np.sin(t), I[1]+v[0]*np.sin(t)+v[1]*np.cos(t)]
def limits(th):
    """arm swings allowed by each cam when the shaft has turned th deg anticlockwise from the drawn position"""
    t = np.radians(th); R = np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]); out = {}
    from shapely import contains_xy
    for n in ('27','28'):
        p = (path(n)-C)@R.T+C; out[n] = SW[~contains_xy(off['cam'+n], p[:,0], p[:,1])]       # turn the roller back instead of the cam
    return out
def sweep(step=.5):
    T = np.arange(0,360,step); lo = []; hi = []
    for th in T:
        q = limits(th); a = q['27']; b = q['28']          # near the drawn pose: 27 limits from one side, 28 from the other
        lo.append(b.min() if S28 > 0 else b.max()); hi.append(a.max() if S27 < 0 else a.min())
    return T, np.array(hi), np.array(lo)
q0 = limits(0); S27 = -1 if (q0['27'] < 0).sum() > (q0['27'] > 0).sum() else 1; S28 = -1 if (q0['28'] < 0).sum() > (q0['28'] > 0).sum() else 1
DRAWN = 72.        # F/385/1, Babbage's note: the separate plans of the cams show them "at the end of 10th unit"
def windows(z, T):
    """start and end of each stroke: where a straight line through its middle meets the two resting places"""
    out = []; z = (z-z.min())/(z.max()-z.min())
    for s in (1,-1):
        i = np.flatnonzero((z > .2) & (z < .8) & (np.sign(np.gradient(z)) == s)); k, b = np.polyfit(T[i], z[i], 1); e = sorted(((0-b)/k,(1-b)/k)); out.append(tuple(float(round((x+DRAWN)%360,1)) for x in e))
    return out
def report(name):
    T, a27, a28 = sweep(.5); gap = a27-a28; mid = (a27+a28)/2; full = mid.max()-mid.min()
    pin = c['link_pin']-I; X = lambda d: I[0]+pin[0]*np.cos(np.radians(d))-pin[1]*np.sin(np.radians(d)); inch = abs(X(mid.max())-X(mid.min()))/25.4
    print(f'{name}: swing {full:.2f} deg, 27 alone {np.ptp(a27):.2f}, 28 alone {np.ptp(a28):.2f}; play {gap.min():.2f} to {gap.max():.2f} deg; link {inch:.3f} in; strokes at crank', windows(mid,T))
    return T, a27, a28, inch
if __name__ == '__main__':
    import rack_measure as rk
    p = rk.pitch(rk.rack().astype(float),94)[0]/rk.S/25.4; g = rk.pitch(rk.gear()[1],9.)[0]
    print('=== cams', SRC); *_, inch = report('as traced'); print(f'  sector shaft turns {inch/p*g:.1f} deg (published 84, Swade p.161; my A/171 outlines need 83.75)')
    print('  Babbage F/385/1: restore 295.2-360, return 7.2-72.  Museum, shortened on purpose (Swade p.163): 294-354, 6-66')
    keep = dict(off)
    for nm, ch in (('cam 28 fixed 10 deg wrong on the shaft', {'cam28': affinity.rotate(cam['cam28'],10,origin=tuple(C))}), ('the two cams swapped', {'cam27': cam['cam28'], 'cam28': cam['cam27']}), ('both cams plain discs', {k: Point(*C).buffer(165,128) for k in cam})):
        off.update({k: v.buffer(rad['roller'+k[3:]],64) for k, v in ch.items()}); T, *_ = np.arange(0,360,2.),; lo, hi = [], []
        for th in T:
            q = limits(th); lo.append(q['28'].min() if len(q['28']) else 99); hi.append(q['27'].max() if len(q['27']) else -99)
        gp = np.array(hi)-np.array(lo); print(f'  sabotage, {nm}: worst squeeze {min(gp.min(),0):.1f} deg, worst play {gp.max():.1f} deg, swing {np.ptp(np.array(hi)):.1f}'); off.clear(); off.update(keep)
