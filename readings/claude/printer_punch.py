"""The two rows of punches, their thirty sideways racks and their claw locks (t-150). Writes web/printer-punch.json.
Read off gridded enlargements of A/172 (end view), A/175 (cams 2A9, 2A10 and their levers), A/173 (plan). mm about the printer's cam shaft 2D: x to the front, y DOWN. Shaft anticlockwise on the sheet. Lever angles: plus = clockwise on the sheet.
A/172 is printed about a sixth of a degree askew: the left half stands 1.2 mm lower. The two halves are taken as mirror images, with the heights of the right half."""
import json, os, sys, numpy as np, shapely
from shapely.geometry import Polygon, Point, box
from shapely.affinity import rotate, translate, scale
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,'../../site'); J=json.load(open(os.path.join(W,'printer.json')))
S=(-81.25,-308.8); R,BORE=117.3,14.5; N=1440; TH=np.arange(N)/4; A=lambda *p: np.array(p,float)
pol=lambda r,a,c=(0,0): (c[0]+r*np.cos(np.radians(a)),c[1]-r*np.sin(np.radians(a)))
arc=lambda r,a,b,c=(0,0),n=None: [pol(r,t,c) for t in np.linspace(a,b,n or max(3,int(abs(b-a)/1.5)))]
ring=lambda r: Point(0,0).buffer(r,180)
hub=lambda g,p,r,b: g.union(Point(p).buffer(r,48)).difference(Point(p).buffer(b,48))
mir=lambda g: scale(g,-1,1,origin=(0,0))
# ---- levers. 3B with 3C (large punches, A/175); 1W (their lock, A/172)
PB,PW=(66.2,-123.9),(128.7,-19.)
B1=Polygon([(66,-112),(69.3,-107.7),(90.3,-85.9),(94,-79.9),(97.6,-70.2),(100,-61.2),(102.9,-56.2),(128.1,-37.5),(132.2,-39.9),(112.4,-59.3),(109,-64.6),(107.3,-71.4),(98.1,-93.7),(81.9,-117.4),(76,-124)])
B2=Polygon([(60,-133),(51.6,-131.2),(25,-128.3),(8,-123.5),(-4.1,-117.9),(-10.1,-114.7),(-16.2,-114),(-40.4,-117.4),(-40.4,-112.3),(-9.4,-104.8),(.75,-110.9),(10.4,-115),(21.8,-116.7),(52.1,-115.5),(60,-115)])
fk=Point(216.3,-136.3).buffer(15.6,32); B3=Polygon([(70,-134.),(79,-134.6),(203,-140.6),(203,-129.),(80.6,-116),(70,-114)]).union(fk).difference(Polygon([(215.9,-142.6),(240,-144.4),(240,-131.8),(215.9,-129.9)]).union(Point(215.7,-136.25).buffer(6.37,32)))
B3=B3.difference(box(230.5,-200,260,0))
W1=Polygon([(124,-24),(120.3,-25.8),(111,-52.5),(108.8,-59.5),(97.5,-65.5),(95,-71),(96.9,-78),(101,-77.6),(102,-72),(105.5,-67.5),(108.5,-66.3),(112,-66),(130,-29.7),(131,-22)])
W2=Polygon([(125,-15),(122.2,-10.6),(118,20),(117.7,22),(114.5,25.5),(107.7,29.5),(107.9,33),(110.3,42.5),(114.5,40.3),(113.8,35),(116,30),(120.5,27.3),(122.9,25),(132,-8.8),(131,-15)])
W3=Polygon([(132,-25),(138.2,-24.4),(209,-20.),(209,-11.6),(137.5,-12.6),(132,-12)]).union(Point(217.,-15.6).buffer(10.4,32)); W3=W3.difference(Polygon([(215.6,-20.),(232,-20.2),(232,-11.4),(215.6,-11.2)]).union(Point(215.6,-15.6).buffer(4.4,32))).difference(box(227,-60,240,20))
LEV=dict(B1=hub(B1,PB,16.4,10.95),B2=hub(B2,PB,16.4,10.95),B3=hub(B3,PB,16.4,10.95),W1=hub(W1,PW,10.7,6.25),W2=hub(W2,PW,10.7,6.25),W3=hub(W3,PW,10.7,6.25))
# ---- his cams
r9=104.5; cams={}
cams['2A9']=Polygon(arc(R,-54.3,-20.4-360)+[(103,49.3),(95.5,54)]+arc(r9,-34,-44.8)).buffer(0)
bump=[pol(r9,13.7),pol(R,28.3),(89,-65),(80.5,-70),(75.5,-71.6)]; cams['2A10']=Polygon(arc(r9,42.8,13.7+360)+bump[1:]).buffer(0)
r14=111.9; cams['2A14']=Polygon(arc(R,-94.9,-70.5)+arc(r14,-66.3,-98.1+360)).buffer(0)      # A/172, the cam nearest the eye: one bump of 24 degrees
turnl=lambda g,p,b: rotate(g,b,origin=tuple(p))
def push(cam,g,p,sign,lim=30,b0=0.):                          # the least the cam turns the lever from b0
    out=[]; foot=g.intersection(ring(R+14)).simplify(.003); cam=cam.simplify(.003); near=shapely.union_all([turnl(foot,p,b0+sign*v) for v in np.arange(0,17,2)]).buffer(3)
    for i,t in enumerate(TH):
        if not 180<=i<=360 and i%40: out.append(None); continue      # between the strokes the cam is round: a look every ten degrees
        c=rotate(cam,-t,origin=(0,0)).intersection(near); shapely.prepare(c); hit=lambda b: (lambda q: c.intersects(q) and q.intersection(c).area>.004)(turnl(foot,p,b))
        if not hit(b0): out.append(b0); continue
        lo,b=b0,b0
        while True:
            b+=sign*.3; assert abs(b-b0)<lim,'stuck'
            if not hit(b): hi=b; break
            lo=b
        while abs(hi-lo)>.004: m=(lo+hi)/2; lo,hi=(m,hi) if hit(m) else (lo,m)
        out.append(hi)
    v=np.array([np.nan if x is None else x for x in out]); k=np.isfinite(v); far=v[k&((np.arange(N)<180)|(np.arange(N)>360))]; assert np.ptp(far)<.02,('the lever moves outside the stroke',far); return np.interp(np.arange(N),np.arange(N)[k],v[k])
