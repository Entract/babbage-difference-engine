"""The frame round the eight columns and the cams (t-143). Writes web/frame.json. Millimetres; x right, y toward the back, z up; origin at the sixth column, as in the page.
Read by eye off gridded enlargements of the ink, to about half a millimetre on the big sheets (11.58 px/mm) and one on A/163 and A/164:
  A/176 plan: lower tray, uprights, bearing plates.   A/177 plan: the notch in the right front upright.   A/167 elevation and end view: rails, pillars, end arch, bar bracket.
  A/163 elevation: every height of the trays and uprights.   A/159 and A/164: the cam stack's three plates.
The columns are evenly spaced, so the frame is laid out from the outer columns, not copied from A/163's left half (columns.md, Swade p. 48). frame.py check compares sheets."""
import json, os, sys, math
import numpy as np
import shapely
from shapely.geometry import Polygon, Point, box, MultiPolygon, LineString
from shapely.ops import unary_union
from shapely.affinity import rotate, scale, translate
H = os.path.dirname(os.path.abspath(__file__)); WEB = os.path.join(H,'../../site')
J = lambda n: json.load(open(os.path.join(WEB,n+'.json'),encoding='utf8')); links, drive, model, eng = J('links'), J('drive'), J('model'), J('engine-data')
P = 177.4965; BX, BY, BZ = links['at']; UP = 28*25.4                               # column pitch; cam shaft and the top of its lower plate; how far 31 figures reach above three
L, R, BACK, FRONT = -6*P-206.8, P+128.0, BY+228.6, BY-228.6                          # the frame's outside, A/176: 128 mm right of the seventh column, 207 left of the results
RAIL = BZ-25.4-279.8                                                                  # top of the base rails, A/167
PAD = RAIL+4.2                                                                        # the uprights and the left pillars stand on pads a little higher than the rails, A/163
LOW, TOP = (-156.,-75.), (732.5,796.)                                                # trays, A/163
WALL, LEDGE, FLOOR, LIP, PLATE = 15.9, 54.5, 14.6, 3.2, 12.7                          # A/176; the floor's thickness from the dashes on A/163; the lip is Swade p. 196; the plates' thickness is OURS
parts = []
def rings(g):
    return [[[[round(x,2),round(y,2)] for x,y in r.coords[:-1]] for r in (q.exterior,*q.interiors)] for q in (g.geoms if isinstance(g,MultiPolygon) else [g]) if q.area > 2]
def add(name, g, lo, hi, axis='z', src='', note='', mat=None):
    """a flat piece: outline g, thick from lo to hi. axis x: outline is (y, z); axis y: outline is (x, z)"""
    for r in rings(g.simplify(.03)): parts.append(dict(name=name,axis=axis,rings=r,span=[round(lo,2),round(hi,2)],src=src,note=note,**({'mat':mat} if mat else {})))
def turned(name, x, y, prof, src, note='', mat=None): parts.append(dict(name=name,axis='turned',at=[round(x,2),round(y,2)],prof=[[round(a,2),round(b,2)] for a,b in prof],src=src,note=note,**({'mat':mat} if mat else {})))
def fillet(g, inner=0, outer=0):                                                     # round the inner corners, then the outer
    if inner: g = g.buffer(inner,quad_segs=12).buffer(-inner,quad_segs=12)
    if outer: g = g.buffer(-outer,quad_segs=12).buffer(outer,quad_segs=12)
    return g
arc = lambda cx, cy, rx, ry, a, b, n=16: [(cx+rx*math.cos(t),cy+ry*math.sin(t)) for t in np.radians(np.linspace(a,b,n))]

# ---- uprights: four angles, 3 in by 3 in by 5/8, A/176
def angle(sx, sy):                                                                    # sx, sy = which corner
    x, y = (L,R)[sx], (FRONT,BACK)[sy]; ix, iy = (1,-1)[sx], (1,-1)[sy]
    return unary_union([box(min(x,x+ix*76.2),min(y,y+iy*WALL),max(x,x+ix*76.2),max(y,y+iy*WALL)),box(min(x,x+ix*WALL),min(y,y+iy*76.2),max(x,x+ix*WALL),max(y,y+iy*76.2))])
corner = {(sx,sy): angle(sx,sy) for sx in (0,1) for sy in (0,1)}; SRC = 'Babbage’s drawings A/163 and A/176'
C24 = links['second']['lifts']['sz']; yb = -C24['ybar']                               # bar 24E, let into the right front upright by a notch: dashed on A/177
notch = box(R-WALL-1,yb-C24['half']-1,R+1,yb+40); nz = (C24['top']-C24['depth']-1,C24['top']+1)
for (sx,sy),g in corner.items():
    n = ('Left','Right')[sx]+(' front',' back')[sy]+' upright'; note = 'He cut a notch in this one to let a sliding bar through. It is a small dashed box on A/177.' if (sx,sy) == (1,0) else 'An angle, three inches by three.'
    if (sx,sy) == (1,0): add(n,g,PAD,nz[0],src=SRC,note=note); add(n,g.difference(notch),*nz,src=SRC,note=note); add(n,g,nz[1],TOP[0],src=SRC,note=note)
    else: add(n,g,PAD,TOP[0],src=SRC,note=note)

# ---- trays
SEATZ = BZ+719-25.5                                                                   # the underside of the bearing at the crank shaft's far end, A/167: 25.5 below the shaft. The tray's top is 2.9 higher
out, legs = box(L,FRONT,R,BACK), unary_union([g.buffer(.3,join_style=2) for g in corner.values()])
hole = fillet(box(L+LEDGE,FRONT+LEDGE,R-LEDGE,BACK-LEDGE),0,101.6); walls = out.difference(box(L+WALL,FRONT+WALL,R-WALL,BACK-WALL)); floor = out.difference(hole)
def tray(name, z, low):
    src = 'Babbage’s drawings A/163 and A/176' if low else 'Babbage’s drawings A/163 and A/164'; note = 'It carries the lower ends of all the shafts, in eight cross plates.' if low else 'It rests on the four uprights and holds the upper ends of the shafts. The small notch in its right ledge is ours: the last column’s guide post needs the room. Babbage turned that post further round.'
    cut = (lambda g: g.difference(legs)) if low else (lambda g: g.difference(box(P+72,11.5,P+78.6,36))); add(name,cut(floor),z[0],z[0]+FLOOR,src=src,note=note)
    lip = unary_union([box(L+WALL,FRONT+WALL,R-WALL,FRONT+LEDGE-8),box(L+WALL,BACK-LEDGE+8,R-WALL,BACK-WALL)]).intersection(floor); add(name,cut(lip),z[0]+FLOOR,z[0]+FLOOR+LIP,src=src,note=note)
    w = cut(walls)
    if low:                                                                           # the front and back run deeper at both ends, with a curve, A/163
        w = w.union(box(P+74.2,-42.5,R-WALL,115.1).difference(box(-1e4,-1e4,P+84.2,1e4))); d = z[0]-29; a, b = L+105, R-107
        prof = Polygon([(L+76.5,z[0]),(L+76.5,d),(a,d),*[(x,y) for x,y in arc(a+61,d,61,29,180,90)],*arc(b-63,d,63,29,90,0),(R-76.5,d),(R-76.5,z[0])])
        for y in ((FRONT,FRONT+WALL),(BACK-WALL,BACK)): add(name,prof,*y,axis='y',src=src,note=note)
        for x in ((L,L+WALL),(R-WALL,R)): add(name,box(FRONT+76.5,d,BACK-76.5,z[0]).difference(Point(-101.,-158.6).buffer(3.,16)) if x[1] == R else box(FRONT+76.5,d,BACK-76.5,z[0]),*x,axis='x',src=src,note=note+(' The small hole near the front is ours: the wire to the crank has to get through here.' if x[1] == R else ''))
    if low: add(name,w,z[0]+FLOOR,SEATZ,src=src,note=note); add(name,w.difference(box(P+84.2,BY-75.6,R+1,BY+75.6)),SEATZ,z[1],src=src,note=note+' The shallow seat for the crank shaft’s bearing is ours. The museum added loose pieces to the pattern here.')
    else: add(name,w,z[0],z[1],src=src,note=note)
    if low: add(name,cut(walls).difference(floor.buffer(-.01)),z[0],z[0]+FLOOR,src=src,note=note)
