"""The printer's cam shaft and what its first cams push (t-148). Writes web/printer-cams.json: outlines, places, and each lever's angle for every quarter degree of the shaft, found by contact.
Read off gridded enlargements of A/175 (cams, levers), A/172 (end view), A/173 (plan), A/174 and A/176 (the first lock). Read in mm about the cam shaft 2D: x to the front, y DOWN, as on the sheet seen from the engine's left end.
Written out in the printer's own terms (printer_parts.py): (y to the front, z up), about the results sectors' shaft. The shaft turns anticlockwise on the sheet (Swade p. 80; the arrows on 4C and 6D, A/163)."""
import json, os, sys, numpy as np, shapely
from shapely.geometry import Polygon, Point, box, LineString
from shapely.affinity import rotate, translate
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,'../../site')
S=(-81.25,-308.8)                                            # the shaft, from the fitted circle on A/172
R,RI=117.3,110.3                                             # 4 5/8 in and its lower level
pol=lambda r,a,c=(0,0): (c[0]+r*np.cos(np.radians(a)),c[1]-r*np.sin(np.radians(a)))      # sheet angle: up is plus
def arc(r,a,b,c=(0,0),n=None): return [pol(r,t,c) for t in np.linspace(a,b,n or max(3,int(abs(b-a)/1.5)))]
hub=lambda r0: Point(0,0).buffer(r0,64)
BORE=14.5
def ring(r): return Point(0,0).buffer(r,180)
def dips(r,ri,d):                                            # a disc of r with one stretch at ri. d: (leaves r, reaches ri, leaves ri, back at r) in falling angle
    a,b,c,e=d; return Polygon(arc(r,e,a-360)[::1]+arc(ri,b-360,c-360))