def carve(g,p,b,_):                                          # the cam that leaves this lever just room enough to move by b: for each direction, the nearest its foot ever comes to the shaft
    foot=g.intersection(ring(R+8)).difference(Point(p).buffer(14)).simplify(.004); M=7200; rad=np.full(M,R); dirs=np.arange(M)*2*np.pi/M
    for q in (foot.geoms if hasattr(foot,'geoms') else [foot]):
        P0=np.array(q.exterior.coords)-p; P0=np.concatenate([P0[:-1]+(P0[1:]-P0[:-1])*f for f in np.linspace(0,1,40,endpoint=False)])
        for i in range(N):
            c,s_=np.cos(np.radians(b[i])),np.sin(np.radians(b[i])); x=P0[:,0]*c-P0[:,1]*s_+p[0]; y=P0[:,0]*s_+P0[:,1]*c+p[1]; r=np.hypot(x,y); a=np.arctan2(-y,x)-np.radians(TH[i])      # set back by the turn of the shaft
            np.minimum.at(rad,np.round(a/(2*np.pi)*M).astype(int)%M,r)
    rad=np.minimum(rad,np.minimum(np.roll(rad,1),np.roll(rad,-1)))-.01
    return Polygon(np.c_[rad*np.cos(dirs),-rad*np.sin(dirs)]).buffer(0).simplify(.004)