tray('Lower tray',LOW,True); tray('Upper tray',TOP,False)

# ---- bearing plates, one above and one below each column. Outline of the sixth column's, A/176, px from its axis (6865, 4570)
back = [(6924,1690),(6924,2259),(6882,2479),(6824,2582),(6771,2744),(6759,2862),(6706,3009),(6632,3103),(6544,3179),(6456,3288),(6412,3391),(6397,3479),(6353,3626),(6265,3759),(6132,3862),(6015,3915),(5897,3941)]
backr = [(7524,1690),(7524,2259),(7544,2406),(7618,2559),(7668,2685),(7694,2818),(7676,2950),(7618,3082),(7529,3185),(7462,3303),(7426,3421),(7421,3509),(7441,3626),(7500,3744),(7603,3847),(7721,3903),(7838,3924)]
mm = lambda q: [((x-6865)/11.578,(4570-y)/11.578) for x,y in q]
def smooth(q, n=4):                                                                   # Catmull-Rom through the read points
    q = np.array(q); e = np.vstack([2*q[0]-q[1],q,2*q[-1]-q[-2]]); o = []
    for i in range(1,len(e)-2):
        a, b, c, d = e[i-1:i+3]; o += [tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)) for t in np.arange(n)/n]
    return o+[tuple(q[-1])]
yb0, yf0 = BACK-WALL, FRONT+WALL; S = (-P/2,-49.7014); r1, r2 = 39.9, 48.8              # the plate ends in a round about its sector shaft, and is hollowed round its neighbour's
def outline(mirror):
    bl, br = mm(back), mm(backr); lft = [(bl[0][0],yb0),*smooth(bl[1:])]; rgt = [(br[0][0],yb0),*smooth(br[1:])]
    if mirror: lft, rgt = [(-x,y) for x,y in rgt], [(-x,y) for x,y in lft]
    a = math.degrees(math.acos((rgt[-1][0]-(S[0]+P))/r2)); left = [(-83.6,21.1),(-53.1,10.9),(-46.5,7.5),(-45,.9),(-46.5,-5),(-53.1,-9.9),*arc(*S,r1,r1,90,180)]
    g = Polygon([*lft,*left,(S[0]-r1,yf0),(S[0]+P-r2,yf0),*arc(S[0]+P,S[1],r2,r2,180,a),*rgt[::-1]])
    x0, x1 = (5850-6865)/11.578, (6891-6865)/11.578; m, r = (x0+x1)/2, (x1-x0)/2; y1 = (4570-5688)/11.578; return g.difference(Polygon([(x0,yf0-9),(x0,y1-r),*arc(m,y1-r,r,r,180,0),(x1,yf0-9)])).buffer(0)
LD, IN, OUT = model['LD'], eng['SEAT'], eng['OUT']; tri = model['tris'][model['bodies']['lock_l']['prisms'][0][0]]
blade = unary_union([Polygon([tuple(tri[i+k:i+k+2]) for k in (0,2,4)]) for i in range(0,len(tri),6)]); sweep = unary_union([translate(blade,-s*LD[0],s*LD[1]) for s in np.linspace(IN,OUT,12)]).convex_hull.buffer(.5)      # the lock slides out as it rises
turn2 = lambda q: rotate(q,2.,origin=(0,0))                                             # the zero stops stand two degrees round with their column (web_export.py), so what guides them does too
BAR = Polygon([(50.6,21.3),(70.1,21.3),(70.1,28.9),(50.6,28.9)]); GAP = Polygon([(47.9,39.3),(49.2,45.3),(55.3,43.6),(70.1,38.4),(70.1,21.2),(51.,21.2),(50.3,28.7)]).union(BAR.buffer(.35,join_style=2)); BLOCK = box(55.3,29.05,83.6,43.9)      # the bar S, the opening round it and the slider block, A/176
piv = lambda n: model['bodies'][n]['pivot']; W, C = piv('warning_shaft'), piv('carry_shaft'); W2, C2 = (-W[0],W[1]), (-C[0],C[1]); g = .35
def broad(g):                                                                         # the results column's plate runs on to the left in one broad piece with a straight edge, from wall to wall (A/176): the casting P, which guides the sideways racks, stands on it. Its two openings are closed on that side
    big = Polygon([(-91.35,yb0+5),(-91.35,70.6),*arc(-77.95,70.6,13.4,13.4,180,270),*[p for p in mm(back)[::-1] if p[0] > -77],(mm(back)[0][0],yb0+5)]); small = Polygon([(-92.1,-2.4),*arc(-84.9,13.9,7.2,7.2,180,90),(-53.1,10.9),(-46.5,7.5),(-45.,.9),(-46.5,-5.),(-53.1,-9.9),*arc(-84.9,-2.5,7.2,7.2,270,180)])
    return unary_union([g,box(S[0]-75.1,yf0,S[0]+.5,yb0),box(S[0]-5,20.,-60.,72.)]).difference(big).difference(small).buffer(0)
def plate(c, low):                                                                    # c = 0 (results) to 7
    odd = (7-c)%2 == 0; q = outline(odd) if c else broad(outline(odd)); w, k = (W2,C2) if odd else (W,C); holes = [Point(0,0).buffer(12.8+g),Point(S).buffer(12.7+g),sweep,scale(turn2(GAP),-1 if odd else 1,1,origin=(0,0))]
    if c < 7: holes += [Point(w).buffer(12.7+g),Point(k).buffer((17 if low else 11.6)+g)]
    return translate(q.difference(unary_union(holes)),(c-6)*P,0)
