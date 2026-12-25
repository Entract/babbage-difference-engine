"""What carries the small stops of every column (t-160). Writes web/hold.json; web/hold.js draws it. Nothing here touches the contact engine: no figure can change.
Babbage's sheets: A/171 plan of a column (11.592 px/mm), A/160 and A/161 the yoke under the figure wheels (11.6 px/mm), A/176 the opening in the bearing plate.
Millimetres about the column's own wheel axis: x right, y toward the back, z up, all as he drew it, that is as on an even column. Odd columns are the mirror image.
  2K   the rail of the reset stops. It holds on to the guide post by screws in slots, so its height can be set.
  3N   the spring box on the arm that carries a carry latch 2K: a box with a bored hole, a coil spring in it, a screw from below in a slot of the arm. The latch presses the spring with a round stud and turns on a long hub.
  the keys: one in the levers' shaft, one on every drive arm of the wheels' shaft (his letter 2t), one in the carry shaft. And the boss 3γ on the levers' arm, on which the lever turns.
  S    the bar of the zero stops. 7K, a yoke, carries it: it sits in a groove of the collar 2B on the wheels' shaft, so the stops rise and fall with the wheels and do not turn.
Read straight off the ink: every outline below. OURS: how many screws hold the rail over 31 figures (he shows one in the four he draws), the bar's top end, and the shape of the yoke's two prongs to about a millimetre."""
import json, math, os, numpy as np
from shapely.geometry import LineString, Point, Polygon, box
from shapely.affinity import rotate
from shapely.ops import unary_union
H = os.path.dirname(os.path.abspath(__file__)); WEB = os.path.join(H,'../../site'); J = lambda n: json.load(open(os.path.join(WEB,n+'.json'),encoding='utf8'))
model, links, frame = J('model'), J('links'), J('frame'); TURN = 2.; PITCH = 25.4; UP = 28*PITCH; f = lambda v: round(float(v),3)      # every column's parts stand two degrees round (web_export.py); the guide posts do not
out = {}
def rings(g): return [[[f(x),f(y)] for x, y in r.coords[:-1]] for r in (g.exterior,*g.interiors)]
Zs, Ys = ((1,0,0),(0,1,0),(0,0,1)), ((1,0,0),(0,0,1),(0,-1,0))                         # outline in plan, thick upward; outline seen from the front, thick from back to front (its numbers are minus y)
def put(name, g, a, b, basis=Zs, at=(0,0,0)):
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        if q.area > .05: out.setdefault(name,[]).append(dict(p=rings(q.simplify(.02)),d=[f(a),f(b)],u=[[f(v) for v in e] for e in basis],o=[f(v) for v in at]))
def tris(i):
    t = model['tris'][i]; return unary_union([Polygon([tuple(t[j+k:j+k+2]) for k in (0,2,4)]).buffer(.001) for j in range(0,len(t),6)]).simplify(.02)
slotted = lambda r, w=.75, a=0: Point(0,0).buffer(r,16).difference(rotate(box(-20,-w,20,w),a,origin=(0,0)))