b2=push(cams['2A10'],LEV['B2'],PB,1,b0=-1.5); b1=push(cams['2A9'],LEV['B1'],PB,-1,b0=14.); rest=b2[0]
for i in range(200,340,10): print('   ',TH[i],b2[i].round(2),b1[i].round(2)) if 'show' in sys.argv else 0
print('large punches: bump turns the lever',(b2.max()-rest).round(2),'degrees; room between the two cams',(b1-b2).min().round(2),'to',(b1-b2).max().round(2)); print('  down from',TH[np.argmax(b2>rest+.02)],'deepest from',TH[np.argmax(b2>b2.max()-.02)],'to',TH[N-1-np.argmax(b2[::-1]>b2.max()-.02)],'up again at',TH[N-1-np.argmax(b2[::-1]>rest+.02)])
w2=push(cams['2A14'],LEV['W2'],PW,-1,b0=1.5); restw=w2[0]; lift=-(w2-restw); print('claw lock: lever swings',lift.max().round(2),'degrees; starts',TH[np.argmax(lift>.02)],'home',TH[np.argmax(lift>lift.max()-.02)],'to',TH[N-1-np.argmax(lift[::-1]>lift.max()-.02)],'open',TH[N-1-np.argmax(lift[::-1]>.02)])
cams['2A13']=carve(LEV['W1'],PW,w2,0); q=[(a,Point(0,0).distance(shapely.LineString([(0,0),pol(130,a)]).intersection(cams['2A13'].exterior))) for a in np.arange(-60,0,.25)]
low=[a for a,r in q if r<r14+.6]; print('partner cam 2A13, worked out: low from',min(low),'to',max(low),'degrees. A/172 draws its lower step from -50.4 to -46.5')
# the small punches: the same levers in a mirror, but the shaft does not turn the other way. He drew none of these four cams
want=np.max([np.roll(b2,k) for k in range(-4,5)],0)      # held a degree longer: a foot this wide cannot follow the point of the bump from the other side. OURS
cams['2A7']=carve(mir(LEV['B1']),(-PB[0],PB[1]),-want,0); cams['2A8']=carve(mir(LEV['B2']),(-PB[0],PB[1]),-want,0); cams['2A11']=carve(mir(LEV['W1']),(-PW[0],PW[1]),-w2,0); cams['2A12']=carve(mir(LEV['W2']),(-PW[0],PW[1]),-w2,0)
s2=push(cams['2A8'],mir(LEV['B2']),(-PB[0],PB[1]),-1,b0=1.5); v2=push(cams['2A12'],mir(LEV['W2']),(-PW[0],PW[1]),1,b0=-1.5); print('small punches against large ones: levers differ by at most',np.abs(-s2-b2).max().round(3),'and',np.abs(-v2-w2).max().round(3),'degrees')
# ---- slides. The pin in the fork moves straight up and down
def slide(p,slot,x,b): a0=np.arctan2(slot[1]-p[1],slot[0]-p[0]); return p[1]+(x-p[0])*np.tan(a0+np.radians(b))
XC,YC=219.4,91.1                                             # the punch wheels' axis at rest
ye=slide(PB,(215.7,-136.25),XC,b2); drop=ye-ye[0]; yw=slide(PW,(215.6,-15.6),XC,w2); up=yw[0]-yw; print('punches go down',drop.max().round(2),'mm; the lock slide rises',up.max().round(2),'mm')
# ---- the claw lock, about the wheel's axis. Left claw; the right one is its mirror image
C=A(-48.5,-20.); loc=lambda q: Polygon([tuple(A(*v)+C) for v in q])
top_=loc([(17.5,-30.3),(16.1,-23.1),(13,-20.1),(9.4,-14.7),(7.2,-8),(-1.4,-8),(.2,-13.6),(4.3,-19.5),(9.4,-24.7)]); low_=loc([(4,8),(5.1,11.3),(7.9,16.7),(11.05,21),(11.05,25.8),(6.4,21.8),(1.9,17.3),(3,8)])
armz=loc([(-4.7,7),(-5.2,32),(-.3,32.4),(2.9,11.3),(3.5,7)]); blade0=[(-5.2,31.8),(-5.4,37.3),(-3,37.6),(5.3,37.4),(8.7,34),(5.2,31.9),(-.3,32.3)]
yoke=Polygon([(-30.4,-44.8),(-33.5,-42),(-37.4,-37.6),(-37.4,.7),(-32.6,4.3),(-31.1,-9.3),(-28.3,-35.1),(28.3,-35.1),(31.1,-9.3),(32.6,4.3),(37.4,.7),(37.4,-37.6),(33.5,-42),(30.4,-44.8)])
def claw(u):                                                 # how far the slide, risen by u against the carriage, turns the left claw. plus = clockwise; closing is anticlockwise: minus
    y=translate(yoke,0,-u).intersection(box(-60,-90,-15,20)); hit=lambda g: rotate(top_,g,origin=tuple(C)).intersection(y).area>.003
    if not hit(0): return 0.
    lo,g=0.,0.
    while hit(g): lo=g; g-=.25; assert g>-30
    hi=g
    while lo-hi>.004: m=(lo+hi)/2; lo,hi=(m,hi) if hit(m) else (lo,m)
    assert rotate(low_,hi,origin=tuple(C)).intersection(y).area<.05,'the claw is caught between the two ends of the slide'
    return hi
