"""27 + 15 = 42 in one half-cycle: giving column (15) -> sectors -> receiving column (27), one carry, giver restored.
Scripted: only what the crank does (shaft lifts and turns, lock slides). Every wheel, sector and lever moves by contact."""
import sys
from pair import *
import cell as c0
PITCH, DROP, K0, z = c0.PITCH, c0.DROP, c0.K, c0.z
V_, D_ = curve(); SEAT = lock_in(0., full=True)[1]; OUT = 5.4; HALF, FULL = .34*25.4, .68*25.4; GDROP = .3*25.4
LEFT, RIGHT = (2,7), (1,5)
stop = Q['reset_stop']; tip = stop.intersection(box(-1e3,-1e3,1e3,(4952-O[1])/S)); LK = lambda g: rot(g, 1.)      # giver's teeth sit 1 deg round from the receiver's
LD2 = np.array([LD[0]*np.cos(np.radians(1))-LD[1]*np.sin(np.radians(1)), LD[0]*np.sin(np.radians(1))+LD[1]*np.cos(np.radians(1))])
B = {n: (b, tuple(c)) for n, (b, c) in c0.bodies.items()}
B['support'] = ([(unary_union([Q['support_arm'],Point(*PV).buffer(81/S,48)]).union(Point(*W).buffer(214/S,96)).difference(Point(*W).buffer(147.5/S,96)), z(1861-K0,1900-K0)), (Point(*PV).buffer(Rh*.97,48), z(1610-K0,1861-K0)), (Q['spring_case'], z(1726-K0,1861-K0))], tuple(W))
B['detent'] = ([(detent, z(1726.2-K0,1816.8-K0))], tuple(PV)); B['reset_stop'] = ([(stop, z(1645,1683.6)), (tip, z(1645,1845))], (0.,0.)); B['lock'] = ([(Q['lock'], z(1560,2190))], (0.,0.))
m = lambda g: at(rot(mir(g),PHI),RC)
for n, k in (('give_up',0),('give_lo',1)): B[n] = ([(m(g),h) for g, h in c0.wheel(k*PITCH)], tuple(RC))
ring = c0.ring; dy = lambda a, b, k: z(a+k*PITCH, b+k*PITCH)
B['drive'] = ([p for k in (0,1) for p in ((at(g_arm.difference(Point(0,0).buffer(190/S,96)),RC), dy(1621.9,1676.7,k)), (ring(148.5,197,RC), dy(1621.9,1676.7,k)))]+[(ring(0,148,RC), z(1450,2420))], tuple(RC))
B['zero_stops'] = ([(at(g_stop,RC), dy(1550.9,1585.4,k)) for k in (0,1)], (0.,0.))
B['lock_give'] = ([(at(LK(Q['lock']),RC), z(1560,2190))], (0.,0.))
for n, k in (('sector_up',0),('sector_lo',1)): B[n] = ([(at(g,SC),dy(*h,k)) for g, h in ((s_web,(1592.6,1630.3)),(s_run[0],(1589.4,1749.9)),(s_run[1],(1592.6,1653.7)),(s_lug,(1497.8,1592.6)))], tuple(SC))
B['restorer'] = ([p for k in (0,1) for p in ((at(s_T.difference(Point(0,0).buffer(255/S,96)),SC),dy(1516.4,1560.7,k)),(ring(148.5,261,SC),dy(1516.4,1560.7,k)))]+[(ring(0,147,SC), z(1380,2500))], tuple(SC))
s_key2 = s_key.buffer(-.12); B['sector_stop'] = ([(at(s_stop.buffer(-.05),SC), z(1560,2260))]+[(at(s_key2,SC), dy(1594,1629,k)) for k in (0,1)], (0.,0.))
F = []; st = dict(up=-9.*LEFT[0], lo=-9.*LEFT[1], gu=9.*RIGHT[0], gl=9.*RIGHT[1], su=0., sl=0., v=0., a=0., d=0., s=SEAT, s2=SEAT, dz=0., t=c0.T0, sz=0., gz=0., arm=0., T=0., step='')
def frame(**k): st.update(k); st['d'] = ride(st['v']); F.append({k: (x if isinstance(x,str) else float(x)) for k, x in st.items()})
say = lambda s: st.update(step=s)
def ramp(n, **k):
    a = {q: st[q] for q in k}
    for i in range(1,n+1): frame(**{q: a[q]+(k[q]-a[q])*i/n for q in k})