cams={}
cams['2A2']=dips(R,108.9,(78.5,75.1,34.8,30.6))             # drawn 78.2, 74.8, 35.2, 31.0: a quarter of a degree wider, so that 2A2 has let go before 2A3 pushes
cams['2A3']=Polygon(arc(R,21.6,-14.5)+arc(RI,-17.7,25.5-360))
cams['2A5']=Polygon([*arc(R,26.2,-1,n=30),(113.3,9),(111.8,10.9),(109.5,11.7),(107.6,11.2),*arc(108.4,-3,7.6,n=6),(107.7,-11.5),(106,-13.5),(103.7,-14),(23,4.6),(0,24),(-24,0),(0,-24),(20,-13),(101,-25.2),(103.6,-27),(104.2,-29.8),*arc(108.4,16.5,27.9,n=8)]).union(hub(21.5))
cams['2A6']=Polygon([*arc(R,-100.3,-69.8,n=26),(43.5,106.8),(45.6,103.5),(45.6,101),(44.4,98.8),(30,103.9),(18.5,106.7),(16,105.9),(14.8,103.5),(11,21),(24,0),(0,-24),(-24,0),(-8.5,22),(3.3,103.5),(2.7,106.7),(.3,108.2),(-10,107.9),(-25,105.6),(-26.8,107),(-26.9,109.2)]).union(hub(21.5))
r9=104.5; cams['2A9']=Polygon(arc(R,-54.3,-20.4-360)+[(103,49.3),(95.5,54)]+arc(r9,-34,-44.8)+[])
bump=[pol(r9,13.7),pol(R,28.3),(89,-65),(80.5,-70),(75.5,-71.6)]; cams['2A10']=Polygon(arc(r9,42.8,13.7+360)+bump[1:])
u=lambda x,y: ((x-661.5)*.19,(y-1045)*.19)                   # px on the A/175 enlargement
h=[u(*p) for p in ((740,832),(800,838),(860,854),(920,884),(985,942),(1030,1017),(1056,1090),(1063,1157),(1060,1220),(1045,1290),(1022,1355),(990,1420),(945,1485),(890,1550),(845,1593),(785,1650),(765,1656),(742,1650),(690,1621),(630,1575),(570,1510),(515,1430),(470,1345),(435,1250),(419,1190),(415,1150),(421,1090),(440,1025),(475,960),(530,900),(590,860),(660,838))]; cams['2A4']=Polygon(h)
for k in cams: cams[k]=(cams[k] if cams[k].is_valid else cams[k].buffer(0)).difference(Point(0,0).buffer(BORE,48))
cams['2A4']=cams['2A4'].difference(Polygon([u(*p) for p in ((800,924),(860,950),(920,1000),(960,1070),(980,1150),(976,1230),(955,1320),(910,1430),(850,1515),(757,1602),(690,1550),(610,1450),(550,1350),(510,1240),(499,1170),(510,1143),(535,1136),(565,1150),(610,1182),(662,1190),(710,1182),(760,1150),(795,1100),(806,1045),(800,1000),(780,960),(777,940))]).buffer(0))
# ---- levers, as drawn
c3=(66.6,-124.1)
P={'V':(-.4,-130.),'P':(139.1,-180.2),'T':(84.2,104.3)}
lev={}
lev['V2']=Polygon([(-3,-140),(-10.7,-133),(-50.4,-121.6),(-50.6,-118.5),(-52,-114.5),(-55.5,-111.8),(-61.2,-111.3),(-62.8,-107.5),(-55,-103.3),(-50.7,-105.5),(-48,-111.5),(-44,-117.5),(-8.5,-122.7),(0,-121)])
lev['V3']=Polygon([(0,-139),(10.2,-131.6),(45,-116.8),(44.6,-113),(46.3,-109.3),(50,-106.8),(53,-106.5),(55.7,-107.3),(57.8,-103.3),(47.2,-100.4),(43,-102.7),(41,-107.5),(37.8,-113.7),(7,-121.9)])
lev['V1']=Polygon([(8.8,-135.5),(39.4,-133),*arc(28.3,160,10.5,c3),(101.6,-129),(110,-133),(110,-114),(101.2,-120),(85.4,-120.6),*arc(19.,10.5,172,c3),(8.3,-123.2)]).union(Point(110.1,-123.8).buffer(9.6)).difference(Point(110.1,-123.8).buffer(4.25))
lev['P']=Polygon([(25,-109.4),(31.3,-108.2),(39,-116),(47.4,-121.8),*arc(19.,173,51,c3)[1:],(132.6,-170),(139,-168.4),(139,-192),(127.2,-179.2),(78.9,-149),*arc(27.6,63,183,c3),(33,-118)])
lev['Q']=Polygon([(146,-189),(149.9,-184.6),(236.4,-173.2),(235.8,-167.1),(148.8,-173.4),(144,-170)]); lev['Qbar']=Polygon([(236.4,-173.2),(244,-172.3),(243,-162.4),(238.7,-159.2),(235.4,-163.4)])
lev['S']=Polygon([(107.7,37.5),(110.1,38.3),(110.9,49),(110.2,59),(108.2,69),(105,79),(100.5,89),(94.6,98.7),(84,108),(80,99),(87,92.8),(92,87),(97.5,78),(101.5,68.5),(104.2,57),(105.3,45.5),(105.3,44)])
lev['Tarm']=Polygon([(68,-68.7),(74.2,-69.1),(89.5,93.5),(92,102),(76,102),(77.4,94.5)]); lev['Tbar']=Polygon([(67.3,-78.4),(76.2,-79),(81.3,-74.3),(76.8,-69.3),(68,-68.7)])
BOSS={'V':10.8,'P':11.9,'T':11.7}; PIN={'V':6.8,'P':8.1,'T':8.0}
for k,p in (('V2','V'),('V3','V'),('V1','V'),('P','P'),('Q','P'),('S','T'),('Tarm','T')): lev[k]=lev[k].buffer(0).union(Point(P[p]).buffer(BOSS[p],32)).difference(Point(P[p]).buffer(PIN[p]+.05,32))
# ---- each lever's angle by contact. th: how far the shaft has turned from the drawn position, anticlockwise. b: lever, + = clockwise on the sheet
N=1440; TH=np.arange(N)*360/N
cam=lambda n,t: rotate(cams[n],-t,origin=(0,0))              # shapely's plus is clockwise when y is down... its rotation is by +y up convention, so on a y-down sheet a plus turn looks clockwise
def turnl(n,p,b): return rotate(lev[n],b,origin=P[p])
def push(cn,ln,p,sign,b0,lim):                               # the least the cam turns the lever from b0, in the direction sign
    out=[]; foot=lev[ln].intersection(Point(0,0).buffer(R+14)); last=b0
    for t in TH:
        c=cam(cn,t).intersection(foot.envelope.buffer(12)); hit=lambda b: rotate(foot,b,origin=P[p]).intersection(c).area>.004
        if not hit(b0): out.append(b0); continue
        lo,hi=b0,None; b=b0
        while hi is None:
            b+=sign*.25
            if abs(b-b0)>lim: raise SystemExit(f'{ln} is stuck at {t}')
            if not hit(b): hi=b
            else: lo=b
        while abs(hi-lo)>.004: m=(lo+hi)/2; lo,hi=(m,hi) if hit(m) else (lo,m)
        out.append(hi)
    return np.array(out)

