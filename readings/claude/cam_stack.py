"""All 28 cams, their followers and the carry gears as solid parts (t-130). Lengths in mm from the cam shaft B, x right, y down as on the sheets, crank angle = the cam plans' (drawn at 72).
DRAWN cams: my outlines from A/168, A/169, A/170. TURNED: the drawn partner half a turn round. MADE (1, 2, 5, 6): these four can't be turned copies, because on A/159 their
follower arms push the opposite way, so each is cut by its own A/159 arm moving through the partner's movement; Babbage's surviving pieces of 1A, 2A, 5A, 6A are then a test.
Heights and thicknesses: A/163. Follower positions come from contact alone."""
import json, os, sys, numpy as np
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from shapely import affinity
H = os.path.dirname(os.path.abspath(__file__)); J = lambda p: json.load(open(os.path.join(H,p),encoding='utf8')); PX = 294.4/25.4; DRAWN = 72.
# A/163: top and bottom ink line of each cam, px, 28 down to 1; the framing plates lie between
Z = [81.5,103.5,138.75,161,168.25,189.5,247,268.75,276,297.25,354,376.25,384.25,407,462.25,484.75,491.5,513,570,592,598.5,620,656.5,676.5, 714.75,731.5,738,754,760.25,776.5,782.5,797.75,804.25,821.5,849.5,865.5,871.75,889,916.5,933.5,939.75,955.5,962,977.5,984,999.5,1005.5,1021.5,1027.5,1044.25,1050.25,1066.75,1073.5,1089.25,1095.5,1112]
S163 = (703.5-118.5)/12.92/25.4; LEV = {28-i: tuple(round((1118.75-Z[2*i+k])/S163,2) for k in (1,0)) for i in range(28)}
V, L, O = J('../codex/outlines-cams-vertical.json'), J('../codex/outlines-cams-locks.json'), J('../codex/outlines-cams-opposite.json'); CV, CL = J('outlines-cams-vertical.json'), J('outlines-cams-locks.json')
A1, A2 = J('outlines-cams.json'), J('outlines-cams-left.json'); K1, K2 = J('../codex/outlines-cams.json')['parts'], J('../codex/outlines-cams-left.json')['parts']
rel = lambda p, c: (np.array(p,float)[:,:2]-np.array(c[:2]))/PX
def polar(p): p = np.array(p); a = np.radians(p[:,0]); return np.c_[p[:,1]*np.sin(a),-p[:,1]*np.cos(a)]/PX
clean = lambda q: max(q.buffer(0).geoms,key=lambda g: g.area) if q.buffer(0).geom_type != 'Polygon' else q.buffer(0)
cam = {k: clean(Polygon(polar(C['cams'][n]))) for C, m in ((CV,{10:'10',9:'9',3:'step dots',4:'step dash'}),(CL,{7:'7',8:'8',16:'solid',15:'long dash'})) for k, n in m.items()}
for D, ks in ((A1,(27,28)),(A2,(23,24,25,26))):
    for k in ks: cam[k] = clean(Polygon(rel(D[f'cam{k}'],D['circles']['shaft'])))
rot = lambda g, a, o=(0,0): affinity.rotate(g,a,origin=tuple(o))        # + = clockwise on the sheet, since y is down
# ---- followers: {cam: working solid}, pivot, boss radius
F = {}
def join(q):
    g = unary_union(q)
    if g.geom_type != 'Polygon': a = sorted(g.geoms,key=lambda x: -x.area); n = [round(x.area,1) for x in a]; g = clean(g.buffer(1.5).buffer(-1.5)); print('joined pieces of',n,'mm2, left out',round(sum(n)-g.area,1))
    return Polygon(g.exterior)
def arm(D, name, B, boss, c, extra=None):
    q = [Polygon(rel(D['parts'][name]['px'],B)).buffer(0), Point(*c).buffer(boss,48)]; return join(q)
