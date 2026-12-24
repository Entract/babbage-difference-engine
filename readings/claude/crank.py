"""One crank turns everything (t-126). The only input is the crank angle; timing.py says where each shaft is.
Parts push each other only while their heights overlap (heights.json). Anything that cannot move out of the way raises Jam."""
import timing
from three_digit import *
from three_digit import _f
SEAT = SEAT+.05          # the lock stops where it touches the teeth; lock_in reports the step after that
OUT = 71.85/294.4*25.4    # 6.20 mm. A/160 draws the odd lock's pin in (solid) and out (dashed), 71.85 px apart sideways (Codex; I read 71). Was 5.4, a guess
class Jam(Exception): pass
E_ARM, E_GIVE, E_TAKE, E_HORN, E_PAD = -2.84, -2.13, -11.08, -2.13, -4.35      # drop (mm) at which each pair of parts starts to share height
C1 = -(262.01-83.15)                                                          # C1's drawn position, relative to the arm I traced (C9)
def mesh_free(drv, dc, da, part, pc, pa, a, sign):
    """a driven gear moves whichever way frees it soonest: teeth can touch on either flank. sign only breaks ties. None = squeezed"""
    d = at(near(drv,da),dc); hit = lambda q: d.intersection(at(near_rot(part,q,pa),pc)).area > .03
    if not hit(a): return a
    for n in range(1,41):
        for q in (a+sign*.05*n, a-sign*.05*n):
            if not hit(q): return q
    return None
@lru_cache(None)
def lock_step(r, s, off):
    """wedge at slide s against a wheel r deg off a tooth station: wheel yields sideways, or None"""
    g = affinity.translate(Q['lock'], *(-s*LD)); hit = lambda q: g.intersection(rot(NEAR,q)).area
    if hit(r) <= .012: return r
    for k in np.arange(.01,.36,.01):
        for q in (k,-k):
            if hit(r+q) <= .012: return r+q
    return min((hit(r+q), abs(q), r+q) for q in np.arange(-.1,.101,.01))[2] if s < .12 and hit(r) < .06 else None
@lru_cache(None)
def lock_clear(r, s):
    r = r-9*round(r/9); return affinity.translate(Q['lock'], *(-s*LD)).intersection(rot(NEAR,r)).area <= .06
@lru_cache(None)
def lock_hit(r, s): return affinity.translate(Q['lock'], *(-s*LD)).intersection(rot(NEAR,r)).area
def lock_slide(r, s0, s1):
    """the wedge moves in small bites, so it can turn a wheel further than one search (0.35 deg) in a quarter degree of crank"""
    n = max(1,int(np.ceil(abs(s0-s1)/.1)))
    for i in range(1,n+1):
        r = lock_step(round(r,4), round(s0+(s1-s0)*i/n,4), 0)
        if r is None: return None
    return r