def rest():
    g = settle(st['v'],V_,D_); ramp(2, v=g)
def locks(on, side):      # side: 'L' receiving column, 'R' giving column
    key, ws, off = ('s',('up','lo'),0.) if side == 'L' else ('s2',('gu','gl'),0.)
    if not on: return {key: OUT}
    tgt = {key: SEAT}
    for n in ws:
        r = lock_in(st[n], full=True); assert r, f'lock fouls on {n} at {st[n]}'; tgt[n] = r[0]
    return tgt
def follow(sn, g, l):
    """a sector meshed with wheels that a lock moves is carried along: nearest angle where the engaged teeth clear"""
    w = [(at(near(rot(g_teeth,g),180-TH),RC), A_SR)] if st['sz'] < -1 else []
    if st['sz'] < -HALF-1: w.append((near(rot(teeth,l),TH), A_SL))
    if not w: return st[sn]
    cost = lambda e: sum(d.intersection(at(near(rot(s_all,e),a,16),SC)).area for d, a in w)
    c = [(cost(st[sn]+q), abs(q), st[sn]+q) for q in np.arange(-1.2,1.21,.05)]; free = [x for x in c if x[0] <= .012]
    return min(free, key=lambda x: x[1])[2] if free else min(c)[2]
def slide(n, tgt):
    a = {q: st[q] for q in tgt}
    for i in range(1,n+1): frame(**{q: a[q]+(tgt[q]-a[q])*(i/n if q in ('s','s2') else max(0,(i/n-.6)/.4)) for q in tgt}); F.pop(); f = {'su': follow('su',st['gu'],st['up']), 'sl': follow('sl',st['gl'],st['lo'])}; frame(**f)
ref = {'v':0.}
say('Set up: 27 on the left column, 15 on the right'); [frame() for _ in range(8)]
say('The sectors drop between the columns and link them'); ramp(8, sz=-FULL, gz=-GDROP)
say('The locks slide out'); slide(5, {**locks(False,'L'),**locks(False,'R')})
say('Adding: the drive arms turn the right column back to zero, and the sectors pass the number across')
for t in np.arange(-1.5,-81.01,-1.5):
    gu, su, up = give(st['gu'],st['su'],st['up'],t); gl, sl, lo = give(st['gl'],st['sl'],st['lo'],t); frame(arm=t, gu=gu, su=su, up=up, gl=gl, sl=sl, lo=lo, v=push(rot(nib,lo), claw, W, st['v'], +1, 12))
rest(); after = dict(st); say('The locks slide in. The left column reads 32, with a carry waiting'); slide(6, {**locks(True,'L'),**locks(True,'R')}); [frame() for _ in range(4)]
say('The sectors lift halfway, letting go of the left column'); ramp(6, sz=-HALF, gz=0.); slide(5, {**locks(False,'L'),**locks(False,'R')}); ramp(6, dz=-DROP)
say('The carry arm adds the 1, while the restoring arms put 15 back on the right')
tc = np.arange(c0.T0, c0.T0-84, -2.); tr = np.linspace(0,-83.75,len(tc)+1)[1:]; back = np.linspace(-81,0,len(tc)+1)[1:]
for t, T, ar in zip(tc, tr, back):
    v = push(rot(blk,t,C), pad, W, st['v'], +1, 25); k = {}
    for s, g in (('su','gu'),('sl','gl')):
        k[s] = pushp(rot(s_T,T), s_lug, st[s], -1); k[g] = mesh_push(rot(s_all,k[s]), SC, A_SR, g_teeth, RC, 180-TH, st[g], +1)
    frame(t=t, v=v, up=push(rot(horns,v,W), teeth, (0,0), st['up'], -1, 12, .02), T=T, arm=ar, **k)