us=np.arange(0,40,.25); gu=np.array([claw(u) for u in us]); shut=gu.min(); print('claws close by',-shut.round(2),'degrees once the slide has risen',us[np.argmax(gu<shut+.03)],'mm; at full depth it stands',(up+drop).max().round(1),'mm up')
g=np.interp(up+drop,us,gu); drop2=slide(PB,(215.7,-136.25),XC,-s2); drop2-=drop2[0]; up2=slide(PW,(215.6,-15.6),XC,-v2); up2=up2[0]-up2; g2=np.interp(up2+drop2,us,gu)
# ---- punch wheel: 37 teeth of the same size as everywhere, ten types and the notches between them
p=4.949; DIG=7.989; RP=37*p/2/np.pi; STEP=np.degrees(DIG/RP); TR=.03; import time; T0=time.time(); print('one figure turns a punch wheel',STEP.round(3),'degrees')
def tooth(a,r0,r1): return Polygon([pol(r,a+s*np.degrees((k*p-TR)/RP)) for s,rs in ((-1,((.2475,r0-1),(.2475,r0),(.246,r0+.6*(r1-r0)),(.215,r0+.84*(r1-r0)),(.165,r1))),(1,((.165,r1),(.215,r0+.84*(r1-r0)),(.246,r0+.6*(r1-r0)),(.2475,r0),(.2475,r0-1)))) for k,r in rs])
r0,r1=27.45,30.55; k0=90+360/74                              # a gap stands under a tooth of the rack at the top. sheet angles: up is plus
teeth=[k0-360/37*i for i in range(-13,3)]                    # nine figures of travel need fifteen; behind them the wheel is free of the rack
gear=shapely.union_all([ring(r0+.05)]+[tooth(a,r0,r1) for a in teeth])
print('  wheel',round(time.time()-T0,1),'s'); rim=Polygon([pol(33.4,-90-11.4)]+arc(38.4,-90-4.9,-90+9*STEP+4.9)+[pol(33.4,-90+9*STEP+11.4)]+arc(20,-90+9*STEP+11.4,-90-11.4)); wheel=gear.union(rim)
for i in range(9): a=-90+(i+.5)*STEP; wheel=wheel.difference(Polygon([pol(35.8,a),pol(39.2,a-3.35),pol(39.2,a+3.35)]))
for i in range(10): a=-90+i*STEP; wheel=wheel.union(Polygon([pol(37,a-3),pol(38.42,a-3),pol(40.6,a-1.45),pol(40.6,a+1.45),pol(38.42,a+3),pol(37,a+3)]))
# where the blade must stand to fit the notch: moved along the claw's arm. OURS, a fraction of a millimetre
def bl(dx,dy): return loc([(x+(dx if x>4 else 0),y+dy) for x,y in blade0])
notch=wheel.intersection(Polygon([(0,0),pol(60,199.3+13),pol(60,199.3-13)])); part7=rotate(wheel,7*STEP,origin=(0,0)).intersection(Polygon([(0,0),(-60,-25),(-60,60)])); turnw=lambda d: rotate(part7,d-7*STEP,origin=(0,0))
def room(gg,b,fig=7):
    z=rotate(b,gg,origin=tuple(C)); f=lambda d: turnw(fig*STEP+d).intersection(z).area>.002
    if f(0): return None
    o=[]
    for s in (-1,1):
        a,c=0,None
        for d in np.arange(.05,STEP/2,.05):
            if f(s*d): c=d; break
            a=d
        if c is None: o.append(s*STEP/2); continue
        while c-a>.004: m=(a+c)/2; a,c=(a,m) if f(s*m) else (m,c)
        o.append(s*a)
    return o