# ---- 2K: the rail, A/171. The post's two outer corners, with 6.64 mm round them
post = tris(51); a, b = np.array((49.6,62.5)), np.array((60.,52.4)); body = LineString([a,b]).buffer(6.64,quad_segs=16).difference(post.buffer(.01,join_style=2)); body = max(body.geoms,key=lambda g: g.area) if hasattr(body,'geoms') else body
t = (a-b)/np.linalg.norm(a-b); n = np.array((t[1],-t[0])); n = n if n@a > 0 else -n; t = np.array((-n[1],n[0])); m = (a+b)/2                                  # along the rail's width, and outward
stops = [p for p in model['bodies']['reset_stops']['prisms']]; low = min(p[1] for p in stops); high = max(p[2] for p in stops)+UP; lo, hi = low-2.5, high+2.5
rect = lambda half, d0, d1: Polygon([tuple(m+t*u+n*v) for u, v in ((-half,d0),(half,d0),(half,d1),(-half,d1))]); FACE, SLOT, HEAD = 6.64, 19.4, 3.
slot = unary_union([rect(3.1,-2,FACE+1),rect(4.3,FACE-HEAD,FACE+1)]); level = lambda j: UP-j*PITCH; mids = [level(j)+3.2 for j in range(1,30,4)]                     # between two stops
z = lo
for c in sorted(mids): put('rail',body,z,c-SLOT/2); put('rail',body.difference(slot),c-SLOT/2,c+SLOT/2); z = c+SLOT/2
put('rail',body,z,hi); B = [(*t,0),(0,0,1),(*n,0)]; assert np.allclose(np.cross(B[0],B[1]),B[2])
root = Polygon([(48.1,71.8),(62.7,60.2),(59.5,57.5),(50.,66.5)]).difference(post.buffer(.01,join_style=2)); arms = sorted({(p[1],p[2]) for p in stops if p[0] == 29}); first = arms[0]      # the post is not turned and the arms are: a small root joins them. OURS
for j in range(30): put('rail',root.difference(body),first[0]+j*PITCH,first[1]+j*PITCH)
for c in mids: at = (*m,c); put('railscrews',slotted(4.15),FACE-HEAD,FACE-.1,B,at); put('railscrews',Point(0,0).buffer(3.,12),-9.4,FACE-HEAD,B,at)
print('rail 2K: %.1f to %.1f, %d screws, %d stops; root and arm share %.0f mm2'%(lo,hi,len(mids),30,root.intersection(tris(29)).area))

# ---- S and 7K, A/160 and A/161. Heights from the middle of the toothed segment 2B on the same shaft
turned = lambda q: rotate(q,TURN,origin=(0,0)); c_, s_ = math.cos(math.radians(TURN)), math.sin(math.radians(TURN)); R = lambda v: (v[0]*c_-v[1]*s_,v[0]*s_+v[1]*c_,v[2]); Y2 = [R(e) for e in Ys]
GROOVE = (12.2,28.); COLLAR = dict(bottom=-48.7,sleeve=18.55,flange=22.6,neck=16.65,groove=GROOVE,top=35.3); X0, X1, YF, YB, YP = 50.6, 70.1, 21.3, 28.9, 14.1; top = GROOVE[0]+64.2; heads = (GROOVE[0]+9.5,GROOVE[0]+53.7); xs = 60.3
fork = Point(0,0).buffer(22.7,32).difference(unary_union([Point(0,0).buffer(17.3,32),box(-40,-17.3,0,17.3)])); arm = Polygon([(19.6,10.3),(22.,4.),(X0+.5,14.4),(X0+.5,21.25)]).difference(Point(0,0).buffer(17.3,32))
plate = box(X0,YP,X1,YF-.05); put('yoke',turned(unary_union([fork,arm,box(X0,YP,X0+.6,YF-.05)])),GROOVE[0]+.1,GROOVE[1]-.1)
ho = lambda r: unary_union([Point(xs,q).buffer(r,16) for q in heads]); face = box(X0+.55,GROOVE[0]+.1,X1,GROOVE[1]-.1).union(box(X0,GROOVE[1]-.1,X1,top)); put('yoke',face.difference(ho(5.05)),-(YP+3.1),-YP,Y2); put('yoke',face.difference(ho(3.65)),-(YF-.05),-(YP+3.1),Y2)
for q in heads: put('zeroscrews',Point(xs,q).buffer(5.,16).difference(rotate(box(xs-9,q-.8,xs+9,q+.8),-42,origin=(xs,q))),-(YP+3.1),-(YP+.05),Y2); put('zeroscrews',Point(xs,q).buffer(3.6,12),-(YB+1.3),-(YP+3.1),Y2)
ins = .03; bar = turned(box(X0+ins,YF+ins,X1-ins,YB-ins)); out['bar'] = {}; tops = frame['face'][1]+12.7+9.5+7.6+4                                                            # a little above its guide even when the shaft is down
for kind, K in (('even',links['second']),('odd',links)):
    C = K['turns']['arm']; z0 = C['z']+3.8                                             # turns.js: the segment's middle when the shaft is up
    put('b',box(X0+ins,GROOVE[0]+.1,X1-ins,top).difference(ho(3.65)),-(YB-ins),-(YF+ins),Y2); put('b',bar,top,tops-z0); out['bar'][kind] = out.pop('b'); print('bar S,',kind,'column: segment at %.1f, bar from %.1f to %.1f'%(z0,z0+GROOVE[0]+.1,tops))