for z, low in ((LOW,True),(TOP,False)):
    z0 = z[0]+FLOOR+LIP
    for c in range(8): add(('Lower' if low else 'Upper')+' bearing plate',plate(c,low),z0,z0+PLATE,src='Babbage’s drawing A/176',note='Every shaft turns in one of these at each end. Its outline is his, waist and all. On every second column the back half is mirrored, to follow the mirrored shafts, as the museum also had to do. Its thickness is ours.')
for z in (LOW[0]+FLOOR+LIP+PLATE,TOP[0]+FLOOR+LIP+PLATE):
    for c in range(8):
        s = -1 if (7-c)%2 == 0 else 1; put_ = lambda q: translate(scale(turn2(q),s,1,origin=(0,0)),(c-6)*P,0); hd = Point(76.,36.4)
        nb = 'The bar that carries a column’s zero stops rises and falls with the wheels’ shaft and must not turn. This block keeps it straight.'
        add('Slider block of the zero stops',put_(BLOCK.difference(hd.buffer(4.4,16))),z,z+9.5,src='Babbage’s drawing A/176',note=nb+' He shows it from above only; its height is ours.',mat='brass'); add('Slider block of the zero stops',put_(BLOCK.intersection(hd.buffer(4.4,16)).difference(hd.buffer(2.95,16))),z,z+6.3,src='Babbage’s drawing A/176',note=nb,mat='brass')
        add('Screw of the slider block',put_(hd.buffer(4.3,16).difference(LineString([(76.-6,36.4-6),(76.+6,36.4+6)]).buffer(.6))),z+6.3,z+9.6,src='Babbage’s drawing A/176',note='',mat='steel'); add('Screw of the slider block',put_(hd.buffer(2.9,16)),z-PLATE+2,z+6.3,src='Babbage’s drawing A/176',note='',mat='steel')
FACE = [LOW[0]+FLOOR+LIP+PLATE,TOP[0]+FLOOR+LIP]                                       # where the fixed bars between the plates begin and end

# ---- base rails, A/167 and A/163: an angle as long as the whole machine, 3 in by 3 in by 5/8. The flange is an eighth of an inch thicker under the three stands of the long shaft
x0, x1 = -2187., BX+219.7; s2, n2 = 'Babbage’s drawings A/163 and A/167', 'The whole engine stands on two of these. They go on to the left, under the printer and its trays.'; UNDER, THIN, SEAT = RAIL-76.2, RAIL-76.2+WALL, RAIL-76.2+19.05
prof = Polygon([(x0,UNDER),(699.5,UNDER),(699.5,SEAT),(696.35,THIN),(-722.45,THIN),(-725.6,SEAT),(-823.7,SEAT),(-826.85,THIN),(x0+88.85,THIN),(x0+85.7,SEAT),(x0,SEAT)]); WIDE = 88.     # towards the right end the flange is wider: a line on A/167
shelf = RAIL-16.3; ns = 'A shelf on the rail, with a rib under it, for what stands here. Its shape is on A/163; how far it reaches inwards is ours.'
for y, d in ((FRONT,1),(BACK,-1)):
    o = lambda q0, q1: (min(y+d*q0,y+d*q1),max(y+d*q0,y+d*q1)); flat_ = lambda u0, u1, q0, q1: box(u0,o(q0,q1)[0],u1,o(q0,q1)[1])
    thr = unary_union([Point(BX+x,BY+q).buffer(9.55,24) for x, q in ((-178.3,189),(-178.3,-189),(159.2,169.7),(159.2,-169.7))])      # the pillars' bolts screw in here
    add('Base rail',flat_(x0,x1,0,WALL),UNDER,RAIL,src=s2,note=n2); add('Base rail',prof,*o(WALL,76.2),axis='y',src=s2,note=n2); add('Base rail',prof.intersection(box(685.5,-1e4,1e4,1e4)),*o(76.2,WIDE),axis='y',src=s2,note=n2); add('Base rail',flat_(699.5,x1,WALL,WIDE).difference(thr),UNDER,SEAT,src=s2,note=n2)
    for u0, u1, pads, ribs in ((L-7.2,L+84.8,((L-7.2,L+84.8),),(L+.5,)),(R-83.5,BX-143.5,((R-83.5,R+7.3),(BX-207.2,BX-143.5)),(R-76.2,R+52.))):
        add('Base rail',flat_(u0,u1,WALL,76.2).difference(thr),shelf,RAIL,src=s2,note=ns)
        for a, b in pads: add('Base rail',flat_(a,b,0,76.2).difference(thr),RAIL,PAD,src=s2,note=ns)
        for a in ribs: add('Base rail',flat_(a,a+16.6,WALL,76.2),THIN,shelf,src=s2,note=ns)

# ---- cam stack: pillars, three plates, crank bearing. From the cam shaft. A/164 (2.881 px/mm, turned .0115), A/159, A/163
lowp, upp = [(-178.3,189),(-178.3,-189),(159.2,169.7),(159.2,-169.7)], [(-136.6,194.7),(-136.6,-194.7),(183.8,137.1),(183.8,-137.1)]
Z = lambda z: BZ+z
def pillar(x, y, a, b, r=17., cap=25.7, bolt=False):
    o = [(cap,a),(cap,a+4),(r+3,a+11),(r,a+15),(r,b-15),(r+3,b-11),(cap,b-4),(cap,b)]; turned('Cam stack pillar',BX+x,BY+y,[(11.75,a),*o,(16.8,b),(16.8,b+6.2),(11.75,b+6.2),(11.75,a)] if bolt else [(0,a),*o,(0,b)],s2,'Four below the cams and four round them, in two tiers.')
nb = 'A long bolt goes down through each of the four lower pillars and holds the plate, the pillar and the rail together. Its head is round, with two holes across it for a bar.'
for x, y in lowp:
    a = PAD; seen = Point(BX+x,BY+y); sq = lambda h: box(BX+x-h,BY+y-h,BX+x+h,BY+y+h)
    if x > 0:                                                                          # a hollow block with a foot plate; stand B grows out of it, A/167
        a = RAIL+4; nf = 'One casting with the stand beside it. It is hollow, and the pillar’s long bolt goes down through it into the rail.'
        add('Pillar foot',sq(28.4).difference(seen.buffer(17.05,24)),RAIL-2.1,a,src=s2,note=nf); add('Pillar foot',sq(28.4).difference(seen.buffer(11.75,24)),RAIL-5.2,RAIL-2.1,src=s2,note=nf); add('Pillar foot',sq(28.4).difference(sq(19)),RAIL-43.8,RAIL-5.2,src=s2,note=nf)
        i, u = (BY+y-28.4*(1 if y > 0 else -1),BY+y+36.3*(1 if y > 0 else -1)); add('Pillar foot',box(BX+x-38.7,min(i,u),BX+x+38.3,max(i,u)).difference(sq(19)),SEAT,RAIL-43.8,src=s2,note=nf); turned('Cam stack pillar',BX+x,BY+y,[(11.75,RAIL-2.1),(17,RAIL-2.1),(17,a),(11.75,a),(11.75,RAIL-2.1)],s2,'Four below the cams and four round them, in two tiers.')
    pillar(x,y,a,Z(-25.4),bolt=True)
    end = RAIL-77.5 if x > 0 else RAIL-19; turned('Bolt of the pillar',BX+x,BY+y,[(0,end),(9.5,end),(9.5,Z(0)),(15.6,Z(0)),(15.6,Z(15.7)),(0,Z(15.7))],s2,nb,mat='steel')
