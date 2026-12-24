"""Latch, lock and reset from the traced outlines (t-125). + = clockwise on the sheet."""
from push_test import *
D2 = json.load(open(os.path.join(H,'outlines2.json'))); Q = {k: Polygon((np.array(v['px'])-O)/S).buffer(0) for k, v in D2.items() if k != 'detent_pivot'}
if READER == 'codex':
    D2 = {a: CX[b] for a, b in dict(detent_upper='detent', detent_lower='detent', spring_case='spring_box', support_arm='detent_support', lock='L1', reset_stop='K').items()}
    D2['detent_pivot'] = {'px': CX['detent_pivot_outer']['center_px'], 'ring_r': CX['detent_pivot_outer']['radius_px'], 'hole_r': CX['detent_pivot_inner']['radius_px']}; Q = {k: cxp(b) for k, b in dict(detent_upper='detent', detent_lower='detent', spring_case='spring_box', support_arm='detent_support', lock='L1', reset_stop='K').items()}
PV = (np.array(D2['detent_pivot']['px'])-O)/S; Rr = D2['detent_pivot']['ring_r']/S; Rh = D2['detent_pivot']['hole_r']/S
detent = unary_union([Q['detent_upper'], Q['detent_lower'], Point(*PV).buffer(Rr,64)]).difference(Point(*PV).buffer(Rh,64))
beak = Q['detent_upper']; head = P['lever_detent_head']; limb = P['lever_long_limb'].union(pad)
def ride(v, lo=-12., hi=4.):
    """spring turns the detent clockwise until the beak meets the notched head; returns its angle"""
    h = rot(head, v, W); bad = lambda d: rot(beak, d, PV).intersection(h).area > .004
    g = np.arange(hi, lo, -.25); a = next((x for x in g if not bad(x)), None)
    if a is None: return None
    if a == hi: return hi
    b = a+.25
    for _ in range(8): m = (a+b)/2; a, b = (a, m) if bad(m) else (m, b)
    return a
def curve(): 
    v = np.round(np.arange(-3, 32.01, .1),2); return v, np.array([ride(x) for x in v], float)
def settle(v0, V_, D_):
    i = int(np.argmin(abs(V_-v0)))
    while True:      # spring moves the lever whichever way lets the detent turn further in
        n = [j for j in (i-1,i+1) if 0 <= j < len(V_) and D_[j] > D_[i]+1e-4]
        if not n: return float(V_[i])
        i = max(n, key=lambda j: D_[j])
ax = np.array(Q['lock'].exterior.coords); L_ = (np.array(D2['lock']['px'])-O)/S; LD = ((L_[1]-L_[0])/np.hypot(*(L_[1]-L_[0]))+(L_[3]-L_[4])/np.hypot(*(L_[3]-L_[4])))/2; LD /= np.hypot(*LD)
_a = np.degrees(np.arctan2(L_[2][1],L_[2][0])); from shapely.geometry import box
NEAR = unary_union([tooth(2+9*k) for k in range(40) if abs((2+9*k-_a+180)%360-180) < 24]+[Point(0,0).buffer(551.5/S,64).intersection(rot(box(20,-20,60,20),_a))])   # only teeth the wedge can reach; the wheel repeats every 9 deg
NRM = np.array([-LD[1],LD[0]])
def lock_in(w, out=6., step=.05, full=False):
    """slide the wedge in along its own axis; the wheel yields sideways. It seats when teeth stop it on BOTH faces.
    Returns the wheel angle, or None if it is stopped on one side only (fouls)."""
    turn = 9*round(float(w)/9); w = float(w)-turn
    for s in np.arange(out, -.51, -step):
        g = affinity.translate(Q['lock'], *(-s*LD)); hit = lambda q: g.intersection(rot(NEAR,q))
        if hit(w).area > .01:
            for k in np.arange(.01, .101, .01):      # one 0.05 mm step of a 32 deg wedge moves the wheel about 0.04 deg; more would be a jump
                c = [q for q in (k,-k) if hit(w+q).area <= .01]
                if c: w += c[0]; break
            else:
                tip = L_[2]-s*LD; face = lambda q: np.sign((np.array(hit(q).centroid.coords[0])-tip)@NRM) if hit(q).area > .01 else 0
                seated = face(w+.3)*face(w-.3) == -1 and np.hypot(*tip) < 606/S      # opposite faces stop it, tip well inside the gap
                return ((w+turn, float(s)) if full else w+turn) if seated else None
    return (w+turn, 0.) if full else w+turn
if __name__ == '__main__':
    print('\n--- latch'); V_, D_ = curve(); print('beak/head overlap as drawn', round(beak.intersection(head).area,3), 'detent angle at drawn pose', ride(0))
    rest = sorted({settle(x, V_, D_) for x in np.arange(0,31,.5)}); deep = lambda r: min(D_[np.argmin(abs(V_-r))]-D_[(V_>=r)&(V_<=r+3.2)].min(), D_[np.argmin(abs(V_-r))]-D_[(V_<=r)&(V_>=r-2.9)].min())
    rest = [r for r in rest if r < 31 and deep(r) > 1]; print('notches deep enough to hold (over 1 deg of detent travel):', rest, 'drawn 0, 4.8, 16.8, 28.1')
    for a, b in zip(rest, rest[1:]):
        k = (V_ >= a)&(V_ <= b); i = np.argmin(np.where(k, D_, 99)); print(f'  between {a:.1f} and {b:.1f}: crest at {V_[i]:.1f}, detent must rock back {D_[np.argmin(abs(V_-a))]-D_[i]:.2f} deg')
    print('after warning push 4.80 settles to', settle(4.8,V_,D_), '; after arm push 16.94 settles to', settle(16.94,V_,D_), '; digit-9 touch 0.1 returns to', settle(.1,V_,D_))
    case = Q['spring_case']; print('detent foot into case at full rock', [round(rot(Q['detent_lower'],d,PV).intersection(case).area,2) for d in (0,-1,-2,-3,-4,-5)])
    print('--- lock'); print('tip direction off radial deg', round(float(np.degrees(np.arctan2(LD[1],LD[0])-np.arctan2(-L_[2][1],-L_[2][0]))),2), 'overlap as drawn mm2', round(Q['lock'].intersection(teeth).area,3))
    seat = lock_in(0., full=True); print('seats at wheel', seat); hm = affinity.translate(Q['lock'],*(-seat[1]*LD)); print('wheel play with lock seated', [round(float(x),2) for x in (lambda o: (min(o),max(o)))([w for w in np.arange(-1,1.01,.02) if hm.intersection(rot(teeth,w)).area <= .03] or [np.nan])])
    lk = {round(float(w),2): lock_in(w) for w in np.arange(-4.5,4.51,.25)}; print('starting error -> after lock', {k: None if v is None else round(v,2) for k, v in lk.items()})
    clr = next(s for s in np.arange(0,8,.05) if affinity.translate(Q['lock'],*(-s*LD)).distance(Point(0,0)) > 613.8/S+.5); print('withdrawal to clear the teeth by 0.5 mm:', round(clr,2),'mm')
    print('--- reset'); st = Q['reset_stop']; th = next((v for v in np.arange(0,30,.05) if rot(limb,v,W).intersection(st).area > .02), None); print('limb meets reset stop at', th)