A=push('2A3','V3','V',-1,2.5,25); B=push('2A2','V2','V',1,-16,30); C=push('2A5','P','P',1,-6,20); D=push('2A6','S','T',1,0,20)
print('first lock: rocker',A.min().round(2),A.max().round(2),'; room between the two cams',(A-B).min().round(2),'to',(A-B).max().round(2),'degrees'); assert (A-B).min()>-.12
PH=215.                                                      # crank angle at which the shaft stands as drawn. His pencil chart F/385/1 puts his punches at about 216; 212 to 216 work, at 217 the first lock is still in when the engine takes its number back
DIG=7.989; J=json.load(open(os.path.join(W,'printer.json')))
out=dict(phase=PH,shaft=S,crank0=0)
Y=lambda x: x+S[0]; Zz=lambda y: S[1]-y
# the first lock: rocker 1V, link 6H, angle crank 4V, bar 5L with its wedge 5V (A/174: x, z about 4V's pin; A/176: x, y)
PV=(-151.7,-12.5); e0=np.array([-50.,-6.9]); a0=np.array([38.,33.8]); up=np.array([110.5,-6.2])      # about their own pins, z up
def rot(v,d): c,s=np.cos(np.radians(d)),np.sin(np.radians(d)); return np.array([v[0]*c-v[1]*s,v[0]*s+v[1]*c])      # plus = anticlockwise
zu=lambda b: Zz(P['V'][1])+rot(up,-b)[1]
assert shapely.union_all([lev['V1']]).buffer(.5).contains(Point(P['V'][0]+up[0],P['V'][1]-up[1])) or any(Polygon(r).buffer(2).contains(Point(P['V'][0]+up[0],P['V'][1]-up[1])) for r in lev['V1'].interiors), 'the link’s pin is not in the rocker’s eye'
print('distance of the pin from the middle of the eye',[round(Polygon(r).centroid.distance(Point(P['V'][0]+up[0],P['V'][1]-up[1])),2) for r in lev['V1'].interiors])
def crank4(b,L):                                             # angle of 4V when the rocker stands at b. The link hangs from e and is taken as upright: its foot swings .4 mm
    from scipy.optimize import brentq
    return brentq(lambda g: PV[1]+rot(e0,g)[1]-L-zu(b),-40,30)
Yn=11.38; bar=Polygon([(-123.,Yn-4.05),(-103.3,Yn-4.05),(-98.2,Yn),(-103.3,Yn+4.05),(-123.,Yn+4.05)])      # A/176; set a quarter of a millimetre back, so that its point stands before the notches
plate=shapely.union_all([Polygon(q[0],q[1:]) for q in J['plate']['units']])
def seat(b,hitat,lo,hi):                                     # how far can the part slide either way before it meets the wedge
    f=lambda d: hitat(b,d)>.002
    if f(0): return None
    r=[]
    for s in (-1,1):
        a,c=0,None
        for d in np.arange(.02,lo,.02):
            if f(s*d): c=d; break
            a=d
        if c is None: r.append(s*lo); continue
        while c-a>.002: m=(a+c)/2; a,c=(a,m) if f(s*m) else (m,c)
        r.append(s*a)
    return r