for x, y in upp: pillar(x,y,Z(0),Z(231),cap=25.); pillar(x,y,Z(243.7),Z(585.5))        # their feet .7 mm smaller, inside what A/163 lets us read: a bolt's head stands right beside
def cam_plate(xl0, xl1, xr0, xr1, pads, lo, hi, bore=0):
    pins = {k: (p,r) for k,(p,r,a,b) in rods.items() if a < hi and b > lo}; near = [p for p,_ in pins.values()]      # a lug and a hole for each follower's spindle that reaches this plate
    bars = [box(xl0,-178.5,xl1,178.5),box(xr0,-178.5,xr1,178.5),box(xl0,153.5,xr1,178.5),box(xl0,-178.5,xr1,-153.5),box(-11.4,-178,11.4,178),box(xl0,-11,xr1,11)]
    web = fillet(unary_union(bars),7); hub = unary_union(bars[4:6]).buffer(46,quad_segs=12).buffer(-46,quad_segs=12)
    pad = lambda x, y, r=33.5: box(x-r,y-r,x+r,y+r).difference(unary_union([Point(x+i*r,y+j*r).buffer(12) for i in (1,-1) for j in (1,-1)]))        # square with hollowed corners
    arm = lambda p: LineString([p,min(((xl0+xl1)/2,p[1]),((xr0+xr1)/2,p[1]),(p[0],166),(p[0],-166),key=lambda q: math.dist(p,q))]).buffer(20)
    body = fillet(unary_union([web,hub,*[pad(*p) for p in pads],*[Point(p).buffer(24,quad_segs=12) for p in near],*[arm(p) for p in near]]),8)
    return body.difference(unary_union([Point(0,0).buffer(drive['R']+g),*[Point(p).buffer(r+g) for p,r in pins.values()],*[Point(p).buffer(bore,24) for p in (lowp if bore else [])]]))
# the spindles the followers turn on, from the page's own rods: where each begins and ends above the lower plate
rods = {}
for k,f in drive['followers'].items(): zs = [v for p in f['parts'] for v in p['z']]; rods[k] = [tuple(f['pivot']),8.,min(zs)-6,max(zs)+6]
for c in [*links['chains'].values(),*links['lifts'].values(),*links['second']['lifts'].values()]: r = rods[str(c['cams'])]; t = c.get('top',links['bar'])-BZ; r[1] = max(r[1],c['rs']); r[2] = min(r[2],t-23); r[3] = max(r[3],t+10)
# those that stop short in mid-air run on to the plates he shows holding them, A/164: 9 and 11 between the lower and middle plates, 17 to 27 between the middle and upper
ends = {'9': (-25.4,243.7),'11': (-25.4,243.7),'17': (231,604.5),'19': (231,604.5),'21': (231,604.5)}
for k,(a,b) in ends.items(): p, r, *_ = rods[k]; rods[k][2:] = [a,b]; turned('Follower’s spindle',BX+p[0],BY+p[1],[(0,Z(a)),(7.8,Z(a)),(7.8,Z(b)),(0,Z(b))],'Babbage’s drawing A/164')
for k in ('23','25','27'): del rods[k]
s3 = 'Babbage’s drawings A/159, A/163 and A/164'; at = lambda q: translate(q,BX,BY)
for lo, hi, bore in ((-25.4,-9.5,17.),(-9.5,0,9.7)): add('Cam stack, lower plate',at(cam_plate(-171.1,-144,171.8,198.2,[*lowp,*upp],-25.4,0,bore)),Z(lo),Z(hi),src=s3,note='He wrote on it: lower framing plate, 1 inch thick.')
add('Cam stack, middle plate',at(cam_plate(-171.1,-134.3,171.8,198.2,upp,231,243.7)),Z(231),Z(243.7),src=s3,note='He wrote on it: middle framing plate, ½ in. thick.')
add('Cam stack, upper plate',at(cam_plate(-152.7,-120.5,167.1,198.7,upp,585.5,604.5)),Z(585.5),Z(604.5),src=s3,note='He wrote on it: upper framing plate, ¾ inch thick.')
zc = BZ+719.; ped = Polygon([(-56,Z(604.5)),(56,Z(604.5)),(56,Z(620)),(34,Z(620)),(34,zc),*arc(0,zc,34,34,0,180),(-34,zc),(-34,Z(620)),(-56,Z(620))]).difference(Point(0,zc).buffer(29.4))
add('Crank bearing',translate(ped,BY,0),BX+167,BX+198.5,axis='x',src='Babbage’s drawings A/163 and A/164',note='Four and a half inches from its base to the middle of the shaft. Its outline seen from the end is ours.')

# the far end of the crank shaft: "To support one end of First Driving Axis", A/167 (11.65 px/mm), given there in full. u = along the engine's depth, v = up, both from the shaft
q_ = lambda pts: Polygon([(BY+u,zc+v) for u, v in pts]); X0_, X1_ = 271.4, 309.4; s6 = 'Babbage’s drawing A/167'; n6 = 'He wrote under it: to support one end of First Driving Axis.'
low_ = q_([(-75.5,-25.5),(75.5,-25.5),(75.5,-18.3),*arc(75.5,0,18.3,18.3,270,180,14),(14.1,0),*arc(0,0,14.1,14.1,0,-180,24),(-14.1,0),*arc(-75.5,0,18.3,18.3,0,-90,14)])
cap_ = q_([(14.1,0),(25.7,0),(25.7,12.5),*arc(0,0,28.6,28.6,25.9,154.1,24),(-25.7,12.5),(-25.7,0),(-14.1,0),*arc(0,0,14.1,14.1,180,0,24)])
sunk = unary_union([Point((X0_+X1_)/2,BY+s*48.9).buffer(6.8,16) for s in (1,-1)]); bed_ = box(X0_,BY+25.7,X1_,BY+57.2).union(box(X0_,BY-57.2,X1_,BY-25.7))
lo5 = low_.intersection(box(-1e4,-1e4,1e4,zc-5)); hi5 = low_.intersection(box(-1e4,zc-5,1e4,1e4)); add('Bearing of the crank shaft',lo5,X0_,X1_,axis='x',src=s6,note=n6,mat='brass'); add('Bearing of the crank shaft',hi5.intersection(box(BY-25.7,-1e4,BY+25.7,1e4)),X0_,X1_,axis='x',src=s6,note=n6,mat='brass')
add('Bearing of the crank shaft',bed_.difference(sunk),zc-5,zc,src=s6,note=n6,mat='brass'); add('Cap of the crank shaft’s bearing',cap_,X0_,X1_,axis='x',src=s6,note=n6,mat='brass')
plan_ = unary_union([Point((X0_+X1_)/2,BY+s*33.3).buffer(19.,24) for s in (1,-1)]).convex_hull.difference(box(-1e4,BY-25.7,1e4,BY+25.7)); add('Cap of the crank shaft’s bearing',plan_,zc,zc+12.5,src=s6,note=n6,mat='brass')
for s in (1,-1):
    x = (X0_+X1_)/2; add('Screw of the bearing',Point(x,BY+s*33.2).buffer(6.7,16).difference(box(x-.85,-1e4,x+.85,1e4)),zc+12.5,zc+16.5,src=s6,mat='steel'); add('Screw of the bearing',Point(x,BY+s*48.9).buffer(6.7,16).difference(box(-1e4,BY+s*48.9-.85,1e4,BY+s*48.9+.85)),zc-5,zc-1,src=s6,mat='steel')
    add('Screw of the bearing',Point(x,BY+s*33.2).buffer(6.7,16).intersection(box(x-.85,-1e4,x+.85,1e4)),zc+12.5,zc+14,src=s6,mat='steel')