def place(rr,da):                                            # shift of the blade that puts its point, with the claw shut, at radius rr on the notch's own line
    want=A(*pol(rr,199.3+da))-C; t=np.radians(-shut); return A(want[0]*np.cos(t)-want[1]*np.sin(t),want[0]*np.sin(t)+want[1]*np.cos(t))-A(8.7,34.)
da=0.; rr=35.85
for _ in range(80):
    dx,dy=place(rr,da); v=room(shut,bl(dx,dy))
    if v is None: rr+=.03; continue
    if abs(sum(v))>.03: da+=.8*sum(v)/2; continue      # the wheel can turn further one way than the other: the point stands beside the middle
    if v[1]-v[0]>.35: rr-=.02; continue
    break
print('  blade fitted',round(time.time()-T0,1),'s'); r=room(shut,bl(dx,dy)); print('blade set',round(dx,2),'mm along and',round(dy,2),'mm down; play when home',[round(v,3) for v in r],'degrees'); blade=bl(dx,dy)
gg=np.linspace(0,shut,60); rm=np.array([room(v,blade) or [0,0] for v in gg]); assert room(shut*.98,blade) is not None
use=[('left' if rotate(wheel,f*STEP,origin=(0,0)).intersection(rotate(blade,shut,origin=tuple(C)).buffer(.6)).area>.3 else '')+('right' if rotate(wheel,f*STEP,origin=(0,0)).intersection(mir(rotate(blade,shut,origin=tuple(C))).buffer(.6)).area>.3 else '') for f in range(10)]; print('which claw finds a notch, figures 0 to 9:',use); assert all(use)
for f in range(10):
    w=rotate(wheel,f*STEP,origin=(0,0)); z=rotate(blade,shut,origin=tuple(C)); assert w.intersection(z).area<.01 and w.intersection(mir(z)).area<.01,f'a claw runs into the wheel at {f}'