near1=plate.intersection(box(-100,Yn-12,-88,Yn+12)); h1=lambda x,d: translate(bar,x,0).intersection(translate(near1,0,d)).area
xs=np.arange(0,9,.01); x1=max(x for x in xs if h1(x,0)<.002); print('first lock: the wedge is home after',round(x1,2),'mm; its middle there',[round(v,3) for v in seat(x1-.02,h1,4,4)])
from scipy.optimize import brentq
travel=lambda b,L: (rot(a0,crank4(b,L))-a0)[0]
L0=e0[1]+PV[1]-zu(0.); L=brentq(lambda L: travel(A.min(),L)-(x1-.01),L0-6,L0+6); print('link between its pins',round(L,1),'mm. A/172 and A/175 place the lower pin for',round(L0,1),'; A/174 draws',round(204-6.9,1))
th4=np.array([crank4(b,L) for b in A]); X1=np.array([(rot(a0,g)-a0)[0] for g in th4]); Z1=np.array([(rot(a0,g)-a0)[1] for g in th4]); print('bar slides',X1.min().round(2),'to',X1.max().round(2),', drops',(-Z1).max().round(1))
# the tall racks' lock: 5S and 5T stand on one shaft; how they are set to each other is a matter of fitting
VX,PK=88.6,84.7
def tall(d,n=11):                                            # edge of the racks with its notches; d = rack lower by d. sheet coordinates
    z0=-74.25+d; q=[(100,z0+30)]+[(PK,z0+30)]; q+=[(PK,z0+DIG/2)]
    for i in range(n): q+=[(VX,z0-i*DIG),(PK,z0-(i+.5)*DIG)]
    return Polygon(q+[(PK,z0-n*DIG-20),(100,z0-n*DIG-20)])
tb=lambda b: rotate(lev['Tbar'],b,origin=P['T'])
tip=lambda b: tb(b).exterior.coords[2]
bs=np.arange(0,4,.01); dz=0
for _ in range(3):
    h2=lambda b,d: tb(b).intersection(tall(d+dz,2)).area
    b2=max(b for b in bs if h2(b,0)<.002) if h2(1,0)<.002 else None; r=seat(b2-.02,h2,4,4); dz+=sum(r)/2
h2=lambda b,d: tb(b).intersection(tall(d+dz,2)).area; b2=max(b for b in bs if h2(b,0)<.002); set2=b2-.008-D.max(); print('tall racks: home at',round(b2,2),'degrees, the T gives',D.max().round(2),': arm set',round(set2,2),'; notches moved',round(dz,2),'mm')
# the print wheels' lock
C0=(J['wheel']['y']-S[0],S[1]-J['wheel']['z']); STEP=np.degrees(DIG/(122*4.949/2/np.pi)); print('one figure turns the print wheel',STEP.round(4))
def notched(top,w,n=3):                                      # top: direction of the first notch
    g=Polygon(arc(86.2,top-14,top+2.4,C0)+arc(80,top+2.4,top-14,C0))
    for i in range(n+1): a=top-STEP*i; g=g.difference(Polygon([pol(82.6,a,C0),pol(87,a-2.9,C0),pol(87,a+2.9,C0)]))
    return rotate(g,-w,origin=C0)                             # w plus = the way the wheel goes for a figure, anticlockwise on the sheet
qb=lambda b: rotate(lev['Qbar'],b,origin=P['P']); top=77.2; bs=np.arange(-3,6,.01)
for _ in range(4):
    h3=lambda b,d: qb(b).intersection(notched(top,d)).area; b3=max(b for b in bs if h3(b,0)<.002 and h3(max(-3,b-.5),0)<.002); r=seat(b3-.02,h3,4,4); top+=sum(r)/2
h3=lambda b,d: qb(b).intersection(notched(top,d)).area; b3=max(b for b in bs if h3(b,0)<.002); set3=b3-.01-C.max(); print('print wheels: home at',round(b3,2),'the T gives',C.max().round(2),': arm set',round(set3,2),'; first notch at',round(top,2))
# how much a part may be off its middle, for each place of its wedge; and the turn of the notched parts
grid=lambda a,b,n: np.linspace(a,b,n)
def table(g,h,period): 
    q=[]
    for v in g:
        r=seat(v,h,period/2,0) ; q.append(r if r else [0,0])
    q=np.array(q); q[q<=-period/2+.021]=-period/2; q[q>=period/2-.021]=period/2; return q
