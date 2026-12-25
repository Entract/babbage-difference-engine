"""Ink and paper (t-149). The cams, levers, rollers and pawls as he drew them on A/172, A/173, A/175 and A/165; every motion found by contact over one turn of the printer's cam shaft.
Writes web/printer-paper.json. Run printer_parts.py and printer_cams.py first. About 40 s. python printer_paper.py [test]   test: faults that must show
Sheet coordinates as in printer_cams.py: mm about the cam shaft, x to the front, y down. Lever angles: plus = clockwise on the sheet. The paper's arms: plus = upwards, which is anticlockwise."""
import json,os,sys,math
import numpy as np,shapely
from shapely.geometry import Polygon,Point,LineString,box
from shapely.affinity import rotate,translate
from scipy.optimize import brentq
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','..','..','artifacts','de2-clean','web'); K0=json.load(open(os.path.join(W,'printer-cams.json'),encoding='utf8')); S=K0['shaft']
A=np.array
def rt(p,c,w): w=math.radians(w); x,y=A(p)-c; return c+A([x*math.cos(w)-y*math.sin(w),x*math.sin(w)+y*math.cos(w)])
def arc(c,r,a0,a1,n=10): return [(c[0]+r*math.cos(math.radians(a0+(a1-a0)*i/n)),c[1]+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
# ---- middles, fitted to the ink of A/172 (bores and circles)
B,V,PS=A([107.3,89.]),A([92.2,14.7]),A([179.7,-45.4])          # bell crank H on 4B: its pin, roller 3V, upper pin s of the rod 2J
D,V7,DR,F0=A([380.3,53.3]),A([324.9,57.6]),A([470.4,37.1]),A([509.4,-7.2])      # arms 7D: shaft, pin 7v, paper drum 6F, roller F
K,A4,K1,C1,J3=A([-.3,-156.4]),A([56.,-38.1]),A([295.9,-156.4]),A([322.2,-129.1]),A([374.2,-124.7])      # ink: follower's stud, pin 4a, shaft 1K, pin 1c, ink roller 3J
K3,J5,L1=(381.6,-155.6),(413.,-132.4),(428.6,-168.4)           # spreader, transfer and ink pot rollers
R3V,RF,RJ,RD=16.,12.8,12.6,38.3; FACE=219.4+86.3; TYPE=A([FACE,-74.6])
# ---- the heart cam 2A4, outer edge traced through the darkest ink of A/175 (one point in two degrees)
RAY=[72.15,73.04,73.93,74.8,75.66,76.52,77.38,78.3,79.26,80.19,81.14,82.16,83.25,84.31,85.44,86.56,87.64,88.72,89.79,90.87,91.94,93.03,94.1,95.14,96.15,97.15,98.18,99.27,100.38,101.46,102.57,103.71,104.86,106.08,107.42,108.85,110.6,112.49,114.58,116.67,117.09,116.56,114.09,111.58,108.97,106.43,103.91,101.45,98.97,96.49,93.98,91.37,88.8,86.53,84.51,82.54,80.57,78.59,76.63,74.74,73.04,71.44,69.83,68.27,66.77,65.3,63.87,62.54,61.3,60.16,59.05,57.93,56.84,55.83,54.9,54.02,53.19,52.39,51.59,50.77,49.98,49.21,48.47,47.75,47.06,46.42,45.77,45.15,44.56,43.96,43.38,42.84,42.35,41.88,41.42,41.01,40.62,40.19,39.79,39.41,39.06,38.73,38.44,38.16,37.92,37.71,37.49,37.28,37.07,36.87,36.69,36.57,36.47,36.38,36.33,36.31,36.3,36.29,36.27,36.26,36.25,36.27,36.32,36.39,36.49,36.62,36.75,36.92,37.11,37.29,37.51,37.75,38.0,38.28,38.56,38.87,39.22,39.61,40.02,40.41,40.82,41.26,41.74,42.21,42.71,43.24,43.79,44.35,44.94,45.55,46.19,46.86,47.57,48.27,48.98,49.73,50.47,51.23,52.05,52.9,53.74,54.6,55.49,56.39,57.29,58.2,59.11,60.01,60.92,61.86,62.8,63.77,64.74,65.71,66.64,67.55,68.47,69.39,70.31,71.24]; TR=[0.25+2*i for i in range(len(RAY))]
heart=Polygon([(r*math.cos(math.radians(a)),r*math.sin(math.radians(a))) for a,r in zip(TR,RAY)])
head=Polygon([(-1.4,-106.2),(5,-110.6),(13,-115.3),(16.5,-116.2),(20,-115.3),(24.2,-98),(27.8,-84.5),(24.8,-83.5)]+arc((20.9,-82.8),3.9,-10,-170)+[(17,-83.5),(9.6,-17.5),(-4.4,-19.5),(10.4,-95)]+arc((4.7,-98.4),6.2,0,-128)).buffer(0)      # 2A16
scythe=Polygon([(-3,-145.5),(-25.5,-125),(-34.5,-116.5),(-40.5,-110.5),(-47,-101.5),(-51,-94.5),(-54,-87),(-56.5,-79),(-57.7,-71),(-58.4,-69.4),(-62.6,-70.7),(-62.3,-76),(-60.5,-87),(-57.5,-96),(-51.5,-108),(-45,-118),(-38,-125),(-11.5,-154)])      # 4U2
def cog(a,b,L,c,p,r0): return brentq(lambda w: np.hypot(*(rt(c,p,w)-a))-L,*b)
# ---- the paper's arms
def bell(th):
    c=rotate(heart,-th,origin=(0,0)); f=lambda b: Point(rt(V,B,b)).distance(c)-R3V
    if f(0)>=0: return 0.
    x=np.arange(0,45,1.); y=[f(q) for q in x]; i=[i for i in range(len(x)-1) if y[i]<0<=y[i+1]][-1]; return brentq(f,x[i],x[i+1],xtol=1e-5)
def swing(b,L): s=rt(PS,B,b); return brentq(lambda q: np.hypot(*(rt(V7,D,-q)-s))-L,-20,135,xtol=1e-6)
HIT=brentq(lambda q: rt(F0,D,-q)[0]-RF-FACE,60,110); drawn=np.hypot(*(V7-PS))
N=1440; TH=np.arange(N)/4; bb=A([bell(t) if t<125 else 0. for t in TH]); top=bb.max()
print('paper: the arms must swing',round(HIT,2),'degrees for the roller to meet the type; his parts swing them',round(swing(top,drawn),2),'(rod',round(drawn,1),'mm)')
J2=brentq(lambda L: swing(top,L)-(HIT+.02),drawn-4,drawn+4); REST=-.35      # OURS: the rod set so that the paper just meets the type, and a third of a degree more room below, so that the pawl surely clicks
b0=brentq(lambda b: swing(b,J2)-REST,-3,5); bb=np.maximum(bb,b0); al=A([swing(b,J2) for b in bb]); print('rod set to',round(J2,2),'; rises from',TH[np.argmax(al>REST+1e-4)],'highest at',TH[al.argmax()],'back at',TH[np.nonzero(al>REST+1e-4)[0][-1]+1])
FP=A([rt(F0,D,-q) for q in al]); gapP=FP[:,0]-RF-FACE; low=np.abs(FP[:,1]-TYPE[1])
# ---- the ink arm
def push(th):
    h=rotate(head,-th,origin=(0,0)); f=lambda b: rotate(scythe,b,origin=tuple(K)).intersection(h).area>.01
    if not f(0): return 0.
    hi=next(b for b in np.arange(.5,45,.5) if not f(b)); lo=hi-.5
    for _ in range(9): m=(lo+hi)/2; lo,hi=(m,hi) if f(m) else (lo,m)
    return hi
us=A([push(t) if 20<t<70 else 0. for t in TH]); LP0=np.hypot(*(C1-A4)); arm1=lambda u,L: brentq(lambda w: np.hypot(*(rt(C1,K1,w)-rt(A4,K,u)))-L,-20,110,xtol=1e-6)
W0=brentq(lambda w: rt(J3,K1,w)[0]-RJ-FACE,20,80); w1=arm1(us.max(),LP0); print('ink: the arms must turn',round(W0,2),'; his turn them',round(w1,2),'; the roller stops',round(rt(J3,K1,w1)[0]-RJ-FACE,2),'mm from the type')
LP=brentq(lambda L: arm1(us.max(),L)-(W0+.15),LP0-3,LP0+3); w_=arm1(0,LP); wk=A([arm1(u,LP) if u>0 else w_ for u in us]); IP=A([rt(J3,K1,w) for w in wk]); gapI=IP[:,0]-RJ-FACE; print('link P set from',round(LP0,2),'to',round(LP,2),'mm; at rest the roller moves',round(np.hypot(*(IP[0]-J3)),2))
pas=np.hypot(*(IP-FP).T)-RJ-RF; k=pas[TH<72].argmin(); print('ink roller touches the type at',TH[gapI<=.02],'; the two rollers pass each other at',TH[k],'with',round(pas[k],2),'mm between them'); assert pas.min()>.5
# ---- the feed: ratchet 2I (60 teeth), its two pawls, the release cam 7c on the arm. Angles as on A/172 at rest, about D
NT=60; pol=lambda r,a: (D[0]+r*math.cos(math.radians(a)),D[1]+r*math.sin(math.radians(a)))
wheel=Polygon([q for i in range(NT) for q in (pol(40.5,23.5+6*i),pol(43.3,23.5+6*i+4.55))]).difference(Point(D).buffer(20,48))      # root, slope, tip, steep side
E5,E7=A([419.5,102.]),A([432.,44.])
tooth5=Polygon([(417.6,69.35),(423.6,69.35),(423.6,95),(416.6,94.4),(419.6,73.)]); lift5=Polygon([(418.5,64.1),(423.5,64.3),(423.5,71),(417.3,71),(417.3,69.7)])      # 5v in the ratchet's plane, 5c in the cam's
tooth3=Polygon([(408.9,18.3),(407.4,22.9),(416.2,23.1),(424.,37.8),(430,38),(431.,33.),(420.,17.),(416.8,16.9)])
cam7=Polygon([pol(20,27.4),pol(38.9,27.4)]+[pol(38.9+(44.3-38.9)*i/6,27.4+6.2*i/6) for i in range(1,7)]+arc(D,44.3,34.6,119,24)+[pol(20,119)])
def feed(al,rest5=0.):
    """rho: how far the ratchet stands from its place at rest, upwards. The take-up spring holds it against the arm's own pawl (3I), so it goes along with the arm until the fixed pawl 5L catches it"""
    n=len(al); st=int(np.argmax(al>al[0]+1e-6))-1; rho=A([0.]*n); g5=A([0.]*n); g3=A([0.]*n); got=None; step=0
    turn=lambda g,a: rotate(g,a,origin=tuple(D))
    near5,near3=wheel.intersection(Point(D).buffer(60)),wheel; hit5=lambda p,g: rotate(tooth5,-p,origin=tuple(E5)).intersection(g).area>.003      # pawls: plus = away from the ratchet
    prev=al[0]; lv5=0.; r=base=0.
    def least(f,hi=30):
        if not f(0): return 0.
        a,b=0.,.25
        while f(b): a=b; b+=.25; assert b<hi,'pawl cannot get out'
        for _ in range(7): m=(a+b)/2; a,b=(m,b) if f(m) else (a,m)
        return b
    P5=lambda p: -p                                            # pawl 5L goes clockwise (to the right) to leave the ratchet
    for i in range(st,st+2*n):                                  # two turns: the first settles the wheel on its pawl, the second is kept
        if i==st+n: r-=base; base=0.; step=0; got=None
        k=i%n; a=al[k]; sub=np.linspace(prev,a,max(2,int(abs(a-prev)/.1)+1))[1:]
        for q in sub:
            c=turn(cam7,-(q)).intersection(box(405,55,440,80)); up=least(lambda p: rotate(lift5,p,origin=tuple(E5)).intersection(c).area>.003)
            want=q+base                                        # where the arm's own pawl holds the ratchet
            if want>r: r=want                                  # upwards: 3I pushes the steep side
            else:                                              # downwards: goes along unless 5L stands in its way
                w1=max(want,r-.12); g=turn(wheel,-w1).intersection(box(405,55,440,80)); f=lambda p: rotate(tooth5,p,origin=tuple(E5)).intersection(g).area>.004
                p=least(f) if f(up) else up
                if p-max(up,lv5)>.45: got=got if got is not None else round(float(q),2); r=r      # it would have to jump out: the steep side has met the pawl, and the ratchet stays
                else: r=w1; up=max(up,p)
            lv5=up
        rel=r-a
        # 3I clicks into the next gap once a whole tooth has passed
        if rel-base>=360/NT-1e-6: base+=360/NT; step+=1
        g=turn(wheel,-(rel)).intersection(box(395,5,435,45)); g3[k]=least(lambda p: rotate(tooth3,p,origin=tuple(E7)).intersection(g).area>.02) if abs(rel-base)>.02 else 0.
        rho[k]=r; g5[k]=lv5; prev=a
    return rho,g5,g3,step,got

if len(sys.argv)>1:                                            # faults: the arms stop too high, or the release cam lets the pawl in too late
    for name,rest in (('as built',al),('arms come to rest a degree too high',np.maximum(al,1.)),('arms come to rest five degrees too high',np.maximum(al,5.))): print(name,'-> teeth clicked',feed(rest)[3])
    sys.exit()
rho,g5,g3,step,got=feed(al); st=int(np.argmax(al>al[0]+1e-6))-1; rho[:st+1]-=360/NT; print('feed: the pawl catches the ratchet when the arms have',round(float(rho[-1]),2),'degrees to go; teeth clicked per turn',step,'; pawls lift at most',g5.max().round(1),g3.max().round(1)); assert step==1
adv=rho-al; line=math.radians(360/NT)*RD; print('one line of paper',round(line,2),'mm')
# ---- the path of the paper, fixed to the arms, as they stand at rest: from the top of the drum, round the roller, back to the take-up drum
rd,rf=RD+.15,RF; d=F0-DR; L=np.hypot(*d); al0=math.atan2(d[1],d[0]); g=math.acos((rd+rf)/L); t1=al0-g; pA=DR+rd*A([math.cos(t1),math.sin(t1)]); pB=F0-rf*A([math.cos(t1),math.sin(t1)])
e=D-F0; Le=np.hypot(*e); ae=math.atan2(e[1],e[0]); h=math.acos((rf-rd)/Le); t2=ae+h; t2=t2 if math.sin(t2)<0 else ae-h; pC=F0+rf*A([math.cos(t2),math.sin(t2)]); pD=D+rd*A([math.cos(t2),math.sin(t2)])
b1=math.degrees(t1)+180; b2=math.degrees(t2); 
while b2>b1: b2-=360
if b1-b2>360: b2+=360
path=[tuple(DR+rd*A([math.cos(math.radians(q)),math.sin(math.radians(q))])) for q in np.linspace(math.degrees(t1)-60,math.degrees(t1),16)]+[tuple(pB)]+arc(F0,rf,b1,b2,40)[1:]+[tuple(p) for p in np.linspace(pC,pD,12)[1:]]+arc(D,rd,b2,b2-190,44)[1:]
sl=np.r_[0,np.cumsum(np.hypot(*np.diff(A(path),axis=0).T))]; cs=rt(TYPE,D,HIT); at=int(np.argmin([np.hypot(*(A(q)-cs)) for q in path])); print('paper',round(sl[-1]),'mm in sight; printed',round(sl[at]),'mm along; nearest point',round(float(np.hypot(*(A(path[at])-cs))),2),'mm'); assert np.hypot(*(A(path[at])-cs))<1.5
# ---- ink feed. OURS after the museum: he shows no drive for these rollers. An eccentric on the cam shaft, a rod, a pawl and a wheel of 40 teeth on the ink pot roller
EC,LV=6.,A([0,38.]); q0=A(L1)+LV; rod=np.hypot(*q0); lev_=A([brentq(lambda w: np.hypot(*(rt(q0,A(L1),w)-EC*A([math.cos(math.radians(-t)),math.sin(math.radians(-t))])))-rod,-25,25) for t in TH]); print('ink pot lever swings',np.ptp(lev_).round(1),'degrees: one tooth of 9')
rel=lev_-lev_.min(); ip=np.zeros(N); k0=int(lev_.argmin()); 
for i in range(k0+1,k0+N+1): k=i%N; ip[k]=max(ip[(i-1)%N] if i>k0+1 else 0,min(9.,rel[k]-(np.ptp(lev_)-9.)))
ip[:k0+1]-=9.; pin5=A(L1)+A([0,28.]); wh=lambda a: rotate(Polygon([(L1[0]+q*math.cos(math.radians(9*i+e)),L1[1]+q*math.sin(math.radians(9*i+e))) for i in range(40) for q,e in ((15.,0),(17.2,-7.))][::-1]).buffer(0),a,origin=L1)
tipA=52.; tt=lambda q,a: (L1[0]+q*math.cos(math.radians(a)),L1[1]+q*math.sin(math.radians(a))); pawlP=Polygon([tt(15.3,tipA),tt(17.6,tipA-8),tt(22,tipA-6),(pin5[0]+3,pin5[1]-1),(pin5[0]-2,pin5[1]+3),tt(19.5,tipA+9)]).buffer(0)
def lifted(d):
    g=wh(d); q=0.
    while rotate(pawlP,q,origin=tuple(pin5)).intersection(g).area>.005:
        q+=.5; assert q<60
    return q
off0=min(np.arange(0,9,.25),key=lambda o: (lifted(o)>0,abs(o-4))); 
# ---- parts as (y to the front, z up), about their own pins, or in place
rings=lambda g: [[[round(float(a),3),round(-float(b),3)] for a,b in r.coords[:-1]] for r in [shapely.geometry.polygon.orient(g).exterior,*g.interiors]]
polys=lambda g,c=(0,0): [rings(q) for q in (lambda g: g.geoms if hasattr(g,'geoms') else [g])(translate(g,-c[0],-c[1]).buffer(0)) if q.area>.5]
hub=lambda g,c,r,b: g.union(Point(c).buffer(r,32)).difference(Point(c).buffer(b,32)); bar=lambda a,b,w1,w2: Polygon([tuple(p) for n in [(lambda v: A([-v[1],v[0]])/np.hypot(*v))(A(b)-A(a))] for p in (A(a)+n*w1,A(b)+n*w2,A(b)-n*w2,A(a)-n*w1)])
inner=[q for q in K0['cams']['2A4'][0][1:]]; cam4=heart
for q in inner: cam4=cam4.difference(Polygon([(x,-y) for x,y in q]))
P_={}
P_['cam4']=polys(cam4); P_['cam16']=polys(hub(head,(0,0),20,14.45))
P_['bellA']=polys(hub(hub(bar(V,B,7,10),B,15,10),V,9.5,6.15),B); P_['bellB']=polys(hub(hub(bar(PS,B,8,12),B,15,10),PS,11.8,5.55),B); P_['bellroll']=polys(Point(V).buffer(R3V,48).difference(Point(V).buffer(6.15,32)),B)
P_['armC']=polys(hub(hub(bar(V7,D,8,11),D,24,11.15),V7,11.5,5.55),D)
arms=hub(hub(hub(bar(D,DR,20,12).union(bar(DR,F0,7.5,7.5)),D,25,11.15),DR,14.7,6.05),F0,11.2,6.1); P_['arm']=polys(arms,D); P_['release']=polys(cam7.difference(Point(D).buffer(20,48)),D)
P_['stop']=polys(bar(D,(360.25,132.5),8,3.6).difference(Point(D).buffer(24,48)),D); P_['ballarm']=polys(bar(D,(411,110),7,6).difference(Point(D).buffer(24,48)),D)
coil=[(lambda r,a: (D[0]+r*math.cos(a),D[1]+r*math.sin(a)))(23.05+(34.55-23.05)*i/384,2*math.pi*7*i/384) for i in range(385)]; P_['coil']=polys(LineString(coil).buffer(.35,cap_style='flat',join_style='round'),D)      # clock spring 3G (A/165 fig. 7): he draws its innermost and outermost turns; seven turns in all are ours
P_['ratchet']=polys(wheel,D); 
def gear(c,rp,n,bore,ph):
    q=[]; 
    for i in range(n):
        for t,hh in ((-.27,-2.4),(-.235,0),(-.14,1.75),(.14,1.75),(.235,0),(.27,-2.4)): a=math.radians(360/n*(i+t)+ph); q.append((c[0]+(rp+hh)*math.cos(a),c[1]+(rp+hh)*math.sin(a)))
    return Polygon(q).difference(Point(c).buffer(bore,48))
line_=math.degrees(math.atan2(*(DR-D)[::-1])); rp=np.hypot(*(DR-D))/2-.04; P_['gearD']=polys(gear(D,rp,54,20,line_),D); P_['gearE']=polys(gear(DR,rp,54,6.05,line_+180+180/54),DR)
P_['pawl5']=polys(hub(tooth5.union(bar((420,95),E5,3.5,5)),E5,6.6,3.7),E5); P_['pawl5c']=polys(lift5,E5); P_['pawl3']=polys(hub(Polygon([(408.9,18.3),(407.4,22.9),(416.2,23.1),(424.,37.8),(430,38),(430.1,34.2),(416.3,16.6)]),E7,6.4,3.4),E7)      # its back without the spring's foot, which was read as part of it before
# the leaf springs 5E and 3H (A/165 fig. 6 and A/172 agree): foot, leaf about its own root, the pin it bears on. From the pawl's pin, to the front and down
from_=lambda pts,c: [(x+c[0],y+c[1]) for x,y in pts]; strip=lambda pts: LineString(pts).buffer(.4,cap_style='flat',join_style='round')
F5,F7=(4.35,-21.6),(-7.7,-17.6); PIN5,PIN7=(7.35,7.2,1.8),(10.9,2.8,1.75)
P_['foot5']=polys(Polygon([(4.1,-32),(5.8,-32),(5.8,-22.9),(4.9,-22.2),(4.7,-21.3),(4.1,-20.8)])); P_['leaf5']=polys(strip([F5,(4.6,-19),(6.3,-6.4),(8.1,1.4),(9.6,7.1),(10.4,10.1)]),F5)
P_['foot3']=polys(Polygon([(-14.6,-25.9),(-12.7,-27.4),(-7.,-20.3),(-7.4,-18.6),(-7.2,-17.4),(-7.9,-17.2)])); P_['leaf3']=polys(strip([F7,(-.2,-9.9),(7.3,-3.75),(14.25,3.)]),F7)
def follows(foot,pin): c=A(pin[:2]); r=c-A(foot); L=np.hypot(*r); n=A([-r[1],r[0]])/L; v=A([-c[1],c[0]]); return float(n@v/L)      # when the pawl turns by one degree, its spring bends back by this much
print('springs bend',round(follows(F5,PIN5),3),round(follows(F7,PIN7),3),'degrees for each degree of their pawls; pin and leaf apart',[round(strip(q).distance(Point(p[:2]))-p[2],2) for q,p in (([F5,(4.6,-19),(6.3,-6.4),(8.1,1.4),(9.6,7.1),(10.4,10.1)],PIN5),([F7,(-.2,-9.9),(7.3,-3.75),(14.25,3.)],PIN7))],'mm')
P_['hook']=polys(hub(Polygon([(318.8,109.7),(362,109.7),(385,113),(400,120),(409,123),(418,120.5),(421.5,114.5),(420,109)]+arc(E5,8.4,70,280,12)+[(428,95),(433,107),(433,117),(427,127),(418,132.5),(409,133.6),(398,131),(385,125),(370,122.2),(318.8,122.2)]).buffer(0),E5,8.4,3.7))
P_['scythe']=polys(hub(scythe,K,11.2,7.15),K); P_['fork']=polys(hub(hub(bar(K,A4,5.6,3.6),K,11.2,7.15),A4,6.8,3.15),K); P_['horn']=polys(hub(hub(bar((-3.6,-181.3),K,4,6),K,11.2,7.15),(-3.6,-181.3),6.7,3.05),K)
P_['inkarm']=polys(hub(hub(bar(K1,J3,5.2,4),K1,12.3,8.05),J3,8.6,4.95),K1); P_['inkcrank']=polys(hub(hub(bar(K1,C1,7,4.5),K1,12.3,8.05),C1,6.8,3.15),K1)
P_['inkbath']=polys(shapely.union_all([LineString([(449.0,-168.6),(461.5,-186)]).buffer(.9),LineString([(441.5,-184),(459.5,-184)]).buffer(.05)])); P_['inkcover']=polys(LineString([(411.5,-185.3),(413,-186.3),(415,-185.9)]+[(418,-188.4),(424,-192),(432,-194.6),(441,-195.4),(450,-194.2),(458,-190.6),(463,-187)]).buffer(.7)); P_['inkcheek']=polys(Polygon([(446,-172)]+arc(L1,19.9,-5,-80,10)+[(434,-191),(450,-191.5),(461,-186)]))
ear=lambda g: g
P_['potwheel']=polys(wh(off0).difference(Point(L1).buffer(6.05)),L1); P_['potlever']=polys(hub(hub(bar(L1,q0,5,4),L1,9,6.05),q0,6,3.05),L1); P_['potpawl']=polys(hub(pawlP,pin5,3.6,1.8),pin5)
pl=A([lifted(off0-((lev_[i]-lev_.max())-(ip[i]-9.*(ip[i]>4.5)))) for i in range(0,N,3)]); pl=np.interp(np.arange(N),np.arange(0,N,3),pl); print('ink pot pawl lifts at most',pl.max())
f5=lambda a: [round(float(v),4) for v in a]
json.dump(dict(hit=HIT,rest=REST,bell=f5(bb),arm=f5(al),scythe=f5(us),ink=f5(wk),rho=f5(rho),pawl5=f5(g5),pawl3=f5(g3),adv=f5(adv),gapPaper=f5(gapP),gapInk=f5(gapI),lever=f5(lev_),potpawl=f5(pl),pot=f5(ip),teeth=NT,line=line,drum=RD,ecc=EC,rod=rod,J2=J2,P=LP,
  at={k:[round(float(v[0]),3),round(-float(v[1]),3)] for k,v in dict(B=B,V=V,s=PS,D=D,v7=V7,E=DR,F=F0,K=K,a4=A4,K1=K1,c=C1,J=J3,K3=K3,J5=J5,L1=L1,e5=E5,e7=E7,q=q0,pp=pin5,spring=(-117.,-181.3),horn=(-3.6,-181.3),ball=(411.5,110.5)).items()},
  r=dict(roller=R3V,F=RF,J=RJ,drum=RD,K3=19.2,J5=19.6,L1=19.35),path=[[round(float(a),3),round(-float(b),3)] for a,b in path],along=f5(sl),press=float(sl[at]),spring5=dict(foot=F5,pin=PIN5,bend=follows(F5,PIN5)),spring3=dict(foot=F7,pin=PIN7,bend=follows(F7,PIN7)),polys=P_),open(os.path.join(W,'printer-paper.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
