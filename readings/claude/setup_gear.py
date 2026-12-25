"""What a person uses to set the starting numbers (t-156): release lever 2J on shaft 2F, and the two lifting handles 5E5, 5E6.
A/168 top right (side view, turned a quarter), A/159 (plan, red), A/163 (handles, bracket G, horns of bar 24E), A/177 (depth of the handles). A/168: up = the sheet's right, along the engine = the sheet's down.
python -X utf8 setup_gear.py      writes web/setup.json. Page millimetres unless said"""
import json, os, numpy as np
from shapely.geometry import Polygon, Point, LineString
from shapely.affinity import rotate, translate
from shapely.ops import unary_union as U
H = os.path.dirname(os.path.abspath(__file__)); WEB = os.path.join(H,'../../site'); PX = 11.59055; J = lambda n: json.load(open(os.path.join(WEB,n+'.json'),encoding='utf8'))
K, F, D = J('links'), J('frame'), J('drive'); AT = K['at']; FACE = 305.5; Z0 = AT[2]+D['cams']['9']['z'][0]-9438/PX      # A/168's height scale hung on the lower face of cam 9A
side = lambda L: [(FACE+(y-1500)/PX,Z0+x/PX) for x, y in L]; zz = lambda x: Z0+x/PX; yy = lambda s: 8.-(s-4596)/PX      # y from A/159
plate = min(p['span'][0] for p in F['parts'] if p['name'] == 'Cam stack, middle plate'); print('middle plate: model %.1f, A/168 %.1f'%(plate,zz(10910)))
PV = side([(10710.5,1761.5)])[0]; print('lever shaft at x %.1f z %.1f; A/159 gives x %.1f; A/163 z %.1f'%(*PV,400.99-(6510.5-5683)/PX,plate-(2975-2941.5)/1.787))
def rings(g, t=.01): g = g.simplify(t); return [[[[round(a,3),round(b,3)] for a, b in list(r.coords)[:-1]] for r in (p.exterior,*p.interiors)] for p in getattr(g,'geoms',[g])]
P = lambda L: Polygon(side(L)).buffer(0); disc = lambda r, c=PV, n=64: Point(*c).buffer(r,n//4); parts = []
def part(name, note, mat, mv, g, s0, s1, src='A/168 and A/159'): parts.append(dict(name=name,note=note,mat=mat,mv=mv,p=rings(g),y=sorted([round(yy(s0),2),round(yy(s1),2)]),src=src))
RL = 'Babbage: “Handle for shifting arms in order to set in the Differences at the commencement or reduce every figure to zero at the end.”'; rs, rh = 75/PX, 112/PX
part('Release lever',RL,'steel','lever',disc(rs),4292,6900); part('Release lever',RL,'steel','lever',disc(rh).difference(disc(rs)),4416,5197); part('Release lever',RL,'steel','lever',disc(rh).difference(disc(rs)),5978,6333); part('Release lever',RL,'steel','lever',disc(rh).difference(disc(rs)),6441,6850)
end = side([(11390,2023)])[0]; bar = U([P([(10780,1765),(10822,1745),(11405,1983),(11390,2023),(11375,2063),(10787,1848),(10765,1800)]),disc(41/PX,end)]).difference(disc(rs)); part('Release lever',RL,'steel','lever',bar.difference(disc(rh)),6620,6692)
cam = P([(10780,1770),(10820,1748),(10893,1790),(10905,1773),(10930,1758),(10960,1753),(10988,1762),(10988,1800),(10958,1820),(10985,1852),(10970,1872),(10932,1886),(10940,1920),(10913,1950),(10885,1930),(10866,1897),(10862,1865),(10788,1846)]).difference(disc(rh)); part('Notched piece of the release lever','Two notches. The spring drops into one or the other and holds the lever there.','brass','lever',cam,6235,6317)
# the two arms with their tips, each between the jaws of one sleeve. The tip of 2D1 is drawn a hair into its sleeve: cut to clear it
tip5 = [(10643,1885),(10605,2330),(10593,2400),(10595,2409),(10658,2409),(10665,2395),(10670,2340),(10747,1890)]; tip6 = [(10643,1885),(10605,2330),(10581,2455),(10581,2505),(10645,2505),(10657,2485),(10670,2345),(10747,1890)]
for t, a, b in ((tip5,4562,4648),(tip6,4988,5072)): part('Release lever',RL,'steel','lever',U([P(t),P([(10643,1890),(10747,1890),(10740,1800),(10680,1800)])]).difference(disc(rh)),a,b)
ear = U([disc(145/PX),P([(10565.5,1600),(10855,1600),(10855,1761),(10565.5,1761)])]).difference(disc(rs+.1)); BR = 'It is bolted to the right front upright and carries the shaft of the release lever.'
part('Bracket of the release lever, 2G',BR,'iron','fixed',P([(10565,1500),(11005,1500),(11005,1608),(10565,1608)]),4313,6615); [part('Bracket of the release lever, 2G',BR,'iron','fixed',ear.difference(P([(10500,1400),(11100,1400),(11100,1608),(10500,1608)])),a,b) for a, b in ((4313,4413),(6337,6437))]
hang = side([(11070,1535)])[0]; blade = LineString(side([(11070,1537),(11050,1590),(11000,1790),(10963,1819)])).buffer(.28); part('Spring of the release lever, 3W','It presses into the notches.','steel','spring',blade,6240,6312); part('Foot of the spring','','steel','fixed',P([(11066,1500.5),(11218,1500.5),(11218,1530),(11075,1532)]),6240,6312); part('Screw of the spring','','steel','fixed',P([(11100,1530.5),(11168,1530.5),(11168,1558),(11100,1558)]),6242,6310)
# ---- the two sleeves (sheet's own way round, about the shaft): each arm can slide up on its shaft, and a peg on the follower below keeps it turning. Heights in the cam stack's frame
off = lambda c, L: [((x-c[0])/PX,(y-c[1])/PX) for x, y in L]; h = lambda x: round(zz(x)-AT[2],3); O = (0,0); SL = {}
def circ(c, r, at): return Point((at[0]-c[0])/PX,(at[1]-c[1])/PX).buffer(r/PX,16)
C5, C6 = (6510.5,4597.), (6620.,5026.5); E5, E6 = (5878,4663), (5990,5090); rb = 11.043
for key, L, c, e, j1, jaw, jz, a2, eye in (('odd',K['lifts']['sz'],C5,E5,[(5955,4598),(6340,4524),(6510,4597),(6355,4710),(5970,4716),(5878,4663)],[(6247,4560),(6250,4686),(6285,4675),(6350,4700),(6350,4515),(6290,4550)],((10545,10595),(10670,10720)),(10360,10485),105),
        ('even',K['second']['lifts']['sz'],C6,E6,[(6065,5021),(6440,4957),(6620,5026),(6460,5130),(6080,5140),(5990,5090)],[(6358,5000),(6360,5110),(6400,5098),(6462,5125),(6462,4945),(6400,4990)],((10533,10580),(10685,10735)),(10522,10648),102)):
    ringr = Point(O).buffer(16.3,24); bore = Point(O).buffer(rb+.1,24); arm = U([Polygon(r[0],r[1:]).buffer(0) for r in [L['arm']]]).difference(bore); a1 = U([Polygon(off(c,j1)).buffer(0),circ(c,eye,e),ringr]).difference(U([bore,circ(c,52+1.2,e)])); lug = U([Polygon(off(c,jaw)).buffer(0)]).difference(Point(O).buffer(16.2,24))
    # his tip, cut to the bar's width: it must drop into the bar's slot
    sl = [[rings(ringr.difference(bore)),h(10157),h(10750)],[rings(a1.difference(ringr)),h(10165),h(10290)],[rings(arm.difference(ringr)),h(a2[0]),h(a2[1])]]+[[rings(lug),h(a),h(b)] for a, b in jz]
    solid = Point(O).buffer(rb,24); low = [[rings(ringr.difference(solid)),h(9203),h(10150)],[rings(solid.difference(Point(O).buffer(7.85,24))),1.,h(10907)]]; peg = circ(c,51,e)
    if key == 'odd': low += [[rings(U([circ(c,127,e),Point(O).buffer(105/PX)]).convex_hull.difference(ringr)),h(9878),h(10002)],[rings(circ(c,102,e)),h(10002),h(10135)],[rings(peg),h(10135),h(10465)]]
    else: low += [[rings(peg),h(10140),h(10465)]]
    SL[key] = dict(peg=[round((e[i]-c[i])/PX,3) for i in (0,1)],sleeve=sl,low=low,under=round(zz(a2[0]),3),over=round(zz(a2[1]),3),tip=rings(Polygon(side(tip5 if key == 'odd' else tip6)))[0][0],jaws=[[round(FACE+(2340-1500 if key == 'odd' else 2442-1500)/PX,3),round(FACE+(2412-1500 if key == 'odd' else 2512-1500)/PX,3),round(zz(a),3),round(zz(b),3)] for a, b in jz],arm=rings(arm))
# is his peg's eye on follower 6H (another outline, another day) where this peg stands?
f = D['followers']['11']; a = [p for p in f['parts'] if p['kind'] == 'arm'][0]['p']; q = np.array(a)-f['pivot']; far = q[np.hypot(*q.T) > 55]; print('6H: end of the lug %.1f mm from its shaft; A/159 pin %.1f + ring 11.4 = %.1f'%(np.hypot(*far.T).max() if len(far) else 0,np.hypot(*SL['even']['peg']),np.hypot(*SL['even']['peg'])+11.4))
# ---- the horns on bar 24E, which hold the higher arm (A/163, 1.787 px a millimetre): outline along the bar and up from its top
T = K['second']['lifts']['sz']; g0, g1 = max(v[0] for v in T['tops'][0][0]), min(v[0] for v in T['tops'][1][0]); e1 = max(v[0] for v in T['tops'][1][0]); S = 1.787; up = (3006-2979.5)/S
arc = lambda x0, x1, n=10: [(x0+(x1-x0)*(1-np.cos(t)),up*(1-np.sin(t))) for t in np.linspace(0,np.pi/2,n)]
HORN = [[[round(x,3),round(y,3)] for x, y in L] for L in ([(g0,0),(g0,up)]+arc(g0-12/S,g0-40/S),[(g1,0),(g1,up)]+arc(g1+11/S,e1))]
# ---- the lifting handles, about the rocker's pin (A/163, the sheet's tilt of 1.2 degrees taken out); depth from A/177
hc = (5163.5,3308); hp = lambda L: Polygon([((x-hc[0])/S,(hc[1]-y)/S) for x, y in L]); rg = T['rg']
hand = rotate(U([hp([(5140,3292.5),(4913,3293.8),(4912.5,3303),(4913,3312.7),(5140,3322)]),Point((4912.5-hc[0])/S,(hc[1]-3303)/S).buffer(9.5/S)]),-1.2,origin=(0,0)); front = lambda s: round(118.688+(s-5972)/PX,2)
HN = 'It lifts every second pair of toothed sectors clear of the figure wheels, so a person can turn the wheels by hand. It moves a little by itself while the engine runs.'
hub = Point(O).buffer(28/S,24); hd = [[rings(hub.difference(Point(O).buffer(rg))),front(6325),front(6715)],[rings(Point(O).buffer(24/S,24).difference(Point(O).buffer(rg))),front(6715),front(6755)],[rings(Point(O).buffer(20/S,24).difference(Point(O).buffer(rg))),front(6281),front(6325)],[rings(hand.difference(hub)),front(6590),front(6682)],[rings(Point(O).buffer(rg,24)),144.65,front(6770)]]
json.dump(dict(pivot=[round(v,3) for v in PV],hang=[round(v,3) for v in hang],cam=rings(cam)[0][0],blade=rings(blade)[0][0],plate=round(plate,3),top=round(zz(10750),3),bartop=T['top'],horn=HORN,hornup=round(up,3),parts=parts,sleeves=SL,handle=hd,handleNote=HN),open(os.path.join(WEB,'setup.json'),'w',encoding='utf8'),separators=(',',':'),ensure_ascii=False)
print('arms: 5J2 under %.1f, bar 23E top %.1f, needs %.1f; 6K2 under %.1f, horns top %.1f, needs %.1f; room above the sleeves %.1f'%(SL['odd']['under'],T['top'],T['top']-SL['odd']['under'],SL['even']['under'],T['top']+up,T['top']+up-SL['even']['under'],plate-zz(10750)))