g1=grid(0,X1.max(),90); g2=grid(0,D.max()+set2,70); g3=grid(-3,b3-.01,120); W1,W2,W3=table(g1,h1,DIG),table(g2,h2,DIG),table(g3,h3,STEP)
for n,w in (('first',W1),('tall',W2),('wheels',W3)): print(n,'play when home',w[-1].round(3))
r4=lambda a: [round(float(v),4) for v in np.ravel(a)]
out['locks']=dict(bar=dict(grid=r4(g1),room=[r4(v) for v in W1],at=r4(X1)),tall=dict(grid=r4(g2),room=[r4(v) for v in W2],at=r4(D+set2)),wheel=dict(grid=r4(g3),room=[r4(v) for v in W3],at=r4(C+set3)))
out['pose']=dict(rocker=r4(A),crank=r4(th4),slide=r4(X1),drop=r4(Z1),arm=r4(D)); out['set']=dict(tall=set2,wheel=set3,top=float(top),step=float(STEP),tallz=float(dz),link=float(L)); out['pins']={k:[Y(v[0]),Zz(v[1])] for k,v in P.items()}|dict(crank=list(PV))
# ---- shapes: end views as (y, z)
rings=lambda g: [[[round(float(a),3),round(float(b),3)] for a,b in r.coords[:-1]] for r in [shapely.geometry.polygon.orient(g).exterior,*g.interiors]]
def polys(g,f=lambda x,y: (x,-y)): g=shapely.transform(g,lambda v: np.c_[f(v[:,0],v[:,1])]); return [rings(q) for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.area>.5]
out['cams']={k:polys(v.buffer(0)) for k,v in cams.items()}      # about the shaft
about=lambda k,p: polys(translate(lev[k],-P[p][0],-P[p][1]))
out['levers']=dict(rocker=dict(V1=polys(translate(lev['V1'].intersection(box(-50,-200,97.5,0)),-P['V'][0],-P['V'][1])),fork=polys(translate(lev['V1'].intersection(box(86,-200,150,0)),-P['V'][0],-P['V'][1])),V2=about('V2','V'),V3=about('V3','V')),foot=about('P','P'),arm=about('Q','P'),blade=about('Qbar','P'),shoe=about('S','T'),tarm=about('Tarm','T'),tblade=about('Tbar','T'))
hb=lambda g,p,r,b: g.union(Point(p).buffer(r,32)).difference(Point(p).buffer(b,32))
c4=Polygon([(0,10.9),(-9,6.2),(-42,-1.3),(-42,-9.9),(-7,-8.5),(0,-10.9),(8,-6)]).union(Polygon([(-1,10.8),(28.5,31),(36,24.7),(11,.2)])); c4=hb(hb(hb(c4.union(Point(a0).buffer(9.3)).union(Point(e0).buffer(9.5)),(0,0),10.9,6.7),a0,9.3,4.3),e0,9.5,4.3); out['crank4']=polys(c4,lambda x,y: (x,y)); out['e0'],out['a0'],out['u0']=e0.tolist(),a0.tolist(),up.tolist()
out['bar']=polys(bar,lambda x,y: (x,y)); out['edge']=dict(peak=Y(PK),root=Y(VX),z=Zz(-74.25+dz),pitch=DIG)
# gears: fifty teeth on the cam shaft and on the long shaft 4C, half an inch each; the wheel between carries the turn across. Outer width on A/173 211.8 mm: 101.1 at the pitch line. He shows no count: OURS
def gear(N,pitch,bore,ph,web=None):
    rp=N*pitch/2/np.pi; q=[]
    for i in range(N):
        for t,h in ((-.265,-5.2),(-.235,0),(-.13,3.9),(.13,3.9),(.235,0),(.265,-5.2)): q.append(pol(rp+h,360/N*(i+t)+ph))
    g=Polygon(q).difference(Point(0,0).buffer(bore,48))
    if web:
        r1,r2,k=web; w=ring(r2).difference(ring(r1))
        for i in range(k): a=360/k*i; w=w.difference(LineString([pol(r1-9,a),pol(r2+9,a)]).buffer(9))
        g=g.difference(w.buffer(-4).buffer(4))
    return g