def vert(D, lo, hi, a_lo, a_hi, pv, B, roller=None):
    c = (np.array(D['centers_px'][pv])-B)/PX; f = {lo: arm(D,a_lo,B,16.1,c), hi: arm(D,a_hi,B,16.1,c)}
    F[lo] = dict(pair=(lo,hi),pivot=c,work=f,roller=None)
    if roller: q = (np.array(D['centers_px'][roller[0]])-B)/PX; F[lo]['roller'] = (hi,Point(*q).buffer(roller[1]/PX,64)); 
vert(V,3,4,'8N1','8N2','8G',V['centers_px']['B']); vert(V,9,10,'5I1','5I2','5E',V['centers_px']['B'],('2E',174.66)); vert(L,7,8,'7L1','7L2','7A_axis',L['centers_px']['B']); vert(L,15,16,'2V1','2V2','2D',L['centers_px']['B'])
OB = O['centers_px']['B_right']; vert(O,1,2,'3R1','3R2','3G',OB); vert(O,5,6,'4P1','4P2','4A_axis',OB)
def circ(lo, hi, pv, frame, K, A):
    B = A['circles']['shaft'][:2]; c = (np.array(A['circles'][pv][:2])-B)/PX; R = {k: Point(*((np.array(A['circles'][f'roller{k}'][:2])-B)/PX)).buffer(A['circles'][f'roller{k}'][2]/PX,64) for k in (lo,hi)}
    F[lo] = dict(pair=(lo,hi),pivot=c,work=R,roller=None,arm=join([Polygon(rel(K[frame]['px'],B)).buffer(0),Point(*c).buffer(K['I_boss' if lo == 27 else 'H_boss' if lo == 25 else 'K_boss']['radius_px']/PX,48)]+[r.buffer(-5) for r in R.values()]))
circ(27,28,'pivot_pin','follower_frame',K1,A1); circ(25,26,'pivotH_pin','figure_frame',K2,A2); circ(23,24,'pivotK_pin','warning_frame',K2,A2)
# ---- contact: how far may each follower swing at each crank angle?
SW = np.arange(-22,22.001,.1); STEP = .5; T = np.arange(0,360,STEP); TOL = .06           # mm: ink line thickness
def dense(g): r = g.exterior; n = int(r.length/.3); return np.array([r.interpolate(i/n,normalized=True).coords[0] for i in range(n)])
def rim(g):
    a = np.radians(np.arange(0,360,.05)); p = np.array(g.exterior.coords)[:-1]; t = np.unwrap(np.arctan2(p[:,1],p[:,0])); r = np.hypot(*p.T)
    if t[-1] < t[0]: t, r = t[::-1], r[::-1]
    q = np.array(g.exterior.segmentize(.1).coords)[:-1]; t = np.degrees(np.arctan2(q[:,1],q[:,0]))%360; o = np.argsort(t); return np.interp(np.degrees(a),t[o],np.hypot(*q.T)[o],period=360)
def swing_tables(solid, c):
    p = dense(solid); p = p[np.hypot(*p.T) < 169]-c; w = np.radians(SW)[:,None]; x = p[:,0]*np.cos(w)-p[:,1]*np.sin(w)+c[0]; y = p[:,0]*np.sin(w)+p[:,1]*np.cos(w)+c[1]; return np.hypot(x,y), np.degrees(np.arctan2(y,x))
def limits(solid, c, k):
    """one number for each crank angle: the swing at which this follower touches its cam, and which side is free"""
    R, A = swing_tables(solid,c); r = rim(cam[k]); out = []
    for t in T: g = (R-r[(((A+(t-DRAWN))%360)/.05).astype(int)%7200]).min(1); out.append(g)       # cam turned anticlockwise by t-72 = follower turned clockwise by as much
    return np.array(out)                                                                            # clearance, crank x swing