# ---- the locks of the odd columns, below the wheels. On his plan (A/161) the lock's point drops into a gap of the toothed segment 2B. The odd columns are mirrored, and there a tooth stands in its place at the end of the swing: held.cs found the two 2.4 mm inside each other.
# The point does nothing below the wheels, and the rack needs the tooth. So the point is taken off over the segment's height. OURS
blade = tris(42); CUT = -428.; out['lock'] = dict(blade=rings(blade.intersection(box(-1e3,-1e3,-56.02,1e3)))[0],full=rings(blade)[0],cut=CUT); print('lock: its corner stays %.1f mm from the axis where it is cut, the teeth reach 53.2'%(blade.intersection(box(-1e3,-1e3,-56.02,1e3)).distance(Point(0,0))+0))
stored = tris(40); print('bar against the stored zero stop: %.1f of %.1f mm2 of the bar lie in it'%(bar.intersection(stored).area,bar.area))
# ---- 3N, the spring box of the carry latch, A/171: plan and side view, lines and circles fitted to the ink (rms 0.1 to 0.2 px). In the plan u runs along the box from its mouth to its closed end, n across it, both in sheet pixels
SC, CX, CY = 11.592, 2723.64, 6060.75; UX, UY = .8974, -.4413; T2 = math.radians(TURN)
def at(u, n): px, py = u*UX-n*UY, u*UY+n*UX; X, Y = (px-CX)/SC, -(py-CY)/SC; return np.array((X*math.cos(T2)-Y*math.sin(T2),X*math.sin(T2)+Y*math.cos(T2)))
SUP, PIV = np.array(model['bodies']['support0']['pivot']), np.array(model['bodies']['detent0']['pivot']); assert np.hypot(*(at(-394.,5535.4)-PIV)) < .08, at(-394.,5535.4)-PIV
MOUTH, SHUT, FAR, TOPN, LOWN, MID = -447.2, -306.5, -292.1, 5646., 5780., 5715.; END = (-596.9,5713.,67.); SCREW = (-575.5,5713.9); ARM, UNDER = -1.087, -4.451; zz = lambda y: ARM+(1861.6-y)/SC      # heights: from the arm's upper face
BOXTOP, FOOT, HEADLOW = zz(1705.2), zz(1830.2), UNDER-(1923.5-1901.3)/SC; ZL = next(p[1:] for p in model['bodies']['detent0']['prisms']); ZB = (ZL[0]+ZL[1])/2; BORE, STUD = 99.8/2/SC, 90./2/SC      # the bore is only drawn from above. That it is round, and as high as the middle of the latch, is ours; its walls then come out equal
th = math.atan2(-UY,UX)+T2; ax = np.array((math.cos(th),math.sin(th))); side = np.array((-ax[1],ax[0])); BX3 = [(*side,0),(0,0,1),(*ax,0)]; assert np.allclose(np.cross(BX3[0],BX3[1]),BX3[2])
def quad(u0, u1, n0, n1): return Polygon([at(u0,n0),at(u1,n0),at(u1,n1),at(u0,n1)])
shift = lambda g, o: Polygon([(x-o[0],y-o[1]) for x, y in g.exterior.coords],[[(x-o[0],y-o[1]) for x, y in r.coords] for r in g.interiors]); disc = lambda c, r, k=16: Point(*c).buffer(r,k)
arm = [p for p in model['bodies']['support0']['prisms']]; plate3 = tris(arm[0][0]); sc = at(*SCREW); mouth = quad(-760,SCREW[0],SCREW[1]-25.4,SCREW[1]+25.4); inner = quad(SCREW[0]-1,SCREW[0]+23,SCREW[1]-25.4,SCREW[1]+25.4).union(disc(at(SCREW[0]+23,SCREW[1]),25.4/SC))      # the slot runs out through the arm's end, so that the box can be moved along. How far it goes in past the screw is ours, 2 mm
px = lambda x, y: tuple(at(x*UX+y*UY,-x*UY+y*UX)); hub = Point(*SUP); bored = max(plate3.interiors,key=lambda r: Polygon(r).area); plate3 = unary_union([plate3,Polygon([px(1990.7,5482.7),px(2560,5236),px(2664,5191),px(2600,5120),px(2540,5153),px(2300,5270)])]).difference(Polygon(bored).buffer(.001)) if hub.distance(plate3) > 1 else plate3      # his arm runs on under the lever's hub until it meets its ring; the first tracing stopped 4 mm short
post = tris(arm[1][0]); ARM3 = plate3.difference(unary_union([mouth,inner]))
foot = quad(END[0],MOUTH,TOPN,LOWN).union(disc(at(*END[:2]),END[2]/SC,24)); put('latchbox',foot,ARM,FOOT); wall = box(-(LOWN-MID)/SC,ARM,-(TOPN-MID)/SC,BOXTOP); o3 = (*at(MOUTH,MID),0)
put('latchbox',wall.difference(Point(0,ZB).buffer(BORE,16)),0,(SHUT-MOUTH)/SC,BX3,o3); put('latchbox',wall,(SHUT-MOUTH)/SC,(FAR-MOUTH)/SC,BX3,o3)
slot3 = rotate(box(-9,-.55,9,.55),20,origin=(0,0)); mv = lambda g: Polygon([(x+sc[0],y+sc[1]) for x, y in g.exterior.coords]); h3 = Point(0,0).buffer(43.6/SC,16)
for q in h3.difference(slot3).geoms: put('boxscrew',mv(q),HEADLOW,HEADLOW+.8)
put('boxscrew',mv(h3),HEADLOW+.8,UNDER-.02); put('boxscrew',disc(sc,25.4/SC-.03,12),UNDER-.02,FOOT-.4)
LAT = tris(model['bodies']['detent0']['prisms'][0][0]); eye = Point(*PIV).buffer(61.2/SC,24).difference(Point(*PIV).buffer(3.36,24)); put('latch',LAT.difference(eye.buffer(.001)),*ZL); put('latch',eye,ARM+.05,arm[1][2]-.05)      # the hub reaches from arm to arm: the side view
STUDS = (-477.5,-414.7); put('latch',Point(0,ZB).buffer(STUD,16),(STUDS[0]-MOUTH)/SC-.3,(STUDS[1]-MOUTH)/SC,BX3,o3)      # .3 mm into the latch's tail, with which it is one piece
E3 = at(SHUT,MID); L3 = (SHUT-STUDS[1])/SC; s3 = np.array(at(STUDS[1],MID))-PIV; out['spring'] = dict(at=[f(v) for v in E3],turn=f(math.degrees(th)),long=f(L3),z=f(ZB),r=3.22,wire=.475,turns=2.8,arm=[f(v) for v in s3],ax=[f(v) for v in ax])      # coil: 7.4 mm outside, wire .95, 3.3 mm from turn to turn, as drawn
lean = max(-min(json.load(open(os.path.join(WEB,'engine-data.json')))['D_']),0); rr = lambda p, a: np.array((p[0]*math.cos(a)-p[1]*math.sin(a),p[0]*math.sin(a)+p[1]*math.cos(a))); a4 = math.radians(lean); W4 = [rr(np.array(at(u,n))-PIV,a4)+PIV for u in STUDS for n in (MID-45,MID+45)]; push = (rr(s3,a4)-s3)@ax
across = [(w-at(MOUTH,MID))@side for w in W4]; inside = [abs((w-at(MOUTH,MID))@side) for w in W4 if (w-at(MOUTH,MID))@ax > 0]; edge = lambda n: [rr(np.array(at(STUDS[0],n))-PIV,a4)+PIV,rr(np.array(at(STUDS[1],n))-PIV,a4)+PIV]; m3 = []
for n in (MID-45,MID+45): p0, p1 = [((w-at(MOUTH,MID))@ax,abs((w-at(MOUTH,MID))@side)) for w in edge(n)]; k = -p0[0]/(p1[0]-p0[0]); m3.append(p0[1]+k*(p1[1]-p0[1]))
print('3N: box %.2f high, foot %.2f thick, bore %.2f across, %.2f deep; stud %.2f; the latch tips %.2f degrees, presses the spring %.2f mm of %.2f, and its stud keeps %.2f mm from the bore'%(BOXTOP-ARM,FOOT-ARM,2*BORE,(SHUT-MOUTH)/SC,2*STUD,lean,push,L3,BORE-max(inside+m3)))

