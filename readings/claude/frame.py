"""The frame round the eight columns and the cams (t-143). Writes web/frame.json. Millimetres; x right, y toward the back, z up; origin at the sixth column, as in the page.
Read by eye off gridded enlargements of the ink, to about half a millimetre on the big sheets (11.58 px/mm) and one on A/163 and A/164:
  A/176 plan: lower tray, uprights, bearing plates.   A/177 plan: the notch in the right front upright.   A/167 elevation and end view: rails, pillars, end arch, bar bracket.
  A/163 elevation: every height of the trays and uprights.   A/159 and A/164: the cam stack's three plates.
The columns are evenly spaced, so the frame is laid out from the outer columns, not copied from A/163's left half (columns.md, Swade p. 48). frame.py check compares sheets."""
import json, os, sys, math
import numpy as np
from shapely.geometry import Polygon, Point, box, MultiPolygon, LineString
from shapely.ops import unary_union
from shapely.affinity import scale, translate
H = os.path.dirname(os.path.abspath(__file__)); WEB = os.path.join(H,'../../site')
J = lambda n: json.load(open(os.path.join(WEB,n+'.json'),encoding='utf8')); links, drive, model, eng = J('links'), J('drive'), J('model'), J('engine-data')
P = 177.4965; BX, BY, BZ = links['at']; UP = 28*25.4                               # column pitch; cam shaft and the top of its lower plate; how far 31 figures reach above three
L, R, BACK, FRONT = -6*P-206.8, P+128.0, BY+228.6, BY-228.6                          # the frame's outside, A/176: 128 mm right of the seventh column, 207 left of the results
RAIL = BZ-25.4-279.8                                                                  # top of the base rails, A/167
LOW, TOP = (-156.,-75.), (732.5,796.)                                                # trays, A/163
WALL, LEDGE, FLOOR, LIP, PLATE = 15.9, 54.5, 14.6, 3.2, 12.7                          # A/176; the floor's thickness from the dashes on A/163; the lip is Swade p. 196; the plates' thickness is OURS
parts = []
def rings(g):
    return [[[[round(x,2),round(y,2)] for x,y in r.coords[:-1]] for r in (q.exterior,*q.interiors)] for q in (g.geoms if isinstance(g,MultiPolygon) else [g]) if q.area > 2]
def add(name, g, lo, hi, axis='z', src='', note=''):
    """a flat piece: outline g, thick from lo to hi. axis x: outline is (y, z); axis y: outline is (x, z)"""
    for r in rings(g.simplify(.03)): parts.append(dict(name=name,axis=axis,rings=r,span=[round(lo,2),round(hi,2)],src=src,note=note))
def turned(name, x, y, prof, src, note=''): parts.append(dict(name=name,axis='turned',at=[round(x,2),round(y,2)],prof=[[round(a,2),round(b,2)] for a,b in prof],src=src,note=note))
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
    if (sx,sy) == (1,0): add(n,g,RAIL,nz[0],src=SRC,note=note); add(n,g.difference(notch),*nz,src=SRC,note=note); add(n,g,nz[1],TOP[0],src=SRC,note=note)
    else: add(n,g,RAIL,TOP[0],src=SRC,note=note)

