"""Two-digit carry cell as prisms (outline + height range), moved by contact. Writes cell.json for Blender and checks every pair, every frame."""
from push_test import *
E = json.load(open(os.path.join(H,'heights.json')))['parts_px']; PITCH = 294.16; DROP = .34*25.4; ZR = 1840.9
ring = lambda a, b, c=(0,0): Point(*c).buffer(b/S,96).difference(Point(*c).buffer(a/S,96)) if a else Point(*c).buffer(b/S,96)
z = lambda a, b: (round((ZR-b)/S,3), round((ZR-a)/S,3))
K = 7.5   # px: page tilt between the lever's two views, from the horn and claw seen in both
def wheel(dy):
    q = lambda a, b: z(a+dy, b+dy)
    return [(teeth.difference(Point(0,0).buffer(495/S,96)), q(*E['left teeth'])), (ring(461,496), q(1602.3,1857.5)), (unary_union([rot(P['outer_nib'],90*k) for k in range(4)]).difference(Point(0,0).buffer(494/S,96)), q(1602.3,1782.1)),
            (unary_union([rot(P['inner_nib'],90*k) for k in range(4)]), q(1709.4,1804)), (ring(228,463), q(1803.7,1836.8)), (ring(199,230), q(1782.4,1889.2))]
stem = P['lever_stem']; bridge = horns.intersection(affinity.scale(stem.envelope, 1, 3)); wc = (np.array([2622,5300])-O)/S, (np.array([2752,5440])-O)/S
from shapely.geometry import box
foot = horns.intersection(box(wc[0][0],wc[0][1],wc[1][0],wc[1][1])); limb = (1703.8,1741.6)
lever = [(unary_union([P['lever_long_limb'],P['lever_detent_neck'],P['lever_detent_head'],stem]).difference(Point(*W).buffer(200/S,96)), z(*limb)), (pad, z(1747.4-K,1823.7-K)), (pad, z(*limb)), (horns, z(*E['horn'])),
         (bridge, z(limb[0], E['claw'][1])), (unary_union([claw,foot]), z(*E['claw'])), (ring(187,214.6,W), z(1610-K,1861-K))]
arm = lambda n: [(P['arm_bar'].difference(Point(*C).buffer(180/S,96)), z(1949.9-K+n*PITCH,1985.2-K+n*PITCH)), (blk, z(1874.1-K+n*PITCH,1949.9-K+n*PITCH)), (ring(134.5,187.6,C), z(1822.6-K+n*PITCH,2116-K+n*PITCH))]
bodies = {'upper_wheel': (wheel(0),(0,0)), 'lower_wheel': (wheel(PITCH),(0,0)), 'lever': (lever,tuple(W)), 'arm': (arm(0),tuple(C)), 'arm_below': (arm(1),tuple(C)),
 'warning_shaft': ([(ring(0,147,W), z(1350,2560)), (ring(147,186,W), z(1610-K,1861-K))],tuple(W)), 'carry_shaft': ([(ring(0,133.5,C), z(1700,2560))],tuple(C)), 'wheel_shaft': ([(ring(0,148,(0,0)), z(1450,2420))],(0,0))}
# contact-driven frames
F = []; st = dict(lo=9.,up=0.,lv=0.,t=0.,dz=0.)
def frame(**k): st.update(k); F.append(dict(st))
for _ in range(6): frame()
for w in np.linspace(9,0,37):
    frame(lo=float(w), lv=push(rot(nib,w), claw, W, st['lv'], +1, 12))
for s in np.linspace(0,1,13)[1:]: frame(dz=-DROP*float(s))
T0 = next(t for t in np.arange(0,-360,-.5) if rot(blk,t,C).intersection(rot(pad,st['lv'],W)).area > TOL)+14
def advance(t):
    lv = push(rot(blk,t,C), pad, W, st['lv'], +1, 25); frame(t=float(t), lv=lv, up=push(rot(horns,lv,W), teeth, (0,0), st['up'], -1, 12, .02))
for t in np.arange(T0, T0-84, -1.5): advance(t)
for _ in range(8): frame()
for f in F[:49+6]: f['t'] = float(T0)
def pose(n, f):
    b, c = bodies[n]; a = {'upper_wheel':f['up'],'lower_wheel':f['lo'],'lever':f['lv'],'arm':f['t'],'arm_below':f['t']-22.5}.get(n,0.); dz = f['dz'] if n in ('lever','warning_shaft') else 0
    return [(rot(g,a,c), (h[0]+dz,h[1]+dz)) for g, h in b]
worst = {}; names = list(bodies)
for i, f in enumerate(F):
    ps = {n: pose(n,f) for n in names}
    for x in range(len(names)):
        for y in range(x):
            for g, h in ps[names[x]]:
                for g2, h2 in ps[names[y]]:
                    o = min(h[1],h2[1])-max(h[0],h2[0])
                    if o > 1e-6 and (v := g.intersection(g2).area*o) > .02: 
                        k = names[y]+' / '+names[x]; worst[k] = max(worst.get(k,(0,0)), (round(v,3), i))
print('frames', len(F), 'end state', F[-1]); print('largest shared volume mm3 by pair (volume, frame):', worst or 'none')
pts = lambda g: [[[list(map(lambda q: round(q,4),(p[0],-p[1]))) for p in r.coords[:-1]] for r in (q.exterior,*q.interiors)] for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.area > .01]
import shapely
tri = lambda g: [[(round(p[0],4),round(-p[1],4)) for p in t.exterior.coords[:3]] for t in shapely.constrained_delaunay_triangles(shapely.set_precision(g.simplify(.004), .004)).geoms]
assert all(abs(sum(abs((t[1][0]-t[0][0])*(t[2][1]-t[0][1])-(t[2][0]-t[0][0])*(t[1][1]-t[0][1]))/2 for t in tri(g))-g.area) < .6 for b, c in bodies.values() for g, h in b), 'triangles do not cover the outline'
json.dump({'bodies': {n: {'pivot': [c[0],-c[1]], 'prisms': [{'loops': pts(g), 'tris': tri(g), 'z': h} for g, h in b]} for n, (b, c) in bodies.items()}, 'frames': F, 'collision': {k: v for k, v in worst.items()}}, open(os.path.join(H,f'cell{SFX}.json'),'w'))
