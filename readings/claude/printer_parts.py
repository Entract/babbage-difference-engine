"""The way from the results wheels to the print wheels, as solids: web/printer.json (t-147). All mm.
Plan parts (sector, sideways racks, their guide) are in sheet coordinates about the results sectors' shaft: x right, y to the front. End-view parts (pinions, tall racks, print wheels) are in (y, z): y to the front, z up.
Read from A/176 (plan), A/174 (heights and the lanes of the tall racks), A/172 (end view); see printer.md for what is ours."""
import json, os, numpy as np, shapely
from shapely.geometry import Polygon, Point, box
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,'../../site')
P0=7.989; p=4.949; TRIM=.12                                  # one digit; the small teeth (57.28 px on A/172); shared by each pair of teeth as clearance, ours, as in the engine
pol=lambda r,a: (r*np.cos(np.radians(a)),r*np.sin(np.radians(a)))
def tooth(pitch,h0,h1):                                      # half widths from root to tip: tooth and gap are equal on the ink (printer_teeth.py)
    c=TRIM/4; w=((.2475,0),(.246,.6),(.215,.84),(.165,1.)); e=[(k*pitch-c,h0+f*(h1-h0)) for k,f in w]; return [(-u,v) for u,v in e]+e[::-1]
def gear(N,pitch,root,tip,at=None):                          # teeth set round a rim. at: directions of the teeth, degrees
    Rp=N*pitch/2/np.pi; at=np.arange(N)*360/N if at is None else at; out=[]
    for a in at:
        q=[]
        for t,r in [(-.2475*pitch+TRIM/4,root-1.5)]+tooth(pitch,root,tip)+[(.2475*pitch-TRIM/4,root-1.5)]: q.append(pol(r,a+np.degrees(t/Rp)))
        out.append(Polygon(q))
    return shapely.union_all(out)
def rack(pitch,root,tip,us):                                 # teeth pointing to +v, standing on v = root; tip > root
    return shapely.union_all([Polygon([(u+t,v) for t,v in [(-.2475*pitch+TRIM/4,root-.6)]+tooth(pitch,root,tip)+[(.2475*pitch-TRIM/4,root-.6)]]) for u in us])
def arc(r,a,b,n=60): return [pol(r,t) for t in np.linspace(a,b,n)]
def sec(r0,r1,a,b): return Polygon(arc(r1,a,b)+arc(r0,b,a))
swap=lambda g,f: shapely.transform(g,lambda v: np.c_[f(v[:,0],v[:,1])])
rings=lambda g: [[[round(float(a),4),round(float(b),4)] for a,b in r.coords[:-1]] for q in (g.geoms if hasattr(g,'geoms') else [g]) for r in [shapely.geometry.polygon.orient(q).exterior,*q.interiors]]
def polys(g): return [rings(q) for q in (g.geoms if hasattr(g,'geoms') else [g])]
O={}
# ---- plan, A/176. crop coordinates used while reading: w1 (rack and guide), w2 (sector)
X=lambda x: (1902+1.3738*x-3203.5)/11.565; Y=lambda y: (3937.7+1.3738*y-5174.4)/11.565; q2=lambda x,y: ((x-668.6)/11.565,(y-836.4)/11.565)
TIP,ROOT=53.0,47.2                                           # sector rim
O['sector']=dict(root=ROOT,tip=TIP,left=[168.75+9*i for i in range(13)],right=[-37.5+9*i for i in range(12)])      # directions on the sheet, clockwise; the engine's fit sets the exact phase
FT=Polygon([q2(*v) for v in ((735,1090),(785,1315),(838,1318),(812,1240),(850,1222),(885,1300),(930,1300),(860,1000))])      # the slotted tab
def sector(ph,part='all'):
    g=gear(40,P0*50.86*2*np.pi/40/P0,ROOT,TIP,[a+ph for a in O['sector']['left']+O['sector']['right']]).union(sec(20,ROOT+.05,166.5+ph,360+64+ph)); g=g.union(Point(0,0).buffer(21.6,64)); f=FT; g=dict(all=g.union(f),body=g,tab=f.difference(g.buffer(-.02)))[part]; return g.difference(Point(0,0).buffer(17.1,64))