HP=12.7; N1,N2=50,108; R1,R2=N1*HP/2/np.pi,N2*HP/2/np.pi; y4,z4=-85.47,None; dist=2*(R1+R2)+.25; dy=S[0]-y4; z4=S[1]-np.sqrt(dist**2-dy**2); al=np.degrees(np.arctan2(dy,np.sqrt(dist**2-dy**2)))      # 4C lies under the engine's cam shaft, 151 mm below the lower plate: A/167 puts it at -948.1
out['gears']=dict(cam=polys(gear(N1,HP,BORE,0,(34,86,5))),idler=polys(gear(N2,HP,12.05,0,(40,204,6))),shaft=polys(gear(N1,HP,15.05,0,(34,86,5))),n=[N1,N2],line=al,at=[[(S[0]+y4)/2,(S[1]+z4)/2],[y4,z4]]); print('4C at',round(z4,1),'(A/167: -948.1); idler radius',round(R2,1))
# ---- the frame, A/172, A/173, A/174, A/163. One list of flat pieces: axis x = seen from the end (y, z), axis z = plan (x, y), axis y = seen from the front (x, z)
F=[]; src='Babbage’s drawings A/172 and A/173'
def add(name,g,lo,hi,axis='x',note='',s=src,**more):
    if axis=='x': pp=polys(g,lambda x,y: (x+S[0],S[1]-y))
    else: pp=polys(g,lambda x,y: (x,y))
    F.append(dict(name=name,note=note,src=s,axis=axis,polys=pp,span=[round(lo,2),round(hi,2)],**more))
XP=lambda p: -(p+143.4)                                       # A/173: p mm down the plan from the printer's outer flange line
T0,T1,X0=-216.,136.7,356.; win=box(-306,-166,306,85.5)
strut=shapely.union_all([box(-94,-167,94,-97).difference(Point(-60,-97).buffer(.1)),box(-21.5,-98,21.5,86),Point(0,0).buffer(38,48),Polygon(arc(38,125,55)+[(21.5,-97),(-21.5,-97)]).buffer(0),Point(139.1,-180.2).buffer(26),Point(84.2,104.3).buffer(34),Point(107.2,89.1).buffer(26)])
strut=strut.buffer(-10).buffer(10).union(box(-21.5,-98,21.5,86)); web=box(-X0,T0,X0,T1).difference(win.difference(strut.union(Point(295.9,-156.4).buffer(23)))).buffer(-7,quad_segs=6).buffer(7,quad_segs=6)
ears=shapely.union_all([Point(380.3,53.3).buffer(27),box(340,26,380,80),Polygon([(340,-206),(452,-206),(468,-194),(468,-172),(436,-112),(340,-112)])]).buffer(-5).buffer(5); web=web.union(ears)      # A/173 shows the sides running on to the front, to carry the paper's shaft. The upper ears, for the ink rollers, are the museum's way
FIX=[(x,y) for x in (186.3,-194.7) for y in (-187.,101.8)]      # the four bolts into the engine's left uprights: their heights from the cross ticks on A/163, each in the middle of its upright. He draws no bolt; bosses, thickness and heads are ours
for n,(a,b),out_ in (('right',(12.5,25.5),(-25.35,12.5)),('left',(457.5,470.5),(470.5,510.5))):
    h=[Point(0,0).buffer(14.4,48),Point(380.3,53.3).buffer(11.15,32),Point(295.9,-156.4).buffer(8.05,32)]+[Point(p).buffer(5.25,32) for p in ((381.6,-155.6),(413.,-132.4))]+[Point(428.6,-168.4).buffer(6.05,32),Point(P['P']).buffer(8.15,32),Point(66.2,-123.9).buffer(10.95,32),Point(-66.2,-123.9).buffer(10.95,32),Point(P['T']).buffer(8.05,32)]+([Point(P['V']).buffer(6.75,32)] if n=='right' else [])+([Point(107.3,89.).buffer(10.,32)]+[Point(p).buffer(6.6,24) for p in FIX] if n=='right' else []); note='Two of these carry the printer’s shafts. The openings are his, dashed on A/172.'
    add('Printer frame, side',web.difference(shapely.union_all(h)),XP(b),XP(a),note=note)
    rim=box(-X0,T0,X0,T1).difference(box(-X0+13,T0+12.5,X0-13,T1-12.5)); add('Printer frame, side',rim,XP(out_[1]),XP(out_[0]),note=note)
    if n=='right':
        s_='Babbage’s drawing A/163'; ours='He marks the four places with a stroke each. Bosses, thickness and heads are ours.'; add('Printer frame, side',shapely.union_all([Point(p).buffer(14.5,32).difference(Point(p).buffer(6.6,24)) for p in FIX]),XP(out_[1]),XP(out_[0]),note=note)
        add('Bolt of the printer',shapely.union_all([Point(p).buffer(6.35,24) for p in FIX]),XP(b),XP(-41.15),s=s_,note='Four of these hold the printer to the engine’s frame. The two upper ones carry most of its weight.',more=ours,mat='steel'); add('Bolt of the printer',shapely.union_all([rotate(Point(p).buffer(11.3,quad_segs=1),45,origin=p) for p in FIX]),XP(b+8.5),XP(b),s=s_,note='Four of these hold the printer to the engine’s frame. The two upper ones carry most of its weight.',more=ours,mat='steel')
