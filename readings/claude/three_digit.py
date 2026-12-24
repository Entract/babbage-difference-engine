"""Three digits, two columns, two carry levers. 199 + 1 = 200: the units carry sets off the tens carry (task-119).
Level 0 = hundreds (top), 2 = units. Lever i sits between wheel i (its horns turn it) and wheel i+1 (its nib warns the lever).
Carry arms: C1 lowest and first; each arm above follows 22.5 deg behind (A/171 plan; Swade pp. 36, 40).
Scripted: only crank motions (shaft lifts and turns, lock slides)."""
import sys
from pair import *
V_, D_ = curve(); SEAT = lock_in(0., full=True)[1]; OUT = 5.4; HALF, FULL = .34*25.4, .68*25.4; GDROP = .3*25.4; DROP = .34*25.4
T0 = next(t for t in np.arange(0,-360,-.5) if rot(blk,t,C).intersection(rot(pad,4.6,W)).area > TOL)+14
stop = Q['reset_stop']; tip = stop.intersection(box(-1e3,-1e3,1e3,(4952-O[1])/S))
LD2 = np.array([LD[0]*np.cos(np.radians(1))-LD[1]*np.sin(np.radians(1)), LD[0]*np.sin(np.radians(1))+LD[1]*np.cos(np.radians(1))])
digits = lambda n: [n//100%10, n//10%10, n%10]
# the same contact comes up again and again: remember it. The receiving wheel repeats every 9 deg, so only its offset matters.
from functools import lru_cache
_give, _lock, _ride_settle = give, lock_in, settle
@lru_cache(None)
def _g(g, s, r, t): return _give(g, s, r, t)
def give(g, s, l, t):
    k = 9*round(l/9); x = _g(g, s, round(l-k,6), t); return x if None in x else (x[0], x[1], x[2]+k)
@lru_cache(None)
def _l(r): return _lock(r)
def lock_in(w, full=False):
    if full: return _lock(w, full=True)
    k = 9*round(w/9); x = _l(round(w-k,6)); return None if x is None else x+k
@lru_cache(None)
def restore(s, g, T):
    s = pushp(rot(s_T,T), s_lug, s, -1); return s, mesh_push(rot(s_all,s), SC, A_SR, g_teeth, RC, 180-TH, g, +1)
@lru_cache(None)
def hold(v, r): return push(rot(horns,v,W), teeth, (0,0), r, -1, 12, .02)
@lru_cache(None)
def _f(s, g, l, sz):
    """a meshed sector is carried along when the locks nudge its wheels: nearest angle where the engaged teeth clear"""
    w = [(at(near(rot(g_teeth,g),180-TH),RC), A_SR)] if sz < -1 else []
    if sz < -HALF-1: w.append((near(rot(teeth,l),TH), A_SL))
    if not w: return s
    cost = lambda e: sum(d.intersection(at(near_rot(s_all,e,a),SC)).area for d, a in w)
    c = []
    for q in sorted(np.arange(-1.2,1.21,.05), key=abs):          # nearest first, stop at the first free one
        c.append((cost(s+q), abs(q), s+q))
        if c[-1][0] <= .012: return c[-1][2]
    return min(c)[2]
@lru_cache(None)
def nudge(v, w): return push(rot(nib,w), claw, W, v, +1, 12)          # w = wheel angle within its 90 deg repeat
def lim(a, v):
    while rot(limb, a+v, W).intersection(tip).area > .02: v -= .05
    return v
def add(left, right, spiral=22.5, levers=(0,1), fine=1):
    """run one half-cycle; returns frames. Wheel angles: l (receiver), g (giver), s (sectors), v (levers)"""
    l, g, s, v = [-9.*d for d in digits(left)], [9.*d for d in digits(right)], [0.]*3, [0.]*2
    F = []; st = dict(s1=SEAT, s2=SEAT, dz=0., sz=0., gz=0., t=T0, arm=0., T=0., a=0., step='')
    def frame(**k):
        st.update(k)
        if st['a'] == 0:
            for i in levers: v[i] = nudge(v[i], round(l[i+1]%90,6))      # a wheel at 9 brushes the claw: the lever gives way
        F.append({**{q: (x if isinstance(x,str) else float(x)) for q, x in st.items()}, 'l': [float(x) for x in l], 'g': [float(x) for x in g], 's': [float(x) for x in s], 'v': [float(x) for x in v]})
    def ramp(n, **k):
        a = {q: st[q] for q in k}
        for i in range(1,n+1): frame(**{q: a[q]+(k[q]-a[q])*i/n for q in k})
    say = lambda x: st.update(step=x)
    def follow(i):
        k = 9*round(l[i]/9); return _f(s[i], g[i], round(l[i]-k,6), st['sz'])
    def lock(n=6):
        L = [lock_in(x) for x in l]; G = [lock_in(x) for x in g]
        if None in L+G: raise RuntimeError(f'lock fouls: {[round(x/9,2) for x in l+g]}')
        l0, g0, s10, s20 = l[:], g[:], st['s1'], st['s2']
        for i in range(1,n+1):
            q = max(0,(i/n-.6)/.4)
            for j in range(3): l[j] = l0[j]+(L[j]-l0[j])*q; g[j] = g0[j]+(G[j]-g0[j])*q; s[j] = follow(j)
            frame(s1=s10+(SEAT-s10)*i/n, s2=s20+(SEAT-s20)*i/n)
    def rest(n=2):
        z = v[:]; r = [settle(x,V_,D_) for x in v]
        for i in range(1,n+1):
            for j in range(2): v[j] = z[j]+(r[j]-z[j])*i/n
            frame()
    say(f'Set up: {left} on the left column, {right} on the right'); [frame() for _ in range(8)]
    say('The sectors drop and link the columns, and the locks slide out'); ramp(8, sz=-FULL, gz=-GDROP); ramp(5, s1=OUT, s2=OUT)
    say(f'Adding: the right column turns back to zero and passes {right} to the left column')
    for t in np.arange(-1.5,-81.01,-1.5):
        for i in range(3):
            g[i], s[i], l[i] = give(g[i], s[i], l[i], float(t))
            if None in (g[i],s[i],l[i]): raise RuntimeError('gear jam')
        for i in levers: v[i] = push(rot(nib,l[i+1]), claw, W, v[i], +1, 12)
        frame(arm=float(t))
    rest(); say('The locks check every wheel'); lock(); F[-1]['mark'] = 'given'; [frame() for _ in range(4)]
    say('The sectors lift halfway, and the levers drop into the carry position'); ramp(6, sz=-HALF, gz=0.); ramp(5, s1=OUT, s2=OUT); ramp(6, dz=-DROP)
    n = int(round((84+22.5)/1.5)); tr = np.linspace(0,-83.75,n+1)[1:]; back = np.linspace(-81,0,n+1)[1:]; moved = [False]*2
    say('Carrying: the lowest arm goes first, and each arm above follows 22.5 degrees behind')
    for t, T, ar in zip(T0-1.5*np.arange(1,n+1), tr, back):
        for i in (1,0):          # units lever first, then the one above
            if i not in levers: continue
            z = v[i]; own = t+spiral*(1-i)+(0 if spiral > 0 else 22.5)
            v[i] = push(rot(blk,own,C), pad, W, v[i], +1, 25); v[i] = push(rot(nib,l[i+1]), claw, W, v[i], +1, 12)
            if v[i] == z: v[i] = push(rot(blk,own,C), pad, W, settle(z,V_,D_), +1, 25)      # spring pulls it home unless the arm still holds it
            k = 9*round(l[i]/9); r = hold(v[i], round(l[i]-k,6)); r = None if r is None else r+k
            if r is None: raise RuntimeError('horn jam')
            if l[i]-r > 1 or (l[i]-r > .05 and v[i] > 6): moved[i] = True
            l[i] = r
        for i in range(3): s[i], g[i] = restore(s[i], g[i], float(T))
        if v[1] > 6 and v[0] > 6: say('The tens carry too, so the hundreds go up by one')
        elif v[1] > 6 and v[0] > 3: say('The tens wheel passes 9 to 0, and warns the lever above it')
        elif v[1] > 6: say('The units carry: the tens wheel is pushed on by one')
        frame(t=float(t), T=float(T), arm=float(ar))
    rest(); say('The locks slide in and centre every wheel'); lock()
    say('The sectors and levers lift clear'); ramp(8, sz=0., dz=0.)
    say('Reset: both levers go back, ready for the next sum'); q = np.r_[np.linspace(0,17,10)[1:], np.linspace(17,0,9)[1:]]; u = np.linspace(-83.75,0,len(q)+1)[1:]
    for a, T in zip(q,u):
        v[:] = [lim(a,x) for x in v]; frame(a=float(a), T=float(T))
    rest(); say(f'Done: {left} + {right} = {{}}. The right column still holds {right}'); [frame() for _ in range(12)]
    return F
def read(f): d = lambda a, sg: ''.join(str(int(round(sg*x/9))%10) for x in a); return d(f['l'],-1), d(f['g'],1)
