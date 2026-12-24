"""The ratchet in the crank's drive: wheel 1D, pawl 2E, case 8C, cover, screws, arm 8B. Read from A/159 (end view and section, full size) and A/163 (arm).
Millimetres about the crank's axis: first number to the back, second up; x along the crank as in turns.js. A/159's end view looks from the engine towards the handle, cover off, so its right is the front.
python -X utf8 ratchet.py [look folder]      writes web/ratchet.json"""
import json, os, sys, numpy as np
from shapely.geometry import Polygon, Point, LineString, box
from shapely.affinity import rotate
from shapely.ops import unary_union as U
H = os.path.dirname(os.path.abspath(__file__)); WEB = os.path.join(H,'../../site'); S = 294.4/25.4; CX, CY = 8957.,7256.; N = 28
q = lambda x, y: ((CX-x)/S,(CY-y)/S); X = lambda v: 203.7+(v-10045)/S      # section: his case starts where our drum did (A/163)
disc = lambda r, c=(0,0), n=96: Point(*c).buffer(r,n//4); pg = lambda L: Polygon([q(*p) for p in L])
# one tooth, read twice (two neighbours on the left of the wheel), as radius and angle; then 28 of them
def tooth(L): return [(np.hypot(CX-x,CY-y)/S,np.degrees(np.arctan2(CY-y,CX-x))) for x, y in L]
T1, T2 = tooth([(8338,7159),(8382,7157),(8378,7201),(8331,7265)]), tooth([(8333,7302),(8374,7288),(8376,7326),(8347,7398)]); P = 360/N
print('pitch between the two %.2f, 360/28 = %.2f degrees'%(np.mean([a[1]-b[1] for a, b in zip(T1,T2)]),P)); one = [((a[0]+b[0])/2,(a[1]+b[1]+P)/2) for a, b in zip(T1,T2)]
pts = [(r*np.cos(np.radians(a-k*P)),r*np.sin(np.radians(a-k*P))) for k in range(N) for r, a in one]; crown = Polygon(pts); assert crown.is_valid
piv = q(8267,7526); boss = disc(92/S,piv); hole = disc(42/S,piv)
pawl = U([pg([(8234,7007),(8419,7033),(8408,7056),(8338,7113),(8331,7155),(8322,7206),(8318,7257),(8319,7309),(8325,7360),(8334,7415),(8347,7466),(8358,7505),(8267,7560),(8199,7464),(8269,7012)]),boss]).buffer(0)
foot = pg([(8234,7007),(8269,7012),(8243,7180),(8238,7170),(8238,7150),(8230,7139),(8215,7133)]); leaf = [q(8240,7168),q(8160,7447)]
SC = [q(8807,6502),q(9691,7508),q(8366,7760)]; R = 76.3; room = disc(71.8)
# inside the case: round, less a boss for each screw and the solid corner behind the pawl, whose pocket takes the thrust
corner = pg([(8376,7550),(8446,7738),(8449,7770),(8390,7850),(8255,7830),(8060,7600),(8150,7450),(8172,7560),(8240,7630),(8356,7550)])
gap = room.difference(U([disc(7.,c) for c in SC]+[corner])).union(disc(92/S+.12,piv).intersection(room)); gap = max(getattr(gap,'geoms',[gap]),key=lambda g: g.area)
def rings(g, t=.015): return [[[[round(a,3),round(b,3)] for a, b in list(r.coords)[:-1]] for r in (p.exterior,*p.interiors)] for p in getattr(g.simplify(t),'geoms',[g.simplify(t)])]
parts = []
def part(name, note, mat, mv, g, a, b, src='A/159'): parts.append(dict(name=name,note=note,mat=mat,mv=mv,p=rings(g),x=[round(min(a,b),2),round(max(a,b),2)],src=src))
wn, cn = 'Fixed to the crank’s shaft. The pawl pushes it round by one tooth.', 'It turns with the handle and carries the pawl inside.'
hub = disc(27.45); shaft = disc(19.4); key = pg([(8700,7210),(8761,7210),(8761,7305),(8700,7305)])
part('Ratchet wheel',wn,'steel','shaft',crown.difference(U([shaft,key])),X(10100.5),X(10235)); part('Ratchet wheel',wn,'steel','shaft',hub.difference(U([shaft,key])),X(10235),X(10975)); part('Ratchet wheel',wn,'steel','shaft',hub.difference(U([shaft,key])),X(10008)+4,X(10100.5))
part('Shaft of the crank','','steel','shaft',shaft.difference(key),202.9,X(10975)); part('Key of the ratchet wheel','It locks the wheel to the shaft.','steel','shaft',key,X(10008)+4,X(10975))
bore = disc(27.6); scr = [disc(3.65,c) for c in SC]; pin = disc(41/S,piv)
part('Case of the ratchet',cn,'iron','case',disc(R).difference(U([disc(74.3)])),X(10045),X(10100)); part('Case of the ratchet',cn,'iron','case',disc(R).difference(U([gap,*scr])),X(10100),X(10235))
for a, b, r in ((10235,10288,R),(10288,10305,75.6),(10305,10322,74.2),(10322,10343,71.9)): part('Case of the ratchet',cn,'iron','case',disc(r).difference(U([bore,*scr] if b < 10343 else [bore])),X(a),X(b))
part('Case of the ratchet',cn,'iron','case',disc(34).difference(bore),X(10343),X(10975)); lug = U([disc(41.6),pg([(8773,7650),(9143,7650),(9106,8012),(9158,8090),(8959,8175),(8757,8090),(8809,8012)]),disc(19,q(8959,8175))]); tap = q(8959,8175)
part('Case of the ratchet',cn,'iron','case',lug.difference(U([bore,disc(5.95,tap)])),X(10570),X(10790))
part('Cover of the ratchet','It closes the case. Three screws hold it.','brass','cover',disc(74.2).difference(U([bore,*[disc(5.6,c) for c in SC]])),X(10045),X(10100))
for c in SC: part('Screw of the cover','','steel','cover',disc(5.45,c),X(10047),X(10075)); part('Screw of the cover','','steel','cover',disc(3.6,c),X(10075),X(10322))
part('Pawl','The spring holds it against the wheel. Turn the handle forward and its end pushes a tooth. Turn it back and it clicks from tooth to tooth, and the engine stays where it is.','copper','pawl',pawl.difference(hole.buffer(.05)),X(10102),X(10233.5)); part('Foot of the spring','A leaf spring, fixed to the pawl, presses on the wall of the case.','steel','pawl',foot,X(10110),X(10225)); part('Pin of the pawl','','steel','case',pin,X(10100.5),X(10235))
arm = U([disc(43),box(-22,-268.5,22,0)]).difference(disc(34.1)); part('Arm of the crank','An eye at its top fits over the hub of the case. One sunk screw holds it.','iron','case',arm.difference(disc(9.8,tap)),X(10903),283.9,'A/163'); part('Arm of the crank','','iron','case',arm.difference(disc(6,tap)),X(10790)+.05,X(10903),'A/163')
part('Screw of the arm','','steel','case',disc(9.65,tap),X(10903),X(10976)); part('Screw of the arm','','steel','case',disc(5.9,tap),X(10600),X(10903))
o = dict(teeth=N,wheel=rings(crown),pawl=rings(U([pawl,foot.buffer(.01)])),pivot=[round(v,3) for v in piv],case=rings(gap),leaf=[[round(v,3) for v in p] for p in leaf],leafx=[round(X(10110),2),round(X(10225),2)],parts=parts)
if 'dry' not in sys.argv: json.dump(o,open(os.path.join(WEB,'ratchet.json'),'w',encoding='utf8'),separators=(',',':'),ensure_ascii=False)
print(len(parts),'parts; teeth %.2f high, on radius %.2f; pawl meets the wheel by %.2f mm2; pawl and case share %.2f mm2'%(one[0][0]-one[1][0],one[0][0],crown.intersection(pawl).area,pawl.difference(gap).area))
if len(sys.argv) > 1 and sys.argv[1] != 'dry':
    from PIL import Image, ImageDraw; from scipy.ndimage import distance_transform_edt, gaussian_filter; Image.MAX_IMAGE_PIXELS = None
    B = (8050,6350,9860,8430); im = Image.open(os.path.join(H,'../../drawings/a159-cams-driving-calculating-axes.jpg')).crop(B); g = np.asarray(im.convert('L'),float); ink = gaussian_filter(g,20)-gaussian_filter(g,1) > 9; far = distance_transform_edt(~ink); back = lambda p: (CX-p[0]*S-B[0],CY-p[1]*S-B[1])
    d = ImageDraw.Draw(im)
    for n, gm, col in (('wheel',crown,(220,0,0)),('pawl',pawl,(0,90,230)),('inside of the case',gap,(0,140,60)),('foot of the spring',foot,(200,0,160)),('lug',lug,(230,130,0))):
        L = gm.exterior; v = [far[int(np.clip(y,0,far.shape[0]-1)),int(np.clip(x,0,far.shape[1]-1))]/S for x, y in (back(L.interpolate(t).coords[0]) for t in np.arange(0,L.length,.5))]; print(f'  {n}: from the ink, median {np.median(v):.2f}, 95% {np.percentile(v,95):.2f} mm'); d.line([back(p) for p in L.coords],fill=col,width=3)
    im.save(sys.argv[1]+'/ratchet.png')