# ---- the keys, A/171. Corners read off the ink in sheet pixels; he draws none in the sectors' shaft. A small letter carries the number of its piece: 2t is the key of the drive arm 2E, and the ring 3γ round the levers' shaft
# is the boss of the arm 3G. Swade says so too (p. 34: the levers turn on the boss attached to the support arm, which is keyed to the axis). The first tracing had made it one with the shaft
def mm(x, y): X, Y = (x-CX)/SC, -(y-CY)/SC; return np.array((X*math.cos(T2)-Y*math.sin(T2),X*math.sin(T2)+Y*math.cos(T2)))
def key(corners, axis):      # two inner corners, then two outer ones → how far in, how far out, how wide, at what angle. Set straight on the shaft's middle: his rectangles lean by 1 to 3 degrees
    q = np.array([mm(*v) for v in corners])-axis; e = q.mean(0)/np.linalg.norm(q.mean(0)); r = q@e; return r[:2].mean(), r[2:].mean(), (np.linalg.norm(q[0]-q[1])+np.linalg.norm(q[2]-q[3]))/2, math.degrees(math.atan2(e[1],e[0]))
def bar(k, c, a=None): return Polygon([(x+c[0],y+c[1]) for x, y in rotate(box(k[0],-k[2]/2,k[1],k[2]/2),k[3] if a is None else a,origin=(0,0)).exterior.coords])
body = model['bodies']; low3 = lambda n, i: min(p[1:] for p in body[n]['prisms'] if p[0] == body[n]['prisms'][i][0]); CAR = np.array(body['carry_shaft']['pivot']); W0 = np.zeros(2); one = lambda n: next(p for p in body[n]['prisms'] if len({q[0] for q in body[n]['prisms'] if q[2]-q[1] > 40}) and p[2]-p[1] > 40)
KL = key(((2590.5,5064.2),(2614.8,5116.),(2558.1,5078.8),(2583.6,5132.2)),SUP); KD = key(((2755.8,6189.6),(2819.8,6154.3),(2841.7,6194.),(2778.5,6229.7)),W0); KC = key(((3063.4,4421.8),(3131.,4422.6),(3129.8,4466.3),(3063.,4466.3)),CAR)
def shaft(n, k, c, a, b, single): full = tris(one(n)[0]); out.setdefault('shafts',{})[n] = dict(full=rings(full.simplify(.02)),cut=rings(full.difference(bar(k,c)).simplify(.02)),low=f(one(n)[1]),high=f(one(n)[2]+UP),seat=[f(a),f(b)],single=single)
# the levers' shaft: the arm with its boss, and one long key for all thirty arms, which stand on one another. OURS, that it is one: he draws its end only
boss = next(p for p in body['warning_shaft']['prisms'] if p[2]-p[1] < 40); boss = max((p for p in body['warning_shaft']['prisms'] if p[0] == boss[0]),key=lambda p: p[1]); seat = bar(KL,SUP); put('support',ARM3.difference(seat),*arm[0][1:]); put('support',tris(boss[0]).difference(seat),*boss[1:]); put('support',post,*arm[1][1:])
span = (arm[0][1]-PITCH,boss[2]+UP); shaft('warning_shaft',KL,SUP,*span,0); put('leverkey',seat,*span)
# the wheels' shaft: the wheels turn between the arms, so here every arm has its own key, as high as its ring
ring = next(p for p in body['drive_l']['prisms'] if .5 < p[2]-p[1] < 40 and tris(p[0]).contains(Point(14.9,0))); limbs = next(p for p in body['drive_l']['prisms'] if p[0] != ring[0] and p[2]-p[1] < 40); zd = low3('drive_l',body['drive_l']['prisms'].index(ring)); seat = bar(KD,W0)
shaft('drive_l',KD,W0,*zd,1); put('drivearm',tris(limbs[0]),*zd); put('drivearm',tris(ring[0]).difference(seat),*zd); put('drivekey',seat,*zd)
# the carry shaft: the drawing shows the shaft with its topmost arm, C30, marked. From the corners of that arm's head comes how far the shaft stands from the place our shapes are stored in
HEAD3 = np.array(tris(body['arm0']['prisms'][1][0]).exterior.coords[:-1])-CAR; drawn = np.array([mm(*v)-CAR for v in ((3563.,4465.3),(3530.2,4542.2),(3517.8,4663.6),(3534.2,4699.1),(3558.2,4670.2))]); way = lambda a: (a+180)%360-180
def miss(a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); g = HEAD3@np.array(((c,s),(-s,c))); return math.sqrt(np.mean([np.min(np.hypot(*(g-q).T))**2 for q in drawn]))
stand = min(np.arange(0,360,.1),key=miss); assert miss(stand) < .3; KC = (*KC[:3],way(KC[3]-(stand-45)))      # the arms stand 22.5 degrees apart, with one gap of 45: the thirtieth is 45 degrees round from the first
seat = bar(KC,CAR); first = [p for p in body['arm0']['prisms']]; hub3 = next(p for p in first if p[2]-p[1] > 20)
limb = math.degrees(math.atan2(*(np.array(tris(first[0][0]).centroid.coords[0])-CAR)[::-1])); span = (hub3[1]-PITCH,hub3[2]+UP); shaft('carry_shaft',KC,CAR,*span,0); put('carrykey',seat,*span); put('armring',tris(hub3[0]).difference(seat),*hub3[1:]); outer = Polygon(tris(hub3[0]).exterior)
for p in first:
    if p is not hub3: put('carryarm',tris(p[0]).difference(outer.buffer(-.05)),*p[1:])
