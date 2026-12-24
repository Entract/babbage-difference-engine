"""Does each contact push the driven part the right way? (t-124)
At each contact the normal is taken from the thin overlap sliver and oriented along the driver's motion.
arm_mm = signed lever arm of that push about the driven part's pivot: + turns it clockwise on the sheet.
angle = degrees between the push and the driven part's own direction of travel; near 90 = wedging."""
from push_test import *
print('\n--- force')
def contact(driver, dc, dsign, driven, pc):
    g = driver.intersection(driven)
    if g.area <= 0: return None
    if g.geom_type != 'Polygon': g = max((x for x in g.geoms if x.area > 0), key=lambda x: x.area)
    q = np.array(g.minimum_rotated_rectangle.exterior.coords); e = q[1:3]-q[:2]; e = [q[1]-q[0], q[2]-q[1]]; n = e[int(np.hypot(*e[0]) > np.hypot(*e[1]))]; ln = np.hypot(*n)
    if ln < 1e-9: return None
    n = n/ln; p = np.array(g.centroid.coords[0]); r = p-np.array(dc); v = dsign*np.array([-r[1], r[0]])       # clockwise on sheet, y down
    if v@n < 0: n = -n
    s = p-np.array(pc); arm = s[0]*n[1]-s[1]*n[0]; return float(arm), float(np.degrees(np.arccos(min(1,abs(arm)/np.hypot(*s)))))
def run(name, ws, drv, dc, dsign, part, pc, a, want, limit=25, step=.05):
    out = []
    for w in ws:
        k = 0; dg = drv(w)
        while (o := dg.intersection(rot(part, a, pc))).area > TOL:
            c = contact(dg, dc, dsign, rot(part, a, pc), pc)
            if c: out.append((round(float(w),2), round(a,2), round(c[0],1), round(c[1])))
            if c and np.sign(c[0]) != want:
                print(f'{name}: BLOCKED at driver {w:.1f}, driven {a:.2f}: contact pushes it the other way (arm {c[0]:.1f} mm)'); return {'result':'blocked','driver':float(w),'driven':a}
            a += want*step; k += 1
            if k*step > limit: print(name,'jam'); return {'result':'jam'}
    an = [x[3] for x in out]; print(f'{name}: driven to {a:.2f}; contacts {len(out)}; push angle median {np.median(an) if an else None}, worst {max(an) if an else None}'); return {'result':'moved','driven':a,'median_angle':float(np.median(an)) if an else None,'worst_angle':max(an) if an else None}
F = {}
F['warning'] = run('nib pushes claw, wheel anticlockwise', np.arange(12,-4.01,-.1), lambda w: rot(nib,w), (0,0), -1, claw, W, 0., +1)
F['warning_wrong_way'] = run('nib meets claw, wheel CLOCKWISE', np.arange(0,14,.1), lambda w: rot(nib,w), (0,0), +1, claw, W, 0., +1)
F['arm'] = run('arm block pushes warned lever', np.arange(0,-360,-.25), lambda t: rot(blk,t,C), C, -1, pad, W, V['warned'], +1)
F['arm_wrong_way'] = run('arm block CLOCKWISE meets warned lever', np.arange(0,360,.25), lambda t: rot(blk,t,C), C, +1, pad, W, V['warned'], +1)
F['horn'] = run('horn pushes upper wheel', np.arange(V['warned'],V['carried']+.01,.1), lambda v: rot(horns,v,W), W, +1, teeth, (0,0), 0., -1, 6, .02)
json.dump(F, open(os.path.join(H,'push-force.json'),'w'), indent=1, default=float)