def solve(lo):
    f = F[lo]; G = {k: limits(f['work'][k] if not (f['roller'] and f['roller'][0] == k) else f['roller'][1],f['pivot'],k) for k in f['pair']}; e = {}
    for k, g in G.items():
        ok = g > -TOL; side = 1 if ok[:,-1].mean() > ok[:,0].mean() else -1; v = []
        for i in range(len(T)):
            b = np.flatnonzero(~ok[i]); j = (b.max() if side > 0 else b.min()) if len(b) else (0 if side > 0 else len(SW)-1); n = j+side
            v.append(SW[j]+(SW[n]-SW[j])*(-TOL-g[i,j])/(g[i,n]-g[i,j]) if len(b) and 0 <= n < len(SW) else SW[j])
        e[k] = (side,np.array(v))
    a, b = f['pair']; assert e[a][0] != e[b][0], (lo,'both followers push the same way'); up, dn = (e[a][1],e[b][1]) if e[a][0] > 0 else (e[b][1],e[a][1]); p = 0.; o = []
    for i in np.tile(np.arange(len(T)),3): p = min(max(p,up[i]),dn[i]) if up[i] <= dn[i]+.3 or lo in (9,11) else (up[i]+dn[i])/2; o.append(p)
    f['th'] = np.array(o[-len(T):]); f['play'] = dn-up; f['side'] = {k: e[k][0] for k in e}; return f
def moves(th):
    z = (th-th.min())/np.ptp(th); d = np.abs(np.diff(np.r_[z,z[0]])) > .004; e = np.flatnonzero(np.diff(np.r_[0,d.astype(int),0])); return [(float(T[i]),float(T[min(j,len(T)-1)]),round(float(z[i]),2),round(float(z[min(j,len(T)-1)]),2)) for i, j in zip(e[::2],e[1::2]) if j-i > 2]
def make(lo, frm):
    """cut cams lo, lo+1 with their own arms: same movement as pair `frm`, half a turn later. The A/159 arms are drawn at one end of their swing."""
    f, q = F[lo], F[frm]; z = (q['th']-q['th'].min())/np.ptp(q['th']); z = np.interp((T-180)%360,T,z,period=360); amp = np.ptp(q['th'])
    out = {k: np.hypot(*(dense(f['work'][k])).T).min() for k in f['pair']}; high = max(out,key=out.get); f['ends'] = out
    # lo trails and hi leads, so the same cam action needs the opposite swing. Swade p. 169: 1A lifts, 4A lifts; 5A unlocks, 8A unlocks. Trailing arm out = lifted / unlocked = the partner's leading arm out
    lead = q['pair'][1]; z = z if q['side'][lead] > 0 else 1-z                                       # z = 1: the partner's leading arm is pushed out
    sg = f['side_out'][lo]; now = 1. if high == lo else 0.; f['th'] = sg*amp*(z-now)
    for k in f['pair']:
        R, A = swing_tables(f['work'][k],f['pivot']); r = np.full(7200,1911/PX); w = f['th']; fine = np.arange(0,360,.05); idx = np.clip(((np.interp(fine,T,w,period=360)+22)/.1).round().astype(int),0,len(SW)-1)
        near = R.min(0) < 1911/PX+.5; R, A = R[:,near], A[:,near]
        for t, i in zip(fine,idx): b = ((A[i]+(t-DRAWN))%360/.05).astype(int)%7200; np.minimum.at(r,b,R[i])
        a = np.radians(np.arange(7200)*.05); cam[k] = Polygon(np.c_[r*np.cos(a),r*np.sin(a)]).simplify(.01).buffer(0)
