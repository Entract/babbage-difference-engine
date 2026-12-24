"""Three shafts of the adder moved by traced cams (t-127): restoring arms (cams 17/18), figure wheel axis (19/20), warning axis (24/23).
17-20 belong to the ODD columns and are not traced: I use the even ones (27/28, 25/26) half a turn round, as Swade p. 159 describes. 23/24 are used directly.
Ours, not from a drawing: where each shaft sits on its key (the drive arm rests at 0: arm_room.py leaves it only -0.6 to 0.9, so it finishes about 2 deg past zero and the lock centres the wheel; warning axis rests at 0), and any lock shift."""
import copy, os, numpy as np, timing, cam_drive as cd, rack_left as rl
from cam_pairs import Pair, Squeezed
SFX = '-codex' if 'codex' in cd.SRC else ''; GRID = np.arange(-3,357.01,1.); _c = {}
def shaft(name, offset, wrong=0.):
    if (name,offset,wrong) not in _c:
        k, w, x, *_ = Pair(name,SFX,(0,wrong)).motion(.5); k = (k+offset)%360; o = np.argsort(k); _c[name,offset,wrong] = np.interp(GRID%360,k[o],x[o],period=360)*rl.measure(name)[0]
    return _c[name,offset,wrong]
def table(y): return [(float(a),float(b),float(v)) for a, b, v in zip(GRID[:-1],GRID[1:],y[1:])]
def tab(use=('T','arm','a'), late1=0., late2=3., lift=0., rest=0., drop=0., wrong_arm=0., wrong_a=0.):
    """late1: locks round 66-78 later than the museum's; late2: giver lock at 174 later (3 was needed by the restoring cams);
    lift: sector, figure and warning axes move this much later round 67-75 (Babbage's own table: unit 11, 72 to 79.2)"""
    t = cd.tab(lock_late=late2) if 'T' in use else copy.deepcopy(timing.T)
    if 'arm' in use: y = shaft('figure',180.,wrong_arm); e = np.median(y[(GRID>200)&(GRID<340)]); y = -abs(y-e); y[abs(y)<.3] = 0.; y += rest; t['arm'] = table(y)
    if 'a' in use: y = shaft('warning',0.,wrong_a); y = abs(y-np.median(y[(GRID>20)&(GRID<280)])); y[y<.8] = 0.; t['a'] = table(y)      # the traced resting level wobbles by up to 0.6 deg; counting that as a turn made the engine ignore warnings
    if late1:
        t['odd'] = [(a+late1,b+late1,v) if a == 66 else (a,b,v) for a, b, v in t['odd']]; t['even'] = [(a+late1,b+late1,v) if a in (67,74) else (a,b,v) for a, b, v in t['even']]
    if drop: t['dz'] = [(a+drop,b+drop,v) if a == 67 else (a,b,v) for a, b, v in t['dz']]      # levers drop this much later
    if lift:
        for k in ('sz','gz','dz'): t[k] = [(a+lift,b+lift,v) if a in (67,68) else (a,b,v) for a, b, v in t[k]]
    return t
if __name__ == '__main__':
    t = tab()
    for k in ('T','arm','a'): y = np.array([v for *_, v in t[k]]); d = abs(np.diff(y)) > .15; e = np.flatnonzero(np.diff(d.astype(int))); print(k, 'range %.1f to %.1f' % (y.min(),y.max()), 'moves between', [float(GRID[i+2]) for i in e])