# ---- trays
out, legs = box(L,FRONT,R,BACK), unary_union([g.buffer(.3,join_style=2) for g in corner.values()])
hole = fillet(box(L+LEDGE,FRONT+LEDGE,R-LEDGE,BACK-LEDGE),0,101.6); walls = out.difference(box(L+WALL,FRONT+WALL,R-WALL,BACK-WALL)); floor = out.difference(hole)
def tray(name, z, low):
    src = 'Babbage’s drawings A/163 and A/176' if low else 'Babbage’s drawings A/163 and A/164'; note = 'It carries the lower ends of all the shafts, in eight cross plates.' if low else 'It rests on the four uprights and holds the upper ends of the shafts.'
    cut = (lambda g: g.difference(legs)) if low else (lambda g: g); add(name,cut(floor),z[0],z[0]+FLOOR,src=src,note=note)
    lip = unary_union([box(L+WALL,FRONT+WALL,R-WALL,FRONT+LEDGE-8),box(L+WALL,BACK-LEDGE+8,R-WALL,BACK-WALL)]).intersection(floor); add(name,cut(lip),z[0]+FLOOR,z[0]+FLOOR+LIP,src=src,note=note)
    w = cut(walls)
    if low:                                                                           # the front and back run deeper at both ends, with a curve, A/163
        w = w.union(box(P+74.2,-42.5,R-WALL,115.1).difference(box(-1e4,-1e4,P+84.2,1e4))); d = z[0]-29; a, b = L+105, R-107
        prof = Polygon([(L+76.5,z[0]),(L+76.5,d),(a,d),*[(x,y) for x,y in arc(a+61,d,61,29,180,90)],*arc(b-63,d,63,29,90,0),(R-76.5,d),(R-76.5,z[0])])
        for y in ((FRONT,FRONT+WALL),(BACK-WALL,BACK)): add(name,prof,*y,axis='y',src=src,note=note)
        for x in ((L,L+WALL),(R-WALL,R)): add(name,box(FRONT+76.5,d,BACK-76.5,z[0]).difference(Point(-101.,-158.6).buffer(3.,16)) if x[1] == R else box(FRONT+76.5,d,BACK-76.5,z[0]),*x,axis='x',src=src,note=note+(' The small hole near the front is ours: the wire to the crank has to get through here.' if x[1] == R else ''))
    add(name,w,z[0] if not low else z[0]+FLOOR,z[1],src=src,note=note)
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
piv = lambda n: model['bodies'][n]['pivot']; W, C = piv('warning_shaft'), piv('carry_shaft'); W2, C2 = (-W[0],W[1]), (-C[0],C[1]); g = .35
def plate(c, low):                                                                    # c = 0 (results) to 7
    odd = (7-c)%2 == 0; q = outline(odd); w, k = (W2,C2) if odd else (W,C); holes = [Point(0,0).buffer(12.8+g),Point(S).buffer(12.7+g),sweep]
    if c < 7: holes += [Point(w).buffer(12.7+g),Point(k).buffer((17 if low else 11.6)+g)]
    return translate(q.difference(unary_union(holes)),(c-6)*P,0)
for z, low in ((LOW,True),(TOP,False)):
    z0 = z[0]+FLOOR+LIP
    for c in range(8): add(('Lower' if low else 'Upper')+' bearing plate',plate(c,low),z0,z0+PLATE,src='Babbage’s drawing A/176',note='Every shaft turns in one of these at each end. Its outline is his, waist and all. On every second column the back half is mirrored, to follow the mirrored shafts, as the museum also had to do. Its thickness is ours.')
FACE = [LOW[0]+FLOOR+LIP+PLATE,TOP[0]+FLOOR+LIP]                                       # where the fixed bars between the plates begin and end

# ---- base rails, A/167 and A/163
x0, x1 = L-18, BX+219.7; s2, n2 = 'Babbage’s drawings A/163 and A/167', 'The whole engine stands on two of these. His go on to the left to carry the printer, which is not built yet.'
for y, d in ((FRONT,1),(BACK,-1)):
    add('Base rail',box(x0,min(y,y+d*WALL),x1,max(y,y+d*WALL)),RAIL-76.2,RAIL,src=s2,note=n2); add('Base rail',box(x0,min(y+d*WALL,y+d*88),x1,max(y+d*WALL,y+d*88)),RAIL-76.2,RAIL-57.2,src=s2,note=n2)
    for a, b in ((L-10,L+81),(R-81,R+10),(BX-207,BX-143.5)):                           # shelves for the uprights and the left pillars
        add('Base rail',box(a,min(y+d*WALL,y+d*88),b,max(y+d*WALL,y+d*88)),RAIL-19,RAIL,src=s2,note=n2); m = (a+b)/2; add('Base rail',box(m-8,min(y+d*WALL,y+d*80),m+8,max(y+d*WALL,y+d*80)),RAIL-57.2,RAIL-19,src=s2,note=n2)