O['lug']=[q2(*v) for v in ((1015,464),(1053,504),(1010,567),(973,523))]
O['stop']=[q2(*v) for v in ((728,1372),(884,1303),(942,1425),(728,1525),(700,1465),(735,1458))]
O['finger']=None; FINGER=Polygon([(12.5,34.9),(15.65,33.3),(18.9,40.2),(14.9,41.9)]).buffer(-.35,join_style=2).union(Polygon([(14.9,40.9),(17.6,39.7),(18.4,41.6),(15.7,42.8)]))      # the stop's finger, which stands in the sector's slot while the sector is lifted; .35 mm clearance is ours
# the sideways rack: bar with teeth to the sector, and a plate at another height with the small teeth and the lock's notches
D=json.load(open(os.path.join(W,'engine-data.json')))['shapes']; T=shapely.affinity.translate(shapely.union_all([Polygon(q) for q in D['teeth']]).buffer(0),88.7483,-49.7014)      # the results wheel at nought
fit=[(sector(f).intersection(T).area,abs(f),f) for f in np.arange(-4.5,4.5,.05)]; ok=[f for a,_,f in fit if a < .02]; ph=float(np.mean(ok)) if ok else min(fit)[2]; print('sector turned by',round(ph,2),'to mesh; play',round(max(ok)-min(ok),2) if ok else min(fit))
# The whole group round this shaft goes with the sector: tab, lug, stop and finger, as far as the sector itself went when the columns took two degrees each (t-142). OURS
GO=ph+.5; about=lambda g: shapely.affinity.rotate(g,GO,origin=(0,0)); O['lug'],O['stop']=[[list(q) for q in about(Polygon(O[k])).exterior.coords[:-1]] for k in ('lug','stop')]; O['finger']=polys(about(FINGER)); FT=about(FT)
O['sector']['phase']=ph; O['sector']['polys']=polys(sector(ph)); O['sector']['body']=polys(sector(ph,'body')); O['sector']['tab']=polys(sector(ph,'tab'))      # the slotted tab is a thin layer at the top, as in the engine's other sectors: at full depth it would run into the finger below
gaps=[168.75+ph-4.5+9*i for i in range(3)]; y0=min((-np.radians(g-180)*50.86 for g in gaps),key=lambda v: abs(v-Y(1020))); print('front tooth of the rack at',round(y0,2),'drawn at',round(Y(1020),2))
barx=(X(397),-54.4); bar=box(barx[0],Y(170),barx[1],Y(1037)).union(swap(rack(P0,-54.4,-48.7,[0]*0 or [y0-P0*i for i in range(13)]),lambda u,v:(v,u)))
notch=[Y(996)-P0*i for i in range(10)]
def plate(a,b):                                              # a, b: rear and front ends
    g=box(X(131),a,X(397)+.01,b)
    for n in notch: g=g.difference(Polygon([(X(131)-.1,n-P0/2+.05),(X(176),n),(X(131)-.1,n+P0/2-.05)]))
    return g
PIN=dict(units=61.35+27.05-49.70,tens=61.35-27.05-49.70)      # the spindles' y about the sector shaft: middle from A/176 and A/172, 54.1 apart (A/172)
small=lambda y: [y-p*i+p*2 for i in range(20)]                 # small teeth from two teeth in front of the pinion to 9 digits behind it
O['bar']=polys(bar); O['plate']={k:polys(plate(*{'units':(Y(320),Y(1337)),'tens':(Y(45),Y(1067))}[k])) for k in PIN}
SCREWS=[(x,y) for x in (-60.3,-29.) for y in (-78.5,79.7)]      # the casting P stands on the results column's lower bearing plate with a broad foot and four slotted screws: A/161, A/174 (14.1 thick), A/176
guide=Polygon([(X(a),Y(b)) for a,b in ((397,308),(865,308),(865,390),(650,390),(650,1413),(875,1413),(875,1497),(397,1497))]).difference(Point(0,0).buffer(56.5,90)); O['guide']=dict(tongue=polys(guide.intersection(box(-70,-200,X(570),200))),body=polys(guide.intersection(box(X(570),-200,50,200))),foot=polys(box(-73.8,-91.6,-15.4,92.1).difference(Point(0,0).buffer(23.5,48)).difference(shapely.union_all([Point(p).buffer(4.2,24) for p in SCREWS]))),screws=[list(p) for p in SCREWS])
# heights about the bottom of a digit's own wheel (A/174, y1 crop: .16334 mm a px)
z=lambda y: 20.583-(y-835)*.16334
O['z']=dict(sector=[7.85,21.69],bar=[z(980),z(905)],pinion=dict(units=z(906),tens=z(848.5)-25.4),plate=dict(units=[z(906)-14.77-5.4,z(906)-14.77],tens=[z(848.5)-25.4+14.77,z(848.5)-25.4+14.77+5.4]),tab=[18.17,21.42],finger=[18.28,21.3],block=[-5.3,32.7],lug=[21.42-3.25-3,21.42],tongue=[z(890),z(860)])
O['x']=dict(teeth=[X(187),X(260)],units=-412.2,lane=95.7/30,bearing=[-78.6,-71.7],far=-529.); O['spin']=PIN; O['block']=[-27.,50.]      # the bearing blocks P, one for each pair of spindles, between the racks' plates (A/176, A/174)
# ---- end view, (y, z)
O['small']={k:dict(polys=polys(swap(rack(p,-14.77,-11.5,small(0)),(lambda u,v:(u,v)) if k == 'units' else (lambda u,v:(u,-v))))) for k in PIN}
pin=gear(16,p,11.06,14.0).union(Point(0,0).buffer(11.2,48)); O['pinion']=polys(shapely.affinity.rotate(pin,11.25+90-90,origin=(0,0)))      # turned so a gap faces each rack
mid=61.35-49.70; O['mid']=mid; V=lambda y: -41.8-(2047.4+y-1381.7)/11.574; U=lambda x: (5664.6+x-5905)/11.574+mid; O['level']=-50.8
O['wheel']=dict(y=(7368.9-5905)/11.574+mid,z=V(1561.5),shaft=8.0,thick=2.95)
Z=O['wheel']['z']; Yw=O['wheel']['y']
R0,R1=94.87,98.07
rear=[180-360/122*(i-2) for i in range(0,20)]; low=[270-360/122*(i-2) for i in range(0,20)]      # plane angles, up is plus: teeth behind and above, below and behind
wheel=gear(122,p,R0,R1,rear+low)
for a in ((min(rear)-1.2,max(rear)+1.2),(min(low)-1.2,max(low)+1.2)): wheel=wheel.union(sec(70,R0+.05,*a))
wheel=wheel.union(Point(0,0).buffer(84.1,128))
STEP=float(np.degrees(P0/(122*p/2/np.pi))); O['wheel']['step']=STEP      # what his teeth turn the wheel by for one figure. On the ink his types and notches stand 4.787 apart, a third of a millimetre too far at a nine: the locks would fight each other. Set to the teeth: OURS (t-148)
for i in range(10):
    a=-STEP*i; wheel=wheel.union(Polygon([pol(83,a-1.57),pol(84.1,a-1.57),pol(86.2,a-.85),pol(86.2,a+.85),pol(84.1,a+1.57),pol(83,a+1.57)]))      # the type
