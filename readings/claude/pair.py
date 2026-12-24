"""Giving column + sector + our carry column, in the museum's corrected layout (Swade 3.6, Fig. 3.22: odd = mirrored).
Receiving column = the A/171 left column as drawn (turns anticlockwise to add). Giving column and sector = mirror images about
the sector axis, each turned a few degrees so the teeth mesh. Everything is local to its own axis; + = clockwise on the sheet."""
from latch_test import *
import shapely
D3 = json.load(open(os.path.join(H,'outlines3.json'))); mm = lambda k: (np.array(D3[k]['px'])-O)/S
SC = (np.array([3752.41,6631.23])-O)/S; RC = np.array([2*SC[0],0.])                         # sector axis; giving-wheel axis = mirror of the receiver's
mir = lambda g: affinity.scale(g, -1, 1, origin=(0,0)); loc = lambda g, c: affinity.translate(g, -c[0], -c[1])
at = lambda g, c: affinity.translate(g, c[0], c[1])
CLEAR = float(os.environ.get("DE2_CLEAR", .12))    # mm taken off each sector tooth: the sheet draws the teeth with no working clearance
RUNS = [[-155.5+9*k for k in range(12)], [-38.5+9*k for k in range(12)]]
sec_run = [unary_union([tooth(a).buffer(-CLEAR) for a in r]).union(unary_union([rot(box(545/S,-1.75,565/S,1.75),a) for a in r])) for r in RUNS]
e = loc(Polygon(np.r_[[SC], mm('sector_edge')]), SC); tl = mm('sector_tail')-SC; ex = np.degrees(np.arctan2(*(mm('sector_edge')[1]-SC)[::-1])); ey = np.degrees(np.arctan2(tl[-1][1],tl[-1][0]))
wedge = Polygon([(0,0)]+[xy(551.5/S,t) for t in np.linspace(ex,ey,240)]+[tuple(p) for p in tl[::-1]])
sec_web = unary_union([wedge, Point(0,0).buffer(238/S,96)]).difference(Point(0,0).buffer(150/S,96)).buffer(0)
# mirrored set, as drawn phase
# turning the mirrored parts so the teeth mesh is our choice, tuned separately to each reader's tooth positions
PSI, PHI = (4., -4.) if READER == 'claude' else (4.22, -4.27)
s_run = [rot(mir(g),PSI) for g in sec_run]; s_web = rot(mir(sec_web),PSI); s_lug = rot(mir(loc(Polygon(mm('sector_lug')),SC)),PSI)
s_T = rot(mir(loc(Polygon(mm('restoring_arm')),SC)),PSI); s_stop, s_key = [rot(mir(loc(Polygon(mm(k)),SC)),PSI) for k in ('stop_body','stop_lug')]
s_all = unary_union([s_web.union(Point(0,0).buffer(150/S,96)), *s_run])
g_teeth = rot(mir(teeth),PHI); g_nib = rot(mir(nib),PHI); inner = unary_union([rot(P['inner_nib'],90*k) for k in range(4)]); g_inner = rot(mir(inner),PHI)
blade = Polygon(mm('drive_arm')); blades = blade.union(rot(blade,180))      # two opposed blades (Codex's sector reading; I had missed the second)
g_arm = rot(mir(blades),PHI); g_stop = rot(mir(Polygon(mm('zero_stop'))),PHI)
if READER == 'codex':      # the other reader's sector, stops, lug, drive and restoring arms too
    CS = json.load(open(os.path.join(H,'..','codex','outlines-sector.json')))['parts']; cs = lambda k, c=(0,0): loc(Polygon((np.array(CS[k]['px'])-O)/S).buffer(0), c); m2 = lambda k: rot(mir(cs(k,SC)),PSI)
    s_all = m2('S2_full').buffer(-CLEAR); s_lug, s_T, s_key = m2('S2_a'), m2('T2'), m2('M2_lug'); s_stop = m2('M2').difference(s_key); blades = cs('E1'); g_arm = rot(mir(blades),PHI)
near = lambda g, a, half=30: g.intersection(Polygon([(0,0)]+[xy(70,a+t) for t in np.linspace(-half,half,13)]))
TH = float(np.degrees(np.arctan2(SC[1],SC[0]))); A_SL, A_SR = TH+180, -TH      # directions sector->receiver, sector->giver
_pieces = {}
def near_rot(part, a, pa, half=16):
    """near(rot(part,a),pa,half), but turning only the teeth round the mesh, cut out once and kept (same shape, far fewer points)"""
    b = round((pa-a)/3)*3; k = (id(part), b % 360, half)
    if k not in _pieces: _pieces[k] = (part, near(part,b,half+4))          # keeps part alive so its id stays its own
    return near(rot(_pieces[k][1],a),pa,half)
def pushp(fixed, part, a, sign, c=(0,0), limit=9, step=.05, tol=TOL):
    """turn part (local) placed at c until it no longer overlaps fixed (world)"""
    n = 0
    while fixed.intersection(at(rot(part,a),c)).area > tol:
        a += sign*step; n += 1
        if n*step > limit: return None
    return a
def mesh_push(drv, dc, da, part, pc, pa, a, sign):
    """driver teeth (world) push the driven gear from angle a; only the teeth near the mesh are compared"""
    d = at(near(drv,da),dc); n = 0
    while d.intersection(at(near_rot(part,a,pa),pc)).area > .03:
        a += sign*.05; n += 1
        if n > 160: return None
    return a
def give(g, s, l, arm):
    g = pushp(rot(g_arm,arm), g_inner, g, -1)
    if g is None: return None, None, None
    s2 = mesh_push(rot(g_teeth,g), RC, 180-TH, s_all, SC, A_SR, s, +1)
    if s2 is None: return None, None, None
    l2 = mesh_push(rot(s_all,s2), SC, A_SL, teeth, (0,0), TH, l, -1)
    return g, s2, l2
