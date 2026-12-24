"""Everything the browser engine needs: traced shapes, axes, latch curve, timing tables. No answers and no recorded motion."""
from crank import *
from three_digit import LD2
import cam_shafts as cs, cam_all, shapely
r5 = lambda v: [round(float(x),5) for x in v]
def rings(g): return [[r5(p) for p in r.coords[:-1]] for q in (g.geoms if hasattr(g,'geoms') else [g]) for r in (shapely.geometry.polygon.orient(q).exterior, *shapely.geometry.polygon.orient(q).interiors)]
G = dict(g_arm=g_arm,g_inner=g_inner,g_teeth=g_teeth,s_all=s_all,teeth=teeth,s_T=s_T,s_lug=s_lug,NEAR=NEAR,nib=nib,claw=claw,blk=blk,pad=pad,horns=horns,limb=limb,tip=tip,lock=Q['lock'])
out = dict(shapes={k: rings(v) for k, v in G.items()}, W=[*map(float,W)], C=[*map(float,C)], SC=[*map(float,SC)], RC=[*map(float,RC)], LD=[*map(float,LD)], TH=TH, A_SL=A_SL, A_SR=A_SR, TOL=TOL, SEAT=float(SEAT), OUT=OUT, HALF=HALF, C1=C1,
 E=dict(ARM=E_ARM,GIVE=E_GIVE,TAKE=E_TAKE,HORN=E_HORN,PAD=E_PAD), V_=[*map(float,V_)], D_=[*map(float,D_)], museum=timing.T, cams=cam_all.tab(), clash=cs.tab(use=('T',),late2=0.))
# The carry arms stand exactly as A/171 draws them. The shaft starts at 75.25, the middle of the half degree that works once the locks let go in time (cam_stack.py, EASE; digits.md). The museum's chart has 74
out['cams'].update(c=[[75.25,75.25+104.21052631578948,-720.],[255.25,255.25+104.2105263157895,-1440.]],late=0.)
# OURS: every column alike. Four meshes lie between one wheel and the next; the teeth come round to the same place at every column only if the sector shaft stands at 29.25 degrees (thirteen quarter-teeth) from the line of wheels.
# On A/171 it stands at 29.01, half a millimetre too near that line, and each further column would have to be turned another degree. So: shaft moved .49 mm, sectors turned half a degree more, giving wheels one degree (columns.md)
TH2 = 29.25; SY = float(SC[0]*np.tan(np.radians(TH2))); TURN_S, TURN_G = .5, -1.
# OURS, after the museum: with every other column mirrored, each column's parts are turned round its axis by TURN_L, the mirrored ones by as much the other way (Swade p. 48: the museum 2 1/4 degrees). The sectors go the opposite way by as much, to stay in gear.
# Then every column is the mirror of its neighbour and all carry shafts stand on one line. Before, the odd columns took all four degrees and stood 1.85 mm out of it (t-142). The combs that carry the wheels are not turned
TURN_L = -2. if READER == 'claude' else 0.; TURN_S -= TURN_L; TURN_G += TURN_L
# The locks are not turned: a lock turned whole loses its 2.4 mm of room beside the sector and grazes it (blind.py found that). Only the wedge's point is cut two degrees round, where the teeth now are. OURS
def pointed(g, cut=-56.):
    from shapely.affinity import rotate; big = 1e3; return shapely.union_all([g.intersection(shapely.box(-big,-big,cut,big)),rotate(g,TURN_L,origin=(0,0)).intersection(shapely.box(cut,-big,big,big))],grid_size=1e-5) if TURN_L else g
if READER == 'claude':
    out['shapes']['lock'] = rings(pointed(Q['lock']))
    sp = lambda rs, a: [[r5((np.cos(np.radians(a))*x-np.sin(np.radians(a))*y,np.sin(np.radians(a))*x+np.cos(np.radians(a))*y)) for x, y in r] for r in rs]
    out['shapes'].update({k: sp(out['shapes'][k],TURN_S) for k in ('s_all','s_T','s_lug')}|{k: sp(out['shapes'][k],TURN_G) for k in ('g_arm','g_inner','g_teeth')}|{k: sp(out['shapes'][k],TURN_L) for k in out['shapes'] if k not in ('lock','s_all','s_T','s_lug','g_arm','g_inner','g_teeth')}); out.update({k: sp([[out[k]]],TURN_L)[0][0] for k in ('W','C')}); out.update(SC=[float(SC[0]),SY],TH=TH2,A_SL=TH2+180,A_SR=-TH2)
import sys; p = os.path.join(H,'../../site/engine-data'+('-codex' if READER=='codex' else '')+'.json'); json.dump(out,open(p,'w'),separators=(',',':')); print('=== wrote', os.path.getsize(p)//1024, 'KB')

if READER == 'claude':      # the solids, once each: a shape used at several heights is stored once
    B = json.load(open(os.path.join(H,'cam-cycle.json')))['bodies']; T, ix, o = [], {}, {}
    for n, b in B.items():
        ps = []
        for q in b['prisms']:
            t = [[round(c,3) for p in t for c in p] for t in q['tris']]; k = json.dumps(t)
            if k not in ix: ix[k] = len(T); T.append([c for x in t for c in x])
            ps.append([ix[k], *q['z']])
        o[n] = dict(pivot=b['pivot'], prisms=ps)
    done = set()                                                # the same shift for the solids (their y runs up the sheet)
    for n, b in o.items():
        sec = n[0] == 's' and n[1:].isdigit() or n in ('restorer','sector_stop'); giv = n[0] == 'g' and n[1:].isdigit() or n in ('drive_g','zero_g','comb_g')
        if n.startswith('comb') or n.startswith('lock'): giv = n == 'comb_g'
        elif not (sec or giv):                                  # the left column's own parts, all round its axis
            a = np.radians(-TURN_L); R = np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]); b['pivot'] = (np.array(b['pivot'])@R).tolist()
            for i in {q[0] for q in b['prisms']}-done: done.add(i); T[i] = [round(v,3) for v in (np.array(T[i]).reshape(-1,2)@R).ravel().tolist()]
            continue
        if not (sec or giv): continue
        c0 = np.array([SC[0],-SC[1]]) if sec else np.array([RC[0],0.]); c1 = np.array([SC[0],-SY]) if sec else c0; a = np.radians(-(TURN_S if sec else -1. if n == 'comb_g' else TURN_G)); R = np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])
        if n[1:].isdigit() or n == 'restorer': b['pivot'] = [*map(float,c1)] if sec else b['pivot']
        for i in {q[0] for q in b['prisms']}-done: done.add(i); T[i] = [round(v,3) for v in ((np.array(T[i]).reshape(-1,2)-c0)@R+c1).ravel().tolist()]
    i, j = o['lock_l']['prisms'][0][0], o['lock_g']['prisms'][0][0]; T[i] = [round(v,3) for t in shapely.constrained_delaunay_triangles(pointed(Q['lock'])).geoms for x, y in t.exterior.coords[:3] for v in (x,-y)]
    T[j] = [round(v+(float(RC[0]) if k%2 == 0 else 0),3) for k, v in enumerate(T[i])]      # with the teeth alike, the seventh column's lock is the sixth's, one column along
    p = os.path.join(H,'../../site/model.json'); json.dump(dict(tris=T,bodies=o,LD=[*map(float,LD)],LD2=[*map(float,LD)]),open(p,'w'),separators=(',',':')); print('=== model', os.path.getsize(p)//1024, 'KB', len(T), 'shapes')