top=77.28; notches=sec(80,86.2,top-STEP*9.6-.2,top+2.4)      # 77.6 on the ink; set to where the lock's blade comes down (printer_cams.py)
wheel=wheel.union(notches)
for i in range(10): a=top-STEP*i; wheel=wheel.difference(Polygon([pol(82.6,a),pol(87,a-2.9),pol(87,a+2.9)]))
for a in (20,90,160,-20,-160,-90): wheel=wheel.difference(Point(pol(52,a)).buffer(15,32))      # lightening holes: ours, nothing is drawn there
O['wheel']['polys']=polys(wheel.difference(Point(0,0).buffer(8.05,48)))
# the tall rack: thin body, a wider strip with teeth at the pinion, teeth to the print wheel below. One for each digit, only the strip's place differs
root=(5664.6+563-5905)/11.574+mid; tip=(5664.6+600-5905)/11.574+mid; wtip=Yw-95.4; dz=[Z+p*(i-1.5) for i in range(20)]
def edge(g):                                                 # the notches for the lock along the rear edge, A/172: ten, one for each figure
    for i in range(10): c=-308.8+74.27+P0*i; g=g.difference(Polygon([(U(145)-.1,c-P0/2),(7.35,c),(U(145)-.1,c+P0/2)]))
    return g
body=box(mid-9.2,V(1700),mid+9.2,V(1700)+1e-3); O['tall']=dict(lower=polys(edge(box(U(145),V(1750),wtip-3.2+.02,V(536))).union(swap(rack(p,wtip-3.2,wtip,dz),lambda u,v:(v,u))).difference(box(U(343),V(1660),U(421),V(635)))),bar=[U(343)+.1,V(1640),U(421)-.1,V(1495)],strip=polys(swap(rack(p,12.28,15.55,small(0)),lambda u,v:(v,-u)).union(box(9.2,-2.6*p,12.3,17.8*p))),depth=9.2,foot=V(560),top=0.)
O['z']['plates']=[round(v,3) for v in json.load(open(os.path.join(W,'frame.json'),encoding='utf8'))['face']]      # between these two the engine's bearing plates leave room
json.dump(O,open(os.path.join(W,'printer.json'),'w'),separators=(',',':')); O['_']=0
for k in ('z','x','spin','mid','wheel'): print(k,{a:b for a,b in O[k].items() if a!='polys'} if isinstance(O[k],dict) else O[k])
print('wheel tip clearance to tall rack root',round(Yw-98.07-(wtip-3.2),2),'pieces of wheel',len(O['wheel']['polys']),'tall lower',len(O['tall']['lower']),'root/tip off the ink',round(root,2),round(tip,2),'used',round(wtip-3.2,2),round(wtip,2))
