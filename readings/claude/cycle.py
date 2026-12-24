"""One full carry cycle, two digits: contact for every push, a spring for the latch, a wedge for the lock (t-125).
Scripted motions are only the ones the crank would give: lower wheel, lock, warning axis lift and turn, carry axis."""
import cell as c0
from latch_test import *
PITCH, DROP, K0, z = c0.PITCH, c0.DROP, c0.K, c0.z
V_, D_ = curve(); SEAT = lock_in(0., full=True)[1]; OUT = 5.4
stop = Q['reset_stop']; tip = stop.intersection(box(-1e3,-1e3,1e3,(4952-O[1])/S))
B = dict(c0.bodies)
B['support'] = ([(unary_union([Q['support_arm'],Point(*PV).buffer(81/S,48)]).union(Point(*W).buffer(214/S,96)).difference(Point(*W).buffer(147.5/S,96)), z(1861-K0,1900-K0)), (Point(*PV).buffer(Rh*.97,48), z(1610-K0,1861-K0)), (Q['spring_case'], z(1726-K0,1861-K0))], tuple(W))
B['detent'] = ([(detent, z(1726.2-K0,1816.8-K0))], tuple(PV))
B['reset_stop'] = ([(stop, z(1656-11,1694.6-11)), (tip, z(1656-11,1856-11))], (0,0))
B['lock'] = ([(Q['lock'], z(1560,2190))], (0,0))
F = []; st = dict(lo=9.,up=0.,v=0.,a=0.,d=0.,s=SEAT,dz=0.,t=c0.T0,step='')
def frame(**k): st.update(k); st['d'] = ride(st['v']); F.append({k: (x if isinstance(x,str) else float(x)) for k, x in st.items()})
def rest():
    g = settle(st['v'],V_,D_); v0 = st['v']
    for q in (.5,1.): frame(v=v0+(g-v0)*q)
def lock(on):
    if not on:
        for q in np.linspace(0,1,7)[1:]: frame(s=SEAT+(OUT-SEAT)*q)
        return
    for n in ('lo','up'):
        r = lock_in(st[n], full=True); assert r, f'lock fouls on {n} wheel at {st[n]}'
        st['_'+n] = r[0]
    a, b = (st['lo'],st['up']), (st.pop('_lo'),st.pop('_up'))
    for q in np.linspace(0,1,7)[1:]: k = max(0,(q-.6)/.4); frame(s=OUT+(SEAT-OUT)*q, lo=a[0]+(b[0]-a[0])*k, up=a[1]+(b[1]-a[1])*k)
st['step'] = 'The lock slides out and frees both wheels'; [frame() for _ in range(4)]; lock(False)
st['step'] = 'Adding 1: the lower wheel turns from 9 to 0 and nudges the lever'
for w in np.linspace(st['lo'],0,31): frame(lo=w, v=push(rot(nib,w), claw, W, st['v'], +1, 12))
st['step'] = 'The spring latch clicks into its second notch: a carry is due'; rest(); [frame() for _ in range(4)]
st['step'] = 'The lock checks both wheels, then frees them'; lock(True); lock(False)
st['step'] = 'The lever drops to the level of the upper wheel'
for q in np.linspace(0,1,9)[1:]: frame(dz=-DROP*q)
st['step'] = 'The carry arm pushes the lever, and the lever turns the upper wheel'
for t in np.arange(c0.T0, c0.T0-84, -2.):
    v = push(rot(blk,t,C), pad, W, st['v'], +1, 25); frame(t=t, v=v, up=push(rot(horns,v,W), teeth, (0,0), st['up'], -1, 12, .02))
rest(); REACHED = st['up']
st['step'] = 'The lock slides in and centres both wheels'; lock(True)
st['step'] = 'The lever lifts clear'
for q in np.linspace(1,0,9)[1:]: frame(dz=-DROP*q)
st['step'] = 'Reset: the shaft turns 17 degrees and the stop holds the lever back'
def abs_limit(a, v):      # stop holds the lever; turn it back relative to the shaft until clear
    while rot(limb, a+v, W).intersection(tip).area > .02: v -= .05
    return v
for a in np.r_[np.linspace(0,17,13)[1:], np.linspace(17,0,11)[1:]]: frame(a=a, v=abs_limit(a, st['v']))
rest(); st['step'] = 'Done: 09 has become 10, and the lever is ready again'; [frame() for _ in range(10)]
def pose(n, f):
    b, c = B[n]; dz = f['dz'] if n in ('lever','warning_shaft','support','detent') else 0; o = []
    for g, h in b:
        if n == 'detent': g = rot(rot(g,f['d'],PV),f['a'],W)
        elif n == 'lock': g = affinity.translate(g, *(-f['s']*LD))
        else: g = rot(g, {'upper_wheel':f['up'],'lower_wheel':f['lo'],'lever':f['a']+f['v'],'support':f['a'],'warning_shaft':f['a'],'arm':f['t'],'arm_below':f['t']-22.5}.get(n,0.), c)
        o.append((g,(h[0]+dz,h[1]+dz)))
    return o
if __name__ == '__main__':
    worst = {}; names = list(B)
    for i, f in enumerate(F):
        ps = {n: pose(n,f) for n in names}
        for x in range(len(names)):
            for y in range(x):
                for g, h in ps[names[x]]:
                    for g2, h2 in ps[names[y]]:
                        o = min(h[1],h2[1])-max(h[0],h2[0])
                        if o > 1e-6 and g.intersects(g2) and (v := g.intersection(g2).area*o) > .05:
                            k = names[y]+' / '+names[x]; worst[k] = max(worst.get(k,(0,0)), (round(v,2), i))
    print('\n=== cycle\nframes', len(F), 'carry moved upper wheel to', round(REACHED,2), 'lock centred it at', round(F[-1]['up'],2), 'final lever', F[-1]['v'], 'lower', round(F[-1]['lo'],2))
    for k, v in sorted(worst.items(), key=lambda q: -q[1][0]): print(' shared', v[0], 'mm3 frame', v[1], k, '|', F[v[1]]['step'])
    json.dump({'bodies': {n: {'pivot': [c[0],-c[1]], 'prisms': [{'tris': c0.tri(g), 'z': h} for g, h in b]} for n, (b, c) in B.items()}, 'frames': F, 'lock_dir': [float(LD[0]),float(-LD[1])], 'collision': worst}, open(os.path.join(H,f'cycle{SFX}.json'),'w'))