# shaft 2B, which turns the carry shafts: its bracket M on the right back upright, A/160 (11.59 px/mm, seen from the left end) and A/163. u to the front, v down, both from the shaft
c2 = (152.176,BZ+719+drive['gears']['at'][1]); m_ = lambda pts: Polygon([(c2[0]-u,c2[1]-v) for u, v in pts]); s7 = 'Babbage’s drawings A/160 and A/163'; n7 = 'It holds the shaft that turns all the carry arms.'; uw = c2[0]-(BACK-WALL)
bore_ = lambda r: Point(*c2).buffer(r,32)
for x0_, x1_, leg, r, nn in ((262.2,300.3,(R-WALL-.2,1e4),14.35,n7),(L+WALL,L+WALL+38.1,(-1e4,L+WALL+.0),9.6,n7+' He draws the shaft’s left end but nothing that holds it. This bracket is a copy of the right one, and it is ours.')):
    foot_ = m_([(uw,-31.3),(-80.2,-31.3),(-80.2,65.8),(uw,65.8)]); arm1 = m_([(-80.2,-31.3),(-.3,-31.3),(-.3,46.6),(-80.2,46.6)]); cap2 = m_([(-.3,-31.3),(26.5,-31.3),(26.5,0),*[(26.5*math.cos(t),26.5*math.sin(t)) for t in np.radians(np.linspace(0,63.2,12))],(11.7,46.6),(-.3,46.6)])
    side_ = box(BACK-76.4,-1e4,1e4,1e4); xx = (max(x0_,leg[0]) if leg[0] < 0 else x0_, min(x1_,leg[0]) if leg[0] > 0 else x1_)      # behind this line the upright's other side stands beside it: OURS, he does not say how they meet
    b1 = unary_union([foot_,arm1]).difference(bore_(r)); add('Bracket of the carry drive',b1.intersection(side_),*xx,axis='x',src=s7,note=nn); add('Bracket of the carry drive',b1.difference(side_),x0_,x1_,axis='x',src=s7,note=nn); add('Cap of the bracket',cap2.difference(bore_(r)),x0_,x1_,axis='x',src=s7,note=nn)
    xm = (xx[0]+xx[1])/2; xc = (x0_+x1_)/2
    for v in (-15.6,50.1): add('Bolt of the bracket',Point(xm,c2[1]-v).buffer(8.8,16),BACK,BACK+6.1,axis='y',src=s7,note='Two of them go through the upright.',mat='steel')
    for u, v in ((26.5,-21.1),(11.7,31.4)): add('Screw of the bracket',Point(xc,c2[1]-v).buffer(6.7,16).difference(box(-1e4,c2[1]-v-.8,1e4,c2[1]-v+.8)),c2[0]-u-1.5,c2[0]-u,axis='y',src=s7,mat='steel')

# ---- the long shaft's three stands. B under the cams, A/167; C half way, A/163; D at the left end, A/165 at full size. He drew one section three times: a plate with a rib on its left, a table on top, and on that a bearing in two halves
yy = lambda v: BY+(v-450.5)/1.4975; zz = lambda v: BZ-25.4-(v-435)/1.4975; q = lambda pts: [(yy(a),zz(b)) for a,b in pts]; s4 = 'Babbage’s drawing A/167'
LONG = -308.8-638.96; kz = (LONG-SEAT-41.5)/143.                                       # the long shaft's axis. Below the table his 143 mm to the rail are stretched by one part in a hundred, to our rail
ev = lambda g: shapely.transform(g,lambda v: np.c_[BY+v[:,0],LONG-np.where(v[:,1]>41.5,41.5+(v[:,1]-41.5)*kz,v[:,1])])      # from mm about the shaft (across, down) to the page
def sector(s, r0, r1): c = (s*167.4,41.5); w = [(c[0]-s*r*math.cos(t),c[1]+r*math.sin(t)) for r, t in [(r1,t) for t in np.radians(np.linspace(0,90,46))]+[(r0,t) for t in np.radians(np.linspace(90,0,46))]]; return Polygon(w)
crown = unary_union([box(-81.1,41.3,81.1,63.8),*[sector(s,86.3,127.5) for s in (-1,1)]]); crown = crown.buffer(13,quad_segs=24).buffer(-13,quad_segs=24); ribs = [sector(s,102.2,111.4) for s in (-1,1)]
def bore(r): return Point(0,0).buffer(r,48)
def end_stand(name, x, side, src, note, foot, r, arms=False, nb=''):                     # x: its left face; side: where the foot reaches to
    rib, back = (x,x+29.2), (x+29.2,x+38.4); part_ = lambda n, g, a, b, m=None, t=note: add(n,ev(g),a,b,axis='x',src=src,note=t,mat=m); inn = box(-152.5,-1e3,152.5,1e3)
    part_(name,unary_union([box(-81,28.7,81,41.4),box(-81,15.9,-68.4,28.8),box(68.4,15.9,81,28.8)]),x,x+38.4)
    if foot: part_(name,crown.intersection(inn),*back); part_(name,unary_union([g.intersection(inn) for g in ribs]).difference(box(-200,0,200,41.4)),*rib)
    else:                                                                              # B: plate and rib run into the pillars' feet
        w = box(-141.3,-1e3,141.3,1e3); boss = unary_union([*[Point(s*68.5,61.2).buffer(10.7,24) for s in (-1,1)]]); part_(name,crown.intersection(w).difference(unary_union([Point(s*68.5,61.2).buffer(4.75,16) for s in (-1,1)])),*back)
        g = unary_union([*ribs,boss]).difference(unary_union([box(-200,0,200,41.4),*[Point(s*68.5,61.2).buffer(4.75,16) for s in (-1,1)]])); part_(name,g.intersection(w),*rib); part_(name,unary_union([sector(s,102.2,111.4).intersection(box(-1e3,0,1e3,1e3)).difference(w) for s in (-1,1)]+[box(min(s*167,s*194),143.6,max(s*167,s*194),153) for s in (-1,1)]),x,BX+159.2-28.4)
    if foot:                                                                           # the foot: a plate on the rail, one along the engine, and a quarter circle between them, both ways
        a, b = (x,x+76.7) if side > 0 else (x+38.4-76.7,x+38.4)
        for s in (-1,1):
            part_(name,box(min(s*152.4,s*206.2),171.9,max(s*152.4,s*206.2),184.5),a,b); part_(name,Point(s*162.5,171.5).buffer(44,24).intersection(box(min(s*162.4,s*300),0,max(s*162.4,s*300),171.95)),*back)
            c = (x+38.4 if side > 0 else x); up_ = [(c+side*37.9*math.sin(t),127.6+37.9*(1-math.cos(t))) for t in np.radians(np.linspace(0,90,24))]; e = x if side > 0 else x+38.4
            w = shapely.transform(Polygon([(e,127.6),*up_,(c+side*38.3,172),(e,172)]),lambda v: np.c_[v[:,0],LONG-(41.5+(v[:,1]-41.5)*kz)]); add(name,w,*sorted((BY+s*152.4,BY+s*162.5)),axis='y',src=src,note=note)
    # the bearing: a block between two raised edges, and a cap. The shaft lies in both
    n1, n2_ = 'Bearing of the long shaft', 'Cap of the long shaft’s bearing'; low_ = box(-60.6,0,60.6,28.7)
    if arms:
        eye = [Point(s*107.9,0).buffer(13,32) for s in (-1,1)]; low_ = unary_union([low_,box(-107.9,0,107.9,13.),*eye]); hole = lambda h: low_.difference(unary_union([bore(r),*[Point(s*107.9,0).buffer(h,24) for s in (-1,1)]]))
        part_(n1,hole(7.7).difference(unary_union(eye)),x,x+1.5,t=nb); part_(n1,hole(7.7),x+1.5,x+7.5,t=nb); part_(n1,hole(4.95),x+7.5,x+38.4,t=nb); part_(n1,unary_union([g.difference(Point(s*107.9,0).buffer(7.7,24)) for g, s in zip(eye,(-1,1))]),x-1.1,x+1.5,t=nb)
    else: part_(n1,low_.difference(bore(r)),x,x+38.4,t=nb)
    part_(n2_,unary_union([box(-52.4,-12.6,52.4,0),bore(28.6)]).intersection(box(-60,-60,60,0)).difference(bore(r)),x,x+38.4,t='')
    m = x+19.2
    for s in (-1,1):
        n3 = 'Bolt of the long shaft’s bearing'; c = Point(m,BY+s*33.4); add(n3,c.buffer(6.4,16).difference(box(m-9,BY+s*33.4-.8,m+9,BY+s*33.4+.8)),LONG+10.4,LONG+12.9,src=src,mat='steel'); add(n3,c.buffer(6.4,16),LONG+7.2,LONG+10.4,src=src,mat='steel'); add(n3,c.buffer(4.6,16),LONG-26.7,LONG+7.2,src=src,mat='steel')
        c = Point(m,BY+s*49); add(n3,c.buffer(6.5,16),LONG-5.7,LONG-.05,src=src,mat='steel'); add(n3,c.buffer(4.8,16),LONG-43.2,LONG-5.7,src=src,mat='steel')