def outward(f, k): d = dense(f['work'][k]); c = f['pivot']; g = d[np.hypot(*d.T).argmin()]; v = g-c; t = np.array([-v[1],v[0]]); return 1 if t@g > 0 else -1     # clockwise swing carries the tip away from the shaft?
# ---- our one change to Babbage's lock cams (t-140): every lock lets go EASE degrees of crank sooner. As drawn, the flat foot on 7A, about 3 degrees wide, holds the lock in that much longer than the cam's own top does,
# and a carry through all 31 figures runs out of time. The foot loses TRIM degrees at the corner that leaves last, the top of 7A one degree (half a degree more than needed, so the pair pinches no harder than his), and 8A pushes out EASE sooner. `python cam_stack.py drawn` keeps his.
EASE, TRIM = (0.,0.) if 'drawn' in sys.argv else (2.5,2.)
def trim(k, lo):
    g = F[lo]['work'][k]; d = dense(g); r = np.hypot(*d.T); A = np.degrees(np.arctan2(d[:,1],d[:,0])); a0 = A[r.argmin()]; m = (r < r.min()+.4)&(abs((A-a0+180)%360-180) < 6); c = A[m].min()+TRIM; r0 = r.min()
    at = lambda a, q: (q*np.cos(np.radians(a)),q*np.sin(np.radians(a))); F[lo]['work'][k] = clean(g.difference(Polygon([at(c,r0-2),at(c,r0),at(c-3.8,r0+14),at(c-TRIM-9,r0+14),at(c-9,r0-2)])))      # a bevel nearly parallel to the foot's own side: shallower ones let the cam's edge catch it
def sooner(k, by, falls):
    """the cam's rim with every release flank moved `by` degrees earlier; the flat parts beside it shrink and grow"""
    r = rim(cam[k]); n = round(by/.05); mid = (np.percentile(r,5)+np.percentile(r,95))/2; idx = np.arange(7200); q = r.copy(); w = np.zeros(7200,bool); u = (r < mid) if falls else (r > mid); e = np.flatnonzero(u&~np.roll(u,1))      # the middle of each release flank
    steep = lambda i: abs(r[(i+10)%7200]-r[(i-10)%7200]) > 1.                    # more than 1 mm in one degree; his flanks climb about 2.6
    for i in e:
        a = b = i
        while steep(a): a -= 1
        while steep(b): b += 1
        w[np.arange(a-n,b+1)%7200] = True
    q[w] = r[(idx[w]+n)%7200]; a = np.radians(idx*.05); cam[k] = Polygon(np.c_[q*np.cos(a),q*np.sin(a)]).simplify(.01).buffer(0); SRC[k] = 'eased'; return len(e)
turned = {17:27,18:28,19:25,20:26,21:23,22:24,11:9,12:10,13:15,14:16}; SRC = {k: 'drawn' for k in cam}
if EASE: SRC_N = trim(7,7), sooner(7,EASE-TRIM+.5,True), sooner(8,EASE,False); trim(6,5); assert SRC_N[1:] == (4,4), SRC_N
for lo in (3,7,9,15,23,25,27): solve(lo)
for lo, frm in ((1,3),(5,7)): F[lo]['side_out'] = {k: outward(F[lo],k) for k in F[lo]['pair']}; make(lo,frm); SRC[lo] = SRC[lo+1] = 'made'
if EASE: w = F[5]['th'].copy(); solve(5); print('5/6 cut and solved again: greatest difference from the wanted swing %.2f degrees'%abs(F[5]['th']-w-np.median(F[5]['th']-w)).max())
piv = lambda n: (np.array(O['centers_px'][n])-OB)/PX; ang = lambda p: np.degrees(np.arctan2(p[1],p[0]))
for lo, frm, pv in ((17,27,None),(19,25,None),(21,23,None),(11,9,'6E'),(13,15,'6D')):
    d = 0. if pv is None else ang(piv(pv))-ang(F[frm]['pivot']); q = F[frm]; m = {frm: lo, frm+1: lo+1}
    F[lo] = dict(pair=(lo,lo+1),pivot=np.array(rot(Point(*q['pivot']),d).coords[0]),work={m[k]: rot(v,d) for k, v in q['work'].items()},roller=q['roller'] and (m[q['roller'][0]],rot(q['roller'][1],d)),th=np.interp((T-180)%360,T,q['th'],period=360),play=q['play'],side={m[k]: v for k, v in q['side'].items()})
    if 'arm' in q: F[lo]['arm'] = rot(q['arm'],d)
    for k in (frm,frm+1): cam[m[k]] = rot(cam[k],d+180); SRC[m[k]] = 'turned'