for a,b,f0,f1 in ((-318.8,-305.8,-343.,-318.8),(305.8,318.8,318.8,343.)): add('Printer frame, end',shapely.union_all([box(a,T0+13,b,T1-13).difference(box(-1e3,-167.5,1e3,85.5)),box(f0,T0,f1,T0+12.5),box(f0,122.3,f1 if f1<0 else 356,T1)]),XP(457.5),XP(25.5),note='It ties the two sides together.'); 
# two beams along the top, plates hung from them, and the two cheeks
bm=lambda c: shapely.union_all([box(c-34.5,T0-14,c+34.5,T0),box(c-6,T0-40,c+6,T0-14)])
for c in (-219.,219.4): add('Printer beam',bm(c),XP(510),XP(-25.35),note='The cheeks of the tall racks stand on these two beams. The parts that hold the type hang from them.')
hang=box(185,T0,253.5,84).buffer(-6).buffer(6).difference(Point(C0).buffer(8.05,32))
for a,b in (): add('Hanger of the print wheels',hang,XP(b),XP(a),note='It holds the shaft that the thirty print wheels turn on. Its lower end will guide the punches.')
low=S[1]-(-54.8); ztop=732.5+58; up_=Polygon([(80.7,-(ztop-S[1])),(111.5,-(ztop-S[1])),(111.5,-172),(124,-160),(124,-54.8),(90.8,-54.8),(90.8,-160),(80.7,-172)]); ubar=box(101.6,-80.5,108.5,-66.1)
for n,(a,b),(c,d) in (('right',(-411.9,-401.9),(-401.9,-374.6)),('left',(-518.2,-508.2),(-545.,-518.2))):
    note='The thirty tall racks slide between two of these. They stand on the frame and reach the beam at the top.'; add('Cheek of the tall racks',up_.difference(ubar),a,b,s='Babbage’s drawings A/172 and A/174',note=note); fl=box(92,-(ztop-S[1]),100,-54.8) if n=='right' else box(92,-(ztop-S[1]),100,-54.8); add('Cheek of the tall racks',fl.difference(ubar),c,d,s='Babbage’s drawings A/172 and A/174',note=note)
    foot=shapely.union_all([box(-208,-242.5,208,-230)]).union(Polygon([(-180,-230),(180,-230),(120,-212),(-120,-212)])) if 0 else box(-208,-242.5,208,-230).difference(shapely.union_all([box(-225.1,-300,-212.9,0),box(213.3,-300,225.5,0)]))
    wide=foot.difference(box(80.7,-400,111.5,0)) if 0 else foot; m0,m1=(min(a,c),max(b,d)); add('Foot of the cheeks',wide.difference(up_ if n else up_).difference(shapely.union_all([box(p-9,-300,p+9,0) for p in (65.85,119.95)])) if 0 else wide.difference(box(80.7,-400,111.5,0)),m0,m1,s='Babbage’s drawing A/172',note='It rests on the two beams.')
json.dump(out|dict(frame=F),open(os.path.join(W,'printer-cams.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