end_stand('End arch',706.9,1,s4,'It ties the two rails together under the cams, and it carries the right end of the shaft that drives the printer.',False,13.55)
end_stand('Stand of the long shaft',-778.6,-1,'Babbage’s drawings A/163 and A/165','It holds up the long shaft half way. He shows it from the front only. The rest is taken from the stand at the left end, which has the same section.',True,15.05)
end_stand('Stand of the long shaft',x0,1,'Babbage’s drawing A/165','It stands on the rails at their left end. He drew it at full size.',True,13.55,True,'Its lower half has two arms. A bolt through each of them holds the ring that throws the winding clutch out.')
bars = {n: c for n,c in (('12A',links['chains']['even']),('13A',links['chains']['odd']),('10C',links['second']['lifts']['gz']),('7G',links['lifts']['gz']),('4D',links['lifts']['dz']),('5D',links['second']['lifts']['dz']))}
def slot(c): t = links['bar']; return box(-c['ybar']-c['half']-.5,t-c['depth']-.3,-c['ybar']+c['half']+.5,t+60)
bed = unary_union([box(240,463,590,528),*[scale(Point(x,495.5).buffer(1,quad_segs=16),24,32.5) for x in (240,590)]]).difference(unary_union([scale(Point(x,463).buffer(1,quad_segs=16),a,b) for x,a,b in ((297,31,27),(401,31,30),(509,51,30))])); bed = Polygon(q(bed.exterior.coords)); five = [slot(bars[n]) for n in ('12A','13A','10C','7G','5D')]
add('Bar bracket',bed.difference(unary_union(five)),BX+121.5,BX+131.5,axis='x',src=s4,note='Five sliding bars rest in its notches. We had placed the bars from other sheets, and every one drops into its notch.')
bx = BX+131.5; c_ = (bx,LONG+39.); leg_ = Polygon([(BX+121.5,LONG+90.5),(bx,LONG+90.5),*arc(*c_,40.7,39.6,90,0,20),(bx+40.7,LONG-30.5),(bx+31.4,LONG-30.5),*arc(*c_,31.4,30.,0,90,20),(BX+121.5,LONG+69.)]); nl = 'Its two legs bend round the bearing and are screwed to the stand below.'
for s_ in (-1,1):
    y0, y1 = BY+s_*68.5-12.5, BY+s_*68.5+12.5; add('Bar bracket',leg_,y0,y1,axis='y',src=s4,note=nl); foot_ = unary_union([box(y0,LONG-83,y1,LONG-30.5),Point(BY+s_*68.5,LONG-83).buffer(12.5,24)]); add('Bar bracket',foot_.difference(Point(BY+s_*68.5,LONG-61.4).buffer(6.4,24)),745.35,bx+40.7,axis='x',src=s4,note=nl)
    c = Point(BY+s_*68.5,LONG-61.4); add('Screw of the bar bracket',c.buffer(6.3,24).difference(rotate(box(BY+s_*68.5-9,LONG-61.4-.8,BY+s_*68.5+9,LONG-61.4+.8),45*s_,origin=c)),bx+38.2,bx+40.6,axis='x',src=s4,mat='steel'); add('Screw of the bar bracket',c.buffer(6.3,24),bx+34.5,bx+38.2,axis='x',src=s4,mat='steel'); add('Screw of the bar bracket',c.buffer(4.7,24),707.4,bx+34.5,axis='x',src=s4,mat='steel')
for n, x in (('right',R),('left',L+78)): add('Bar support',box(BY-205,-876,BY+203,-820).difference(unary_union([slot(c) for c in bars.values()])),x,x+(9 if n == 'right' else 12.5),axis='x',src='Babbage’s drawings A/163 and A/177',note='Fixed across the two uprights. All six of the lower bars slide in its notches.')