def recut(lo):
    """Our odd column is mirrored, as the museum's is, so its drive arms and restoring arms turn the other way and their racks must travel the other way (Swade p. 162).
    Same follower and rollers; the two cams are cut again for the opposite swing at the same times. The museum's cam list (p. 160) shows the same exchange: 28A restores but 18A returns, 26A gives off but 20A returns."""
    f = F[lo]; f['th'] = f['th'].max()+f['th'].min()-f['th']; fine = np.arange(0,360,.05); idx = np.clip(((np.interp(fine,T,f['th'],period=360)+22)/.1).round().astype(int),0,len(SW)-1); f.pop('play',None)
    for k in f['pair']:
        R, A = swing_tables(f['work'][k],f['pivot']); r = np.full(7200,170.)
        for t, i in zip(fine,idx): b = ((A[i]+(t-DRAWN))%360/.05).astype(int)%7200; np.minimum.at(r,b,R[i])
        assert r.max() < 169.9, (k,'gaps'); a = np.radians(np.arange(7200)*.05); cam[k] = Polygon(np.c_[r*np.cos(a),r*np.sin(a)]).simplify(.01).buffer(0); SRC[k] = 'recut'
def his(lo, a1, a2, pv, roller=None):
    """Babbage's own followers 6H and 6T, traced from A/159, in place of our turned copies (follower_6h.py). 6H's long arm bows round the shaft 5E; the copy ran through it"""
    c = piv(pv); F[lo] = dict(pair=(lo,lo+1),pivot=c,work={lo: arm(O,a1,OB,16.1,c), lo+1: arm(O,a2,OB,16.1,c)},roller=roller and (lo+1,Point(*piv(roller)).buffer(174.66/PX,64))); solve(lo)
his(11,'6H1','6H2','6E','9E'); his(13,'6T1','6T2','6D')
def relieve(lo, k):
    """OURS (t-144): 9A and 10A as drawn both push at once for about nine degrees (t-129). The follower goes by 10A; 9A loses only the metal it would then pass through. The movement does not change."""
    f = F[lo]; R, A = swing_tables(f['work'][k],f['pivot']); r0 = rim(cam[k]); r = r0.copy(); fine = np.arange(0,360,.05); idx = np.clip(((np.interp(fine,T,f['th'],period=360)+22)/.1).round().astype(int),0,len(SW)-1); near = R.min(0) < r0.max()+1; R, A = R[:,near], A[:,near]
    for t, i in zip(fine,idx): b = ((A[i]+(t-DRAWN))%360/.05).astype(int)%7200; np.minimum.at(r,b,R[i]-.05)
    cut = r0-r; a = np.radians(np.arange(7200)*.05); cam[k] = Polygon(np.c_[r*np.cos(a),r*np.sin(a)]).simplify(.01).buffer(0); SRC[k] = 'relieved'; print(f'cam {k}A relieved: at most {cut.max():.2f} mm, over {(cut > .2).sum()*.05:.1f} degrees of its rim')
relieve(9,9); relieve(11,11)
for lo in (17,19,21): recut(lo)
def rises(k):
    """where a made or turned cam climbs, against Babbage's own piece on A/159: turn the piece until it fits, report the misfit in mm"""
    q = O['profiles'].get(f'{k}A'); 
    if not q: return None
    a, r = np.array(q['azimuth_deg'],float), np.array(q['radius_px'],float)/PX; R = rim(cam[k]); a, r = a[np.isfinite(r)], r[np.isfinite(r)]; ix = lambda x: ((a+x)%360/.05).round().astype(int)%7200; e0 = [np.median(abs(R[ix(x)]-r)) for x in np.arange(0,360,.5)]; c = .5*np.argmin(e0); s = np.arange(c-2,c+2,.05); e = np.array([np.median(abs(R[ix(x)]-r)) for x in s]); i = e.argmin(); d = np.interp(a+s[i],np.arange(7200)*.05,R,period=360)-r; return s[i], float(np.median(abs(d))), float(np.percentile(abs(d),95)), float(np.ptp(r))