rest(); say('The locks slide in and centre every wheel'); slide(6, {**locks(True,'L'),**locks(True,'R')})
say('The sectors lift clear, and the lever lifts'); ramp(8, sz=0., dz=0.)
say('Reset: the lever goes back, ready for the next sum')
def lim(a, v):
    while rot(limb, a+v, W).intersection(tip).area > .02: v -= .05
    return v
q = np.r_[np.linspace(0,17,10)[1:], np.linspace(17,0,9)[1:]]; u = np.linspace(-83.75,0,len(q)+1)[1:]
for a, T in zip(q,u): frame(a=a, v=lim(a,st['v']), T=T)
rest(); say('Done: 27 + 15 = 42. The right column still holds 15'); [frame() for _ in range(12)]
def pose(n, f):
    b, c = B[n]; dz = {'lever':f['dz'],'warning_shaft':f['dz'],'support':f['dz'],'detent':f['dz'],'sector_up':f['sz'],'sector_lo':f['sz'],'restorer':f['sz'],'drive':f['gz'],'zero_stops':f['gz']}.get(n,0.); o = []
    for g, h in b:
        if n == 'detent': g = rot(rot(g,f['d'],PV),f['a'],W)
        elif n == 'lock': g = at(g, -f['s']*LD)
        elif n == 'lock_give': g = at(g, -f['s2']*LD2)
        else: g = rot(g, ang(f).get(n,0.), c)
        o.append((g,(h[0]+dz,h[1]+dz)))
    return o
ang = lambda f: {'upper_wheel':f['up'],'lower_wheel':f['lo'],'give_up':f['gu'],'give_lo':f['gl'],'sector_up':f['su'],'sector_lo':f['sl'],'drive':f['arm'],'restorer':f['T'],'lever':f['a']+f['v'],'support':f['a'],'warning_shaft':f['a'],'arm':f['t'],'arm_below':f['t']-22.5}
def check(idx):
    worst = {}; names = list(B)
    for i in idx:
        ps = {n: [(g,h,g.bounds) for g, h in pose(n,F[i])] for n in names}
        for x in range(len(names)):
            for y in range(x):
                for g, h, p in ps[names[x]]:
                    for g2, h2, r in ps[names[y]]:
                        o = min(h[1],h2[1])-max(h[0],h2[0])
                        if o > 1e-6 and p[0] < r[2] and r[0] < p[2] and p[1] < r[3] and r[1] < p[3] and (v := g.intersection(g2).area*o) > .05:
                            k = names[y]+' / '+names[x]; worst[k] = max(worst.get(k,(0,0)), (round(v,2), i))
    return worst
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    dg = lambda *w: [round(-x/9,2) for x in w]
    print('\n=== sum\nframes', len(F), 'after giving off, left', dg(after['up'],after['lo']), 'lever', after['v'], '| end left', dg(st['up'],st['lo']), 'right', dg(-st['gu'],-st['gl']), 'sectors', round(st['su'],2), round(st['sl'],2), 'lever', st['v'])
    worst = {}
    with ProcessPoolExecutor(4) as ex:
        for w in ex.map(check, [list(range(i,len(F),4)) for i in range(4)]):
            for k, v in w.items(): worst[k] = max(worst.get(k,(0,0)), v)
    print(len(B), 'bodies, every pair, every frame:'); [print('  shared', v[0], 'mm3 frame', v[1], k, '|', F[v[1]]['step'][:60]) for k, v in sorted(worst.items(), key=lambda q: -q[1][0])]
    json.dump({'bodies': {n: {'pivot': [c[0],-c[1]], 'prisms': [{'tris': c0.tri(g), 'z': h} for g, h in b]} for n, (b, c) in B.items()}, 'frames': F, 'angles': [ang(f) for f in F], 'lock_dir': [float(LD[0]),float(-LD[1])], 'lock2_dir': [float(LD2[0]),float(-LD2[1])], 'collision': worst}, open(os.path.join(H,'sum-cycle.json'),'w'), default=float)