# ---- what holds the rockers and the feet of the shafts, A/177 (11.59 px/mm; seventh column at 8595, 4604) and A/163: two long beams, their axles from one to the other, and a strip under every shaft
s5 = 'Babbage’s drawings A/163 and A/177'; Fz = (BZ-25.4+12.3,BZ-25.4+75.7); a, b = L+28.5, R-28.5; n5 = 'Two of these run the length of the engine, front and back. The rockers’ axles sit in them.'
for y, d in ((-144.6,1),(149.6,-1)):
    o = sorted((y,y+8*d)); w = sorted((y,y+19*d)); add('Rocker beam',box(a,o[0],b,o[1]),*Fz,src=s5,note=n5)
    for z in ((Fz[0],Fz[0]+8),(Fz[1]-8,Fz[1])): add('Rocker beam',box(a,w[0],b,w[1]),*z,src=s5,note=n5)
    for x in (a,b-42): add('Rocker beam',box(x,min(y,(FRONT if d > 0 else BACK)+d*WALL),x+42,max(y,(FRONT if d > 0 else BACK)+d*WALL)),*[(Fz[0]+Fz[1])/2+q for q in (-8,8)],src=s5,note='Its bracket to the upright is simplified.')
gx = {(C['G'][0],C['G'][1],C['rg'],k,'rockers') for k,Q in ((0,links['lifts']),(1,links['second']['lifts'])) for C in Q.values()}|{(C['G'][0],C['G'][1],C['rg'],k,'lock cranks') for k,C in enumerate((links['chains']['odd'],links['chains']['even']))}; seen = set()
for x, z, r, k, who in sorted(gx):
    for m in range(5):
        X = x-2*P*m; key = (round(X),round(z))
        if key in seen or X < a+45: continue
        if who == 'rockers' and X < (-6*P+30): continue
        seen.add(key); add('Rocker axle',Point(X,z).buffer(r-.02,quad_segs=8),-140.6,145.6,axis='y',src=s5,note='One fixed axle, held at both ends. The %s turn on it.'%who)
nk = links['lifts']['gz']['neck']+.45
for c in range(8):
    x = (c-6)*P; w = [Point(x,0),*([Point(x+(W2 if (7-c)%2 == 0 else W)[0],(W2 if (7-c)%2 == 0 else W)[1])] if c < 7 else [])]
    for m, h in ((x,w),*([(x+P/2,[Point(x+P/2,-49.7014)])] if c < 7 else [])): add('Foot plate',box(m-13.6,-161,m+13.6,165.6).difference(unary_union([q.buffer(nk) for q in h])),Fz[0]-9.5,Fz[0],src=s5,note='The feet of the shafts slide and turn in these strips. Two screws hold each to the beams.')
# ---- the guides of the racks (t-157): section from A/160, lengths and feet from A/163, plan from A/161. v = distance from the shafts' line toward the bar's back, h = height from the rack's middle
sg = 'Babbage’s drawings A/160, A/161 and A/163'; ng = 'The rack’s flange slides in a groove between two lips, so the rack can only go to and fro.'
LIP_, BODY, STRIP, SHELF, WALLV = (54.8,61.5), (61.5,69.2), (69.2,79.2), (25.75,35.25), None      # mm, off A/160 at 11.59 px/mm
def guide(name, sgn, ya, tracks, x0, x1, wall, hub=(), half=62., back=None):
    """tracks: (height of the rack's middle, the columns' places, shelf below?, shelf above?, right end)"""
    Y = lambda a, b: sorted((ya+sgn*a,ya+sgn*b)); bx = lambda a, b, v: box(a,Y(*v)[0],b,Y(*v)[1])
    bore = unary_union([Point(x,ya+sgn*hub[1]).buffer(13.3,24) for x in hub[0]]) if hub else Polygon(); put = lambda g, lo, hi: add(name,g.difference(bore),lo,hi,src=sg,note=ng)
    for cz, xs, below, above, a, b in tracks:
        for up in (1,-1):
            for x in xs:
                e = (max(a,x-half),min(b,x+half)); z = lambda lo, hi: sorted((cz+up*lo,cz+up*hi))
                put(bx(*e,LIP_),*z(18.,SHELF[0])); put(bx(*e,STRIP),*z(17.,SHELF[0])); put(bx(*e,BODY),*z(23.3,SHELF[0]))
            if (up > 0 and above) or (up < 0 and below):
                top = hub and cz == max(t[0] for t in tracks) and up > 0; g = bx(a,b,(54.8,88.4 if top else back or wall[1]))      # the topmost shelf is narrower on A/160 (115 mm, not 126): the big bevel wheels turn just behind it
                if hub: g = unary_union([g,*[Point(x,ya+sgn*hub[1]).buffer(26.3 if top else 37.,32).intersection(box(a,-1e4,b,1e4)) for x in hub[0]]])
                put(g,*z(*SHELF))
    return Y, bx, put
AX, HUBY = [1,0], 88.8365; O, E = 'turns', links['second']['turns']; zc = lambda t, n: t[n]['z']; ox = [P-2*P*k for k in range(4)]; ex = [-2*P*k for k in range(4)]; XL, XR = L+WALL, R-WALL
hubs = ([*(-3.45-2*P*k for k in range(4)),*(-174.05-2*P*k for k in range(3))],HUBY); zo, ze = zc(links['turns'],'arm'), zc(E,'arm'); PXV = lambda px: -6*P+(px-3070)/1.787; ZV = lambda pz: zo-(pz-2799)/1.787
# figure wheels, 2J
leg0, leg1, end2 = PXV(2880), PXV(2960), 62.
Y, bx, put = guide('Rack guide, 2J',1,0.,[(zo,ox,True,True,leg0,R-WALL-3),(ze,ex,True,True,leg0,end2)],0,0,(79.2,88.4),hubs,back=96.6)
for a, b, cz in ((leg0,XR-3,zo),(leg0,end2,ze)):                                       # the wall behind the bar goes round each upright shaft in a half pipe
    pipe = unary_union([Point(x,HUBY).buffer(22.9,24) for x in hubs[0] if x < b]).intersection(box(-1e4,79.2,1e4,1e3)); put(unary_union([box(a,79.2,b,88.4),pipe]),cz-SHELF[0],cz+SHELF[0])
for a, b in ((leg0,leg1),(17.,51.5)): put(box(a,63.8,b,96.6),zo+SHELF[1],ze-SHELF[1])
foot = [(PXV(x),ZV(y)) for x, y in ((2733,2849),(2738,2820),(2752,2798),(2775,2782),(2805,2773),(2835,2766),(2856,2752),(2872,2728),(2880,2695))]; add('Rack guide, 2J',Polygon([*foot,(leg0,zo-SHELF[0])]+[(foot[0][0],zo-SHELF[0])]),79.2,88.4,axis='y',src=sg,note='The foot of the casting, with his curve.')
put(box(foot[0][0],54.8,leg0,96.6),zo-SHELF[1],zo-SHELF[0])
c0, c1 = zo+SHELF[1], ze-SHELF[1]; add('Rack guide, 2J',Polygon([(51.5,c0),*[(51.5+62*(1-math.cos(t)),c0+62*(1-math.sin(t))) for t in np.linspace(math.pi/2,0,14)],(51.5,c0+62)]),79.2,88.4,axis='y',src=sg,note='His curve at the right-hand end.')
# sectors, 1H and 1L; the carry levers' reset, 4K and 5K in one casting
ys = -49.702; plates = []
for nm, t, xs in (('Rack guide, 1H',links['turns'],[P/2-2*P*k for k in range(4)]),('Rack guide, 1L',E,[-P/2-2*P*k for k in range(4)])):
    cz = zc(t,'T'); Y, bx, put = guide(nm,-1,ys,[(cz,xs,True,True,XL,XR)],0,0,(89.4,98.9)); put(bx(XL,XR,(89.4,98.9)),cz-SHELF[0],cz+SHELF[0]); plates.append((nm,-174.,-129.9,cz-SHELF[1],cz+SHELF[1]))