for n, k, r in (('levers',KL,12.68),('wheels',KD,12.77),('carry',KC,11.51)): print('key of the %s: %.2f wide, %.2f deep, %.2f of it in the shaft, at %.1f degrees'%(n,k[2],k[1]-k[0],r-k[0],k[3]))
print('the first carry arm stands at %.1f degrees, the key at %.1f; the drawn and the stored arm agree to %.2f mm'%(limb,KC[3],miss(stand)))
json.dump(dict(shafts=out['shafts'],leverkey=out['leverkey'],drivearm=out['drivearm'],drivekey=out['drivekey'],carrykey=out['carrykey'],armring=out['armring'],carryarm=out['carryarm'],rail=out['rail'],railscrews=out['railscrews'],yoke=out['yoke'],zeroscrews=out['zeroscrews'],bar=out['bar'],lock=out['lock'],support=out['support'],latchbox=out['latchbox'],boxscrew=out['boxscrew'],latch=out['latch'],spring=out['spring'],collar=COLLAR,seg=dict(even=links['second']['turns']['arm']['z']+3.8,odd=links['turns']['arm']['z']+3.8)),open(os.path.join(WEB,'hold.json'),'w',encoding='utf8'),separators=(',',':'))
print('written',os.path.getsize(os.path.join(WEB,'hold.json')),'bytes')