# ---- the sideways racks. Both rows of teeth, and a waist between them where the cross bars hold them
ZW=J['wheel']['z']; YW=S[1]-ZW; XW=J['wheel']['y']-S[0]; PT=YW+96.09; print('print wheels at',round(XW,2),round(YW,2),'; upper pitch line',round(PT,2),'(teeth on A/172 21.3 to 24.3)','lower',round(YC-RP,2),'(60.2 to 63.6)')
def rk(us,root,tip): return shapely.union_all([Polygon([(u+s*(k*p-TR),root+f*(tip-root)) for s,ks in ((-1,((.2475,-.2),(.2475,0),(.246,.6),(.215,.84),(.165,1))),(1,((.165,1),(.215,.84),(.246,.6),(.2475,0),(.2475,-.2)))) for k,f in ks]) for u in us])
wt=[(np.degrees(np.arctan2(q[1],q[0]))) for q in ()]; ph=None
uT=[XW+p*(i+.5) for i in range(-18,4)]; uB=[XC+p*i for i in range(-17,3)]; uS=[-XC+p*i for i in range(-17,3)]
upper=rk(uT,PT+2.15,PT-1.); lower=lambda us: rk(us,YC-r1-.2,YC-r0-.15)
big=box(128.8,PT+2.1,237,YC-r1-.18).difference(box(120,58,132.6,70))      # the corner behind the last tooth is cut back: at figure 9 the outermost type swings past just there. OURS
big=big.union(upper).union(lower(uB)); small=box(-316,37.,-201,YC-r1-.18).difference(box(-320,58,-305.6,70)).union(lower(uS))
D=dict(drop=drop,up=up,claw=g,fork=b2,lever=w2,drop2=drop2,up2=up2,claw2=g2,fork2=-s2,lever2=-v2); f4=lambda a: [round(float(v),4) for v in np.ravel(a)]
for k in cams: cams[k]=cams[k].buffer(0).difference(Point(0,0).buffer(BORE,48))
rings=lambda q: [[[round(float(a),3),round(float(b),3)] for a,b in r.coords[:-1]] for r in [shapely.geometry.polygon.orient(q).exterior,*q.interiors]]
def polys(q,o=(0,0)): q=shapely.transform(q,lambda v: np.c_[v[:,0]-o[0],o[1]-v[:,1]]); return [rings(x) for x in (q.geoms if hasattr(q,'geoms') else [q]) if x.area>.4]
ear=lambda q: hub(q,tuple(C),11.1,4.75)
car=Polygon([(-19,-39.1),(19,-39.1),*[(19+18.6*np.sin(a),-22.3-16.8*np.cos(a)) for a in np.linspace(.2,1.5,8)],(48.5,-22),(48.5,-8.9),(-48.5,-8.9),(-48.5,-22),*[(-19-18.6*np.sin(a),-22.3-16.8*np.cos(a)) for a in np.linspace(1.5,.2,8)]]).buffer(0); car=ear(car); car=mir(ear(mir(car))).difference(ring(22.6).intersection(box(-30,-30,30,30)))
out=dict(tables={k:f4(v) for k,v in D.items()},step=float(STEP),lock=dict(grid=f4(-gg),room=[f4(v) for v in rm],at=f4(-g),at2=f4(-g2)),axis=[XC+S[0],S[1]-YC],hinge=[float(C[0]),-float(C[1])],pins=dict(B=[PB[0],-PB[1]],W=[PW[0],-PW[1]],fork=[XC,-float(ye[0])],slide=[XC,-float(yw[0])]),shut=float(-shut),
 cams={k:polys(v) for k,v in cams.items() if k not in('2A9','2A10')}|{k:polys(cams[k]) for k in('2A9','2A10')},levers={k:polys(v,PB if k[0]=='B' else PW) for k,v in LEV.items()},
 claw=dict(top=polys(hub(top_,tuple(C),9.7,4.75),C),low=polys(hub(low_,tuple(C),9.7,4.75),C),arm=polys(hub(armz,tuple(C),9.7,4.75),C),blade=polys(blade,C)),yoke=polys(yoke),carriage=polys(car),wheel=polys(wheel.difference(ring(6.0))),rack=dict(big=polys(big),small=polys(small),upper=polys(upper.union(box(128.8,PT+2.1,237,PT+4)),(XW,YW)),lower=polys(lower(uB).union(box(133,YC-r1-3,234,YC-r1-.18)),(XC,YC))))
json.dump(out,open(os.path.join(W,'printer-punch.json'),'w'),separators=(',',':')); print('written',round(time.process_time(),1),'s')