# ---- cam stack: pillars, three plates, crank bearing. From the cam shaft. A/164 (2.881 px/mm, turned .0115), A/159, A/163
lowp, upp = [(-178.3,189),(-178.3,-189),(159.2,169.7),(159.2,-169.7)], [(-136.6,194.7),(-136.6,-194.7),(183.8,137.1),(183.8,-137.1)]
Z = lambda z: BZ+z
def pillar(x, y, a, b, r=17., cap=25.7): turned('Cam stack pillar',BX+x,BY+y,[(0,a),(cap,a),(cap,a+4),(r+3,a+11),(r,a+15),(r,b-15),(r+3,b-11),(cap,b-4),(cap,b),(0,b)],s2,'Four below the cams and four round them, in two tiers.')
for x, y in lowp:
    a = RAIL
    if x > 0: a = RAIL+4; turned('Pillar foot',BX+x,BY+y,[(0,RAIL-43.8),(28.4,RAIL-43.8),(28.4,a),(0,a)],s2); add('Pillar foot',box(BX+x-39,BY+y-39,BX+x+39,BY+y+39).intersection(box(-1e4,FRONT+WALL,1e4,BACK-WALL)),RAIL-57.2,RAIL-43.8,src=s2)
    pillar(x,y,a,Z(-25.4))
for x, y in upp: pillar(x,y,Z(0),Z(231)); pillar(x,y,Z(243.7),Z(585.5))
def cam_plate(xl0, xl1, xr0, xr1, pads, lo, hi):
    pins = {k: (p,r) for k,(p,r,a,b) in rods.items() if a < hi and b > lo}; near = [p for p,_ in pins.values()]      # a lug and a hole for each follower's spindle that reaches this plate
    bars = [box(xl0,-178.5,xl1,178.5),box(xr0,-178.5,xr1,178.5),box(xl0,153.5,xr1,178.5),box(xl0,-178.5,xr1,-153.5),box(-11.4,-178,11.4,178),box(xl0,-11,xr1,11)]
    web = fillet(unary_union(bars),7); hub = unary_union(bars[4:6]).buffer(46,quad_segs=12).buffer(-46,quad_segs=12)
    pad = lambda x, y, r=33.5: box(x-r,y-r,x+r,y+r).difference(unary_union([Point(x+i*r,y+j*r).buffer(12) for i in (1,-1) for j in (1,-1)]))        # square with hollowed corners
    arm = lambda p: LineString([p,min(((xl0+xl1)/2,p[1]),((xr0+xr1)/2,p[1]),(p[0],166),(p[0],-166),key=lambda q: math.dist(p,q))]).buffer(20)
    body = fillet(unary_union([web,hub,*[pad(*p) for p in pads],*[Point(p).buffer(24,quad_segs=12) for p in near],*[arm(p) for p in near]]),8)
    return body.difference(unary_union([Point(0,0).buffer(drive['R']+g),*[Point(p).buffer(r+g) for p,r in pins.values()]]))
