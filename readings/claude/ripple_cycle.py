"""The three-digit adder as solids: 199 + 1 = 200, every pair of bodies checked in every frame."""
from three_digit import *
import cell as c0
PITCH, K0, z, ring = c0.PITCH, c0.K, c0.z, c0.ring; PM = PITCH/S; dy = lambda a, b, k: z(a+k*PITCH, b+k*PITCH); down = lambda ps, k: [(g,(h[0]-k*PM,h[1]-k*PM)) for g, h in ps]
CS = json.load(open(os.path.join(H,'..','codex','outlines-sector.json')))['parts']; cs = lambda k: Polygon((np.array(CS[k]['px'])-O)/S).buffer(0)
B = {}; m = lambda g: at(rot(mir(g),PHI),RC)
for k in range(3):
    B[f'l{k}'] = (c0.wheel(k*PITCH),(0.,0.)); B[f'g{k}'] = ([(m(g),h) for g, h in c0.wheel(k*PITCH)],tuple(RC))
    B[f's{k}'] = ([(at(g,SC),dy(*h,k)) for g, h in ((s_web,(1592.6,1630.3)),(s_run[0],(1589.4,1749.9)),(s_run[1],(1592.6,1653.7)),(s_lug,(1497.8,1592.6)))], tuple(SC))
sup = [(unary_union([Q['support_arm'],Point(*PV).buffer(81/S,48)]).union(Point(*W).buffer(214/S,96)).difference(Point(*W).buffer(147.5/S,96)), z(1861-K0,1900-K0)), (Point(*PV).buffer(Rh*.97,48), z(1610-K0,1861-K0)), (Q['spring_case'], z(1726-K0,1861-K0))]
for k in range(2):
    B[f'lever{k}'] = (down(c0.lever,k),tuple(W)); B[f'support{k}'] = (down(sup,k),tuple(W)); B[f'detent{k}'] = (down([(detent, z(1726.2-K0,1816.8-K0))],k),tuple(PV)); B[f'arm{k}'] = (c0.arm(k),tuple(C))
B['reset_stops'] = ([p for k in (0,1) for p in down([(stop, z(1645,1683.6)), (tip, z(1645,1845))],k)],(0.,0.))
B['warning_shaft'] = ([(ring(0,147,W), z(1350,2850))]+down([(ring(147,186,W), z(1610-K0,1861-K0))],0)+down([(ring(147,186,W), z(1610-K0,1861-K0))],1),tuple(W))
B['carry_shaft'] = ([(ring(0,133.5,C), z(1700,2850))],tuple(C))
arms = lambda g, c: [p for k in range(3) for p in ((at(g.difference(Point(0,0).buffer(190/S,96)),c), dy(1621.9,1676.7,k)), (ring(148.5,197,c), dy(1621.9,1676.7,k)))]+[(ring(0,148,c), z(1450,2750))]
B['drive_l'] = (arms(blades,(0,0)),(0.,0.)); B['drive_g'] = (arms(g_arm,RC),tuple(RC))
B['zero_l'] = ([(Polygon(mm('zero_stop')), dy(1550.9,1585.4,k)) for k in range(3)],(0.,0.)); B['zero_g'] = ([(at(g_stop,RC), dy(1550.9,1585.4,k)) for k in range(3)],(0.,0.))
B['lock_l'] = ([(Q['lock'], z(1560,2480))],(0.,0.)); B['lock_g'] = ([(at(rot(Q['lock'],1.),RC), z(1560,2480))],(0.,0.))
B['restorer'] = ([p for k in range(3) for p in ((at(s_T.difference(Point(0,0).buffer(245/S,96)),SC),dy(1516.4,1560.7,k)),(ring(148.5,250,SC),dy(1516.4,1560.7,k)))]+[(ring(0,147,SC), z(1380,2800))], tuple(SC))
B['sector_stop'] = ([(at(s_stop.buffer(-.05),SC), z(1560,2560))]+[(at(s_key.buffer(-.12),SC), dy(1594,1629,k)) for k in range(3)],(0.,0.))
for side, f in (('l',lambda g: g),('g',lambda g: at(mir(g),RC))):      # combs: posts O, P, Q with a finger under each wheel; Codex's outlines and heights
    B['comb_'+side] = ([p for n in 'OPQ' for p in [(f(cs(n+'_post')), z(1500,2560))]+[(f(cs(n+'_finger')), dy(1563.5,1601.7,k)) for k in range(4)]],(0.,0.))
def place(n, f):
    """rotation, z shift, and slide for a body"""
    k = int(n[-1]) if n[-1].isdigit() else 0; r = 0.; dz = 0.; mv = (0.,0.)
    if n[:-1] in ('l','g','s') and len(n) == 2: r = f[n[0]][k]; dz = f['sz'] if n[0] == 's' else 0.
    elif n.startswith('lever'): r, dz = f['a']+f['v'][k], f['dz']
    elif n.startswith(('support','warning')): r, dz = f['a'], f['dz']
    elif n.startswith('detent'): r, dz = f['d'][k], f['dz']
    elif n.startswith('arm'): r = f['t']+22.5*(1-k)
    elif n == 'drive_g': r, dz = f['arm'], f['gz']
    elif n == 'zero_g': dz = f['gz']
    elif n == 'restorer': r, dz = f['T'], f['sz']
    elif n == 'lock_l': mv = tuple(-f['s1']*LD)
    elif n == 'lock_g': mv = tuple(-f['s2']*LD2)
    return float(r), float(dz), (float(mv[0]),float(mv[1]))
F = None
def frames():
    F = add(199,1); r = read(F[-1])[0]
    for f in F: f['d'] = [float(ride(x)) for x in f['v']]; f['step'] = f['step'].replace('{}', r); f['read'] = list(read(f))
    return F
def check(a):
    F, idx = a; worst = {}; names = list(B); solid = {n: [(g,h) for g, h in B[n][0]] for n in names}
    cache = {}
    for i in idx:
        ps = {}
        for n in names:
            r, dz, mv = p = place(n,F[i]); key = (n, r, mv, F[i]['a'] if n.startswith('detent') else 0)
            if key not in cache:
                q = []
                for g, h in solid[n]:
                    g = rot(g,r,B[n][1]) if r else g; g = rot(g,F[i]['a'],W) if n.startswith('detent') else at(g,mv); q.append((g,h,g.bounds))
                cache[key] = q
            ps[n] = [(g,(h[0]+dz,h[1]+dz),b) for g, h, b in cache[key]]
        if len(cache) > 600: cache.clear()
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
    F = frames(); print('\n=== solids  frames', len(F), 'bodies', len(B), 'solids', sum(len(b) for b, c in B.values()), 'reads', F[-1]['read']); worst = {}
    with ProcessPoolExecutor(5) as ex:
        for w in ex.map(check, [(F,list(range(i,len(F),5))) for i in range(5)]):
            for k, v in w.items(): worst[k] = max(worst.get(k,(0,0)), v)
    for k, v in sorted(worst.items(), key=lambda q: -q[1][0])[:16]: print('  shared', v[0], 'mm3 frame', v[1], k, '|', F[v[1]]['step'][:55])
    json.dump({'bodies': {n: {'pivot': [c[0],-c[1]], 'prisms': [{'tris': c0.tri(g), 'z': h} for g, h in b]} for n, (b, c) in B.items()}, 'poses': [{n: place(n,f) for n in B} for f in F], 'step': [f['step'] for f in F], 'read': [f['read'] for f in F], 'a': [f['a'] for f in F], 'collision': worst}, open(os.path.join(H,'ripple-cycle.json'),'w'), default=float)