k5, k4 = zc(links['turns'],'a'), zc(E,'a'); nm = 'Rack guide, 4K and 5K'
Y, bx, put = guide(nm,1,HUBY,[(k5,[-3.45-2*P*k for k in range(4)],False,True,XL,XR),(k4,[-174.05-2*P*k for k in range(3)],True,False,XL,XR)],0,0,(89.3,98.8),half=30.)
put(bx(XL,XR,(89.3,98.8)),k4-SHELF[0],k5+SHELF[0]); put(bx(XL,XR,(54.8,89.3)),k4+SHELF[0],k5-SHELF[0]); plates.append((nm,178.1,243.,k4-SHELF[1],k5+SHELF[1]))
def screw(name, x, y, z, axis, r=6.3, h=3.):
    """a slotted head, as he draws them"""
    c = {'z':(x,y),'x':(y,z),'y':(x,z)}[axis]; at0 = {'z':z,'x':x,'y':y}[axis]; add(name,Point(*c).buffer(r,12).difference(LineString([(c[0]-9,c[1]-9),(c[0]+9,c[1]+9)]).buffer(.7)),min(at0,at0+h),max(at0,at0+h),axis=axis,src=sg,note='Slotted, as he draws his screws.')
inner = ((XL,1),(XR,-1))
for nm, y0, y1, z0, z1 in plates:
    for x, d in inner:
        add(nm,box(y0,z0,y1,z1),*sorted((x,x+d*9.5)),axis='x',src=sg,note='The end of the casting, against the upright.')
        for z in (z0+16,z1-16): screw('Screw',x+d*9.5,(y0+15 if y0 < 0 else y1-15),z,'x',h=d*3.)
# the two shelves 2J stands on, 'I' on A/160: from back upright to front, rising at the front to clear the sectors' links
YI = lambda px: 75.9+(8285-px)/11.59; ZI = lambda pz: zo-SHELF[1]-(pz-4558)/11.59
web = [(6425,5165),(6425,4220),(7005,4220),(7005,4290),(7015,4370),(7050,4450),(7120,4520),(7200,4557),(7290,4570),(9200,4580),(9270,4430),(9400,4250),(9600,4060),(9900,3870),(10280,3712),(10420,3640),(10500,3530),(10527,3420),(10530,3360),(11110,3360),(11110,4240),(10530,4240),(10350,4252),(10150,4320),(9950,4440),(9790,4620),(9690,4830),(9650,5000),(9640,5110),(7010,5110),(7010,5165)]
flange = [(6425,4570),(9330,4570),(10485,3780),(11110,3780),(11110,3885),(10530,3885),(9380,4685),(6425,4685)]
for x, d in inner:
    pt = lambda q: Polygon([(YI(a),ZI(max(b,4558) if 7250 < a < 9250 and b < 4600 else b)) for a, b in q])
    add('Shelf under the rack guide, I',pt(web).difference(pt(flange)),*sorted((x,x+d*9.5)),axis='x',src=sg,note='It runs from the back upright to the front one and carries the foot of the casting.'); add('Shelf under the rack guide, I',Polygon([(YI(a),ZI(b-12)) for a, b in flange]),*sorted((x,x+d*49.6)),axis='x',src=sg,note='It runs from the back upright to the front one and carries the foot of the casting.')
    for y, z in ((222,-520),(222,-470),(-150,-440),(-150,-400)): screw('Screw',x+d*9.5,y,z,'x',h=d*3.)
# ---- the foot bearing of the cam shaft, 5B: an oil bath that stands still; the collar that turns in it is in drive.js. A/160, Swade fig. 7.5
sb = 'Babbage’s drawing A/160'; turned('Oil bath of the cam shaft',BX,BY,[(16.1,BZ-26),(20.8,BZ-26),(20.8,BZ),(30.8,BZ),(30.8,BZ+17.1),(27.2,BZ+17.1),(27.2,BZ+6.7),(19.2,BZ+6.7),(19.2,BZ+11.6),(16.1,BZ+11.6),(16.1,BZ-26)],sb,'The whole weight of the cams turns on a collar that sits in this ring of oil.')
for q in [q for q in parts if q['name'] == 'Cam stack, lower plate']:                  # the bath's neck goes down through the plate
    q['rings'] = rings(Polygon(q['rings'][0],q['rings'][1:]).difference(Point(BX,BY).buffer(20.9,32)))[0]
for q in [q for q in parts if q['name'] == 'Left front upright']:                      # OURS: a shallow recess. At the end of its stroke the last sectors' rack would run 8 mm into the upright
    g = Polygon(q['rings'][0],q['rings'][1:]); cz = zc(E,'T'); lo, hi = q['span']; parts.remove(q); n = 'A shallow recess at the height of the last rack is ours: without it the rack’s end runs 8 mm into the iron.'
    for k, a, b in ((g,lo,cz-18.5),(g.difference(box(XL-10.5,-127.5,XL+1,-116)),cz-18.5,cz+18.5),(g,cz+18.5,hi)): add(q['name'],k,a,b,src=q['src'],note=n)
for q in [q for q in parts if q['name'] == 'Foot plate']:                              # A/161 draws one slotted screw at each end of every strip
    xs = [v[0] for v in q['rings'][0]]; m = (min(xs)+max(xs))/2; g = Polygon(q['rings'][0],q['rings'][1:])
    for y in (154.3,-154.3): screw('Screw',m,y,q['span'][1],'z')
json.dump(dict(parts=parts,face=FACE,top=TOP,bars=[round(L+47,1)]),open(os.path.join(WEB,'frame.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(parts),'pieces; frame %.1f long, %.1f deep, %.0f high'%(R-L,BACK-FRONT,TOP[1]-RAIL+76.2),'; %.2f in, %.2f in, %.2f in'%((R-L)/25.4,(BACK-FRONT)/25.4,(TOP[1]-RAIL+76.2)/25.4))
print('notches on A/167 against our bars (mm behind the cam shaft):',{n: (round((v-450.5)/1.4975,1),round(-bars[n]['ybar']-BY,1)) for n,v in (('12A',248),('13A',346),('10C',362),('7G',450),('5D',580))},'bar tops: his %.1f, ours %.1f below the plate'%((460-435)/1.4975,BZ-25.4-links['bar']))