CARRY_BACK = 1.017
def gears():
    P = J('../codex/outlines-carry-drive.json')['parts']; c7, c2 = P['7N']['center_px'], P['2F']['center_px']; g = lambda n, c: Polygon(rel(P[n]['px'],c)).buffer(0)
    w = g('7N',c7).difference(unary_union([g(f'7N_window_{i}',c7) for i in range(6)])); arm7 = unary_union([g(n,c7) for n in ('7P','7u_SW','7u_NE')]).difference(g('1A',c7)); return dict(wheel=w,starter=arm7,pinion=unary_union([g('2F',c2)]),finger=unary_union([g('2C',c2),g('2u',c2)]),at=((np.array(c2)-c7)/PX).tolist(),**detent(P,g,np.array(c7,float),np.array(c2,float)))
def detent(P, g, c7, c2):
    '''What holds the carry shaft between carries (added 24 December): register disc 2D (A/165), and the sprung roller 6J on its bell crank 4G (A/160). Codex set the roller into the notch and the pivot with it. seat: the parts of 7P and 2C that lie against their wheels; their noses stand clear of the teeth (A/165 fig. 4)'''
    R = float(np.hypot(*(c2-c7)))/PX; tip = lambda n, c: float(np.hypot(*rel(P[n]['px'],c).T).max()); q = J('../codex/outlines-carry-drive.json')['contact']['detent']; e = lambda k: ((np.array(P[k]['center_px'])-P['n']['center_px'])/PX).tolist(); f = lambda k: Polygon(rel(P[k]['px'],P['n']['center_px'])).buffer(0)
    o = g('2D',c2); rim = o.difference(g('2D_step',c2)); web = o.intersection(g('2D_step',c2))
    return dict(starterSeat=unary_union([g(n,c7) for n in ('7P','7u_SW','7u_NE')]).difference(g('1A',c7)).intersection(Point(0,0).buffer(R-tip('2F',c2)-.6,96)),fingerSeat=unary_union([g('2C',c2),g('2u',c2)]).intersection(Point(0,0).buffer(R-tip('7N',c7)-.6,96)),
        register=o,registerRim=rim,registerWeb=web,roller=((np.array(q['roller_center_registered_px'])-c2)/PX).tolist(),pivot=((np.array(q['pivot_registered_px'])-c2)/PX).tolist(),spring=e('4e'),foot=e('m'),armLong=f('4G1').difference(Point(*((np.array(q['roller_center_registered_px'])-q['pivot_registered_px'])/PX)).buffer(P['6J']['radius_px']/PX+1,48)),armShort=f('4G2'),radii=[P[k]['radius_px']/PX for k in ('6J','4c','n','4G_boss','4G1_eye','4e','4G2_eye','m')])
def gears_moved():
    '''The same, swung round the big wheel until the pinion's shaft stands on the line of the carry shafts, which went 1.02 mm to the back when the columns took two degrees each (t-142, web_export.py). OURS: half a degree, everything together, so the teeth meet as before'''
    from shapely.affinity import rotate; o = gears(); x, y = o['at']; r = np.hypot(x,y); x2 = x-CARRY_BACK; y2 = np.sign(y)*np.sqrt(r*r-x2*x2); d = np.degrees(np.arctan2(y2,x2)-np.arctan2(y,x)); print('carry gears swung %.2f degrees'%d,[x,y],[x2,y2]); t = lambda p: [float(p[0]*np.cos(np.radians(d))-p[1]*np.sin(np.radians(d))),float(p[0]*np.sin(np.radians(d))+p[1]*np.cos(np.radians(d)))]; return {k: [float(x2),float(y2)] if k == 'at' else v if k == 'radii' else t(v) if isinstance(v,list) else rotate(v,d,origin=(0,0)) for k,v in o.items()}