# the spindles the followers turn on, from the page's own rods: where each begins and ends above the lower plate
rods = {}
for k,f in drive['followers'].items(): zs = [v for p in f['parts'] for v in p['z']]; rods[k] = [tuple(f['pivot']),8.,min(zs)-6,max(zs)+6]
for c in [*links['chains'].values(),*links['lifts'].values(),*links['second']['lifts'].values()]: r = rods[str(c['cams'])]; t = c.get('top',links['bar'])-BZ; r[1] = max(r[1],c['rs']); r[2] = min(r[2],t-23); r[3] = max(r[3],t+10)
# those that stop short in mid-air run on to the plates he shows holding them, A/164: 9 and 11 between the lower and middle plates, 17 to 27 between the middle and upper
ends = {'9': (-25.4,243.7),'11': (-25.4,243.7),'17': (231,604.5),'19': (231,604.5),'21': (231,604.5)}
for k,(a,b) in ends.items(): p, r, *_ = rods[k]; rods[k][2:] = [a,b]; turned('Follower’s spindle',BX+p[0],BY+p[1],[(0,Z(a)),(7.8,Z(a)),(7.8,Z(b)),(0,Z(b))],'Babbage’s drawing A/164')
for k in ('23','25','27'): del rods[k]
s3 = 'Babbage’s drawings A/159, A/163 and A/164'; at = lambda q: translate(q,BX,BY)
add('Cam stack, lower plate',at(cam_plate(-171.1,-144,171.8,198.2,[*lowp,*upp],-25.4,0)),Z(-25.4),Z(0),src=s3,note='He wrote on it: lower framing plate, 1 inch thick.')
add('Cam stack, middle plate',at(cam_plate(-171.1,-134.3,171.8,198.2,upp,231,243.7)),Z(231),Z(243.7),src=s3,note='He wrote on it: middle framing plate, ½ in. thick.')
add('Cam stack, upper plate',at(cam_plate(-152.7,-120.5,167.1,198.7,upp,585.5,604.5)),Z(585.5),Z(604.5),src=s3,note='He wrote on it: upper framing plate, ¾ inch thick.')
zc = BZ+719.; ped = Polygon([(-56,Z(604.5)),(56,Z(604.5)),(56,Z(620)),(34,Z(620)),(34,zc),*arc(0,zc,34,34,0,180),(-34,zc),(-34,Z(620)),(-56,Z(620))]).difference(Point(0,zc).buffer(29.4))
add('Crank bearing',translate(ped,BY,0),BX+167,BX+198.5,axis='x',src='Babbage’s drawings A/163 and A/164',note='Four and a half inches from its base to the middle of the shaft. Its outline seen from the end is ours.')

# ---- end arch and the bracket the sliding bars rest in, A/167 end view (px on a 1500-wide copy, 1.4975 px/mm; 450.5 is the cam shaft, 435 the underside of the lower plate)
yy = lambda v: BY+(v-450.5)/1.4975; zz = lambda v: BZ-25.4-(v-435)/1.4975; q = lambda pts: [(yy(a),zz(b)) for a,b in pts]; sym = lambda pts: pts+[(901-a,b) for a,b in pts[::-1]]
arch = Polygon(q(sym([(242,911),(242,848),*arc(242,730,88,118,90,0,12),(330,704)]))).difference(Polygon(q(sym([(242,1000),(242,911),*arc(242,765,147,146,90,3,16)])))).buffer(0)
s4 = 'Babbage’s drawing A/167'; add('End arch',arch,BX+121,BX+149.7,axis='x',src=s4,note='It ties the two rails together under the cams. In his engine it also carries the shaft that drives the printer.')
bars = {n: c for n,c in (('12A',links['chains']['even']),('13A',links['chains']['odd']),('10C',links['second']['lifts']['gz']),('7G',links['lifts']['gz']),('4D',links['lifts']['dz']),('5D',links['second']['lifts']['dz']))}
def slot(c): t = links['bar']; return box(-c['ybar']-c['half']-.5,t-c['depth']-.3,-c['ybar']+c['half']+.5,t+60)
bed = unary_union([box(240,463,590,528),*[scale(Point(x,495.5).buffer(1,quad_segs=16),24,32.5) for x in (240,590)]]).difference(unary_union([scale(Point(x,463).buffer(1,quad_segs=16),a,b) for x,a,b in ((297,31,27),(401,31,30),(509,51,30))])); bed = Polygon(q(bed.exterior.coords)); five = [slot(bars[n]) for n in ('12A','13A','10C','7G','5D')]
add('Bar bracket',bed.difference(unary_union(five)),BX+121.5,BX+131.5,axis='x',src=s4,note='Five sliding bars rest in its notches. We had placed the bars from other sheets, and every one drops into its notch.')
for a, b in ((330,367),(534,573)):
    y0, y1 = yy(a), yy(b); add('Bar bracket',box(y0,zz(543),y1,zz(526)),BX+121.5,BX+131.5,axis='x',src=s4); add('Bar bracket',box(y0,zz(555),y1,zz(540)),BX+121.5,BX+172,axis='x',src=s4); add('Bar bracket',box(y0,zz(803),y1,zz(540)),BX+162,BX+172,axis='x',src=s4); add('Bar bracket',Point((y0+y1)/2,zz(753)).buffer(10),BX+149.7,BX+162,axis='x',src=s4)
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