def run(left, right, turns=1, tab=timing.T, step=.25, keep=None, levers=(0,1), start=-3., late=36.):
    l, g, s, v = [-9.*d for d in digits(left)], [9.*d for d in digits(right)], [0.]*3, [0.]*2; F = []; prev = None; out = []; log = {}
    val = lambda k, t: timing.value(k, t, tab)
    for i in range(int(round((turns*360)/step))+1):
        th = start+i*step; now = {k: round(val(k,th),5) for k in tab}
        if now != prev:
            P_ = prev or now; ph = (th+3)%360-3
            sl = lambda name, t: round(OUT+(SEAT-OUT)*(1-t[name]),4)
            def free(name, x, was):
                """Jams only if the drive pushes the wheel further INTO its lock. A push of one search step (0.05 deg, about 0.04 mm) is below what the
                drawings can tell: the wheel stays put, and the next push is measured from the same place, so it cannot creep."""
                if lock_clear(round(x,4), sl(name,now)): return x
                at_ = lambda q: lock_hit(round(q-9*round(q/9),4), sl(name,now))
                if at_(x) <= at_(was)+1e-6: return x
                if abs(x-was) < .0501: return was
                raise Jam(f'{name} wheel driven while its lock is still in, crank {ph:.2f}')
            for j in range(3):
                if now['arm'] < P_['arm'] and now['gz'] < E_ARM:      # giving off
                    x = pushp(rot(g_arm,now['arm']), g_inner, g[j], -1)
                    if x is None: raise Jam(f'drive arm, crank {ph:.1f}')
                    if abs(x-g[j]) > 1e-6: x = free('odd', x, g[j])
                    g[j] = x
                    if now['sz'] < E_GIVE:
                        k = 9*round(l[j]/9); s2 = mesh_free(rot(g_teeth,g[j]), RC, 180-TH, s_all, SC, A_SR, s[j], +1)
                        if s2 is None: raise Jam(f'sector, crank {ph:.1f}')
                        s[j] = s2
                        if now['sz'] < E_TAKE:
                            x = mesh_free(rot(s_all,s[j]), SC, A_SL, teeth, (0,0), TH, l[j]-k, -1)
                            if x is None: raise Jam(f'receiving wheel, crank {ph:.1f}')
                            if abs(x+k-l[j]) > 1e-6: x = free('even', x+k, l[j])-k
                            l[j] = x+k
                if now['T'] < P_['T']:                                 # restoring
                    s[j] = pushp(rot(s_T,now['T']), s_lug, s[j], -1)
                    if s[j] is None: raise Jam(f'restoring arm, crank {ph:.1f}')
                    if now['sz'] < E_GIVE:
                        x = mesh_free(rot(s_all,s[j]), SC, A_SR, g_teeth, RC, 180-TH, g[j], +1)
                        if x is None: raise Jam(f'giving wheel, crank {ph:.1f}')
                        if abs(x-g[j]) > 1e-6: x = free('odd', x, g[j])
                        g[j] = x
                    if now['sz'] < E_TAKE:                             # sectors still joined to the receiver: it is dragged back too
                        k = 9*round(l[j]/9); x = mesh_free(rot(s_all,s[j]), SC, A_SL, teeth, (0,0), TH, l[j]-k, +1)
                        if x is None: raise Jam(f'sector drags receiving wheel, crank {ph:.1f}')
                        if abs(x+k-l[j]) > 1e-6: x = free('even', x+k, l[j])-k
                        l[j] = x+k
                for name, w in (('even',l),('odd',g)):                 # locks
                    k = 9*round(w[j]/9); x = lock_slide(w[j]-k, sl(name,P_), sl(name,now))
                    if x is None: raise Jam(f'{name} lock on a wheel {w[j]-k:+.2f} deg off, crank {ph:.1f}')
                    if abs(x+k-w[j]) > 2e-4:          # a real nudge, not rounding
                        w[j] = x+k; k2 = 9*round(l[j]/9)
                        if now['sz'] < E_GIVE:
                            s[j] = _f(s[j], g[j], round(l[j]-k2,4), now['sz'] if name == 'even' else -HALF)       # the giver's lock moves the sector with it ...
                            if name == 'odd' and now['sz'] < E_TAKE:                                             # ... and the sector moves the receiver
                                q = mesh_free(rot(s_all,s[j]), SC, A_SL, teeth, (0,0), TH, l[j]-k2, -1)
                                if q is None: raise Jam(f'sector squeezed between the wheels, crank {ph:.1f}')
                                l[j] = q+k2
            for i2 in (1,0):
                if i2 not in levers: continue
                z = v[i2]; a = now['a']
                if a == 0:
                    v[i2] = nudge(v[i2], round(l[i2+1]%90,4))
                    if v[i2] is None: raise Jam(f'claw, crank {ph:.1f}')
                    arm = lambda x: push(rot(blk, C1+late+22.5*(1-i2)+now['c'], C), pad, W, x, +1, 25) if now['dz'] < E_PAD else x
                    v[i2] = arm(v[i2])
                    if v[i2] == z: v[i2] = arm(settle(z,V_,D_))
                    if now['dz'] < E_HORN:
                        k = 9*round(l[i2]/9); x = hold(v[i2], round(l[i2]-k,4)); 
                        if x is None: raise Jam(f'horns, crank {ph:.1f}')
                        if x+k != l[i2]: log.setdefault('horn first moves wheel %d'%i2, ph)
                        if x+k != l[i2] and not lock_clear(round(x,4), round(OUT+(SEAT-OUT)*(1-now['even']),4)): raise Jam(f'the first carry turns a wheel the lock still holds, crank {ph:.2f}')
                        if l[i2]-(x+k) > .3 and now['sz'] < E_TAKE: raise Jam(f'carry on a wheel still joined to the sectors, crank {ph:.1f}')
                        l[i2] = x+k
                else: v[i2] = lim(a, v[i2])
            if now['a'] == 0 and P_['a'] > 0: v[:] = [settle(x,V_,D_) for x in v]
        if keep and (now != prev) and keep(th): F.append(dict(th=th, l=[float(x) for x in l], g=[float(x) for x in g], s=[float(x) for x in s], v=[float(x) for x in v], **now))
        prev = now
        if i and i % int(360/step) == 0: out.append((read(dict(l=l,g=g)), [round(x,1) for x in v]))
    return out, F, log