MOVES = {1:'Right wheels’ shaft, up and down',3:'Left wheels’ shaft, up and down',5:'Left locks',7:'Right locks',9:'Sectors, up and down',11:'Third column’s sectors, up and down',13:'Third column’s carry levers, up and down',15:'Carry levers, up and down',17:'Restoring arms',19:'Drive arms',21:'Third column’s lever reset',23:'Carry lever reset',25:'Left wheels’ drive arms',27:'Third column’s restoring arms'}
KEY = {1:'gz',5:'even',7:'odd',9:'sz',15:'dz',17:'T',19:'arm',23:'a'}               # the pairs our two columns use, and the adder's table each one makes
def drawn_only(p):
    '''Babbage's locks exactly as drawn: just their two swings, and the carry setting that suited them best. A control: with these a carry through all 31 figures must fail'''
    json.dump(dict(followers={k: dict(th=[round(float(x),3) for x in F[k]['th']]) for k in (5,7)},c=[[73.,177.21052631578948,-720.],[253.,357.2105263157895,-1440.]],late=31.5),open(p,'w'),separators=(',',':'))
def export(p):
    f3 = lambda g, t=.02: [[[round(x,3),round(-y,3)] for x, y in r.coords[:-1]] for q in (g.geoms if hasattr(g,'geoms') else [g]) for q in [q.simplify(t)] for r in (q.exterior,*q.interiors)]
    o = dict(drawn=DRAWN,step=STEP,cams={k: dict(p=f3(cam[k])[0],z=LEV[k],src=SRC[k]) for k in sorted(cam)},followers={},R=O['centers_px'] and round(219.5/PX,3)); a = lambda p: [round(float(p[0]),3),round(float(-p[1]),3)]
    for lo, f in F.items():
        A, B = LEV[lo], LEV[lo+1]; s = []                                               # sliding arms lie in their cam's plane; a roller's arm lies in the gap beside its cam
        for k in f['pair']:
            z = LEV[k]; ro = f['roller'] and f['roller'][0] == k
            if lo > 16: s.append(dict(p=f3(f['work'][k])[0],z=z,cam=k,kind='roller'))
            elif ro: g = (LEV[lo][1],LEV[k][0]); s += [dict(p=f3(f['roller'][1])[0],z=z,cam=k,kind='roller'),dict(p=f3(f['work'][k])[0],z=(round(g[0]+2,2),round(g[1]-2,2)),cam=0,kind='arm')]
            else: s.append(dict(p=f3(f['work'][k])[0],z=z,cam=k,kind='slider'))
        if lo > 16: m = (A[1]+B[0])/2; s.append(dict(p=f3(f['arm'])[0],z=(round(m-6.35,2),round(m+6.35,2)),cam=0,kind='arm'))
        o['followers'][lo] = dict(pair=f['pair'],pivot=a(f['pivot']),parts=s,th=[round(float(x),3) for x in f['th']],moves=MOVES[lo],key=KEY.get(lo),src=SRC[lo])
    G = gears_moved(); o['gears'] = {k: f3(v,.05) if hasattr(v,'area') else [round(x,3) for x in v] if k == 'radii' else a(v) for k, v in G.items()}; json.dump(o,open(p,'w'),separators=(',',':')); print('wrote',os.path.getsize(p)//1024,'KB')
if __name__ == '__main__':
    WEB = os.path.join(H,'../../site/'); drawn_only(WEB+'locks-drawn.json') if 'drawn' in sys.argv else export(WEB+'drive.json')
    print('scale A/163 %.3f px/mm'%S163,'thickness mm, circular',np.mean([b-a for k,(a,b) in LEV.items() if k > 16]).round(2),'vertical',np.mean([b-a for k,(a,b) in LEV.items() if k < 17]).round(2))
    for lo in sorted(F): f = F[lo]; print(f"{lo:2}/{lo+1:<2} {SRC[lo]:7} swing {np.ptp(f['th']):6.2f}  worst squeeze {min(f['play'].min(),0) if 'play' in f else 0:6.2f}  moves",moves(f['th']))
    for k in sorted(cam):
        if SRC[k] != 'drawn' or k in (3,4,7,8,15,16): r = rises(k); print(k,SRC[k],'no piece' if r is None else 'against A/159: turned %.1f, median %.2f mm, 95%% %.2f mm, climb %.1f mm'%r)
