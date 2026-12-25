"""The plaster trays, their table, and the control that moves them (t-152): writes web/printer-table.json. Shapes and contacts of the control: table_ctl.py. Sheets A/147, A/163, A/166. python -X utf8 printer_table.py"""
import json,os,sys,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from table_ctl import *; import table_ctl as K
WEB=os.path.join(os.path.dirname(os.path.abspath(__file__)),*(['..']*5),'artifacts','de2-clean','web')
f3=lambda a: [round(float(v),3) for v in np.ravel(a)]
# ---- the cams. Lever 5E3 is to move the bar 13/16 in (Swade p. 111). As read, his nose gives 23 mm: it is taken down to suit. The dip of the second cam is then cut to fit. OURS
STROKE=20.64; TH=np.arange(0,360,.25); want=np.degrees(STROKE/HEAD)
def nose(d): return n_.difference(Point(0,0).buffer(140).difference(Point(0,0).buffer(np.hypot(38.2,124.)-d,128)))
def up(c,t): q=cam(c,t); f=lambda s: hit(rotate(E2,s,origin=tuple(E5)),q); return -bis(f,-7.,1.) if f(1.) else -1.
lo,hi=0.,5.
for _ in range(12): m=(lo+hi)/2; lo,hi=(m,hi) if max(up(nose(m),t) for t in np.arange(11,16.5,.5))>want else (lo,m)
cut=hi; cN=nose(cut); s0=up(cN,180); sw=np.array([up(cN,t) if t<34 or t>350 else s0 for t in TH]); sw=np.maximum(sw,0.); e_=HEAD*np.radians(sw)
print('nose taken down',round(cut,2),'mm; bar goes',e_.max().round(2),'mm, out from',TH[np.argmax(e_>.05)],'most at',TH[np.argmax(e_)],'back at',TH[np.nonzero(e_>.05)[0].max()],'| he writes: moved in 2 units, backed 2 = 14.4 and 28.8')
foot=E1.intersection(box(-170,600,-100,720)); P0=np.array(foot.exterior.coords)-C4; P0=np.concatenate([P0[:-1]+(P0[1:]-P0[:-1])*f for f in np.linspace(0,1,40,endpoint=False)]); M=3600; rad=np.full(M,R0)
for t,s in zip(TH,sw):
    c,q=np.cos(np.radians(-s-.05)),np.sin(np.radians(-s-.05)); v=P0+C4-E5; x=v[:,0]*c-v[:,1]*q+E5[0]-C4[0]; y=v[:,0]*q+v[:,1]*c+E5[1]-C4[1]; a=np.arctan2(y,x)+np.radians(t); np.minimum.at(rad,np.round(a/2/np.pi*M).astype(int)%M,np.hypot(x,y))
rad=np.minimum(rad,np.minimum(np.roll(rad,1),np.roll(rad,-1)))-.02; aa=np.arange(M)*2*np.pi/M; cM=Polygon(np.c_[rad*np.cos(aa),rad*np.sin(aa)]).buffer(0).simplify(.01); dip=np.nonzero(rad<R0-1)[0]*360/M; print('second cam dips from',dip.min().round(1),'to',dip.max().round(1),'degrees; he draws it from',round(a4,1),'to',round(a3,1))
for t in range(0,360,3): assert not hit(rotate(E1,-np.interp(t,TH,sw),origin=tuple(E5)),cam(cM,t)),('second cam catches',t)
# ---- pegs, trips, rockers
G2=np.arange(0,45,.25); pegL=[pushed(topL,B6,PEGv,e) for e in G2]; pegC=[pushed(topC,B5,PEGo,f) for f in G2]
es=np.arange(0,22,1.5); ph=np.arange(0,17,1.); tA=[[trip(TA,PV,RA,WW,1,e,p) for p in ph] for e in es]; tB=[[trip(TB,PV2,RB,UU,1,e,p) for p in ph] for e in es]
relA,relB=letgo(TA,PV,1,L2),letgo(TB,PV2,1,L3p)
lugsF=[box(115.6,184,124.2,195),box(134.4,184,143.,195)]; tipB=RB.intersection(box(110,180,150,197)); push_=[]
for p in ph: r=turned(tipB,-p,UU); push_.append([bis(lambda f: hit(translate(lugsF[0],-f,0),r),30,-10) if p>-1 else 0,bis(lambda f: hit(translate(lugsF[1],-f,0),r),-10,30)])
push_=np.array([[a,b] for a,b in push_]); print('upper bar against lower at tilts 0, 7, 14:',push_[[0,7,14]].round(2).tolist())
wall=box(138.3,199,150,222); z0=bis(lambda q: hit(turned(RB,q,UU),wall),-3.,5.); print('pad reaches the wall at',round(z0,2))
print('catches: line free at',round(freeL,2),'column',round(freeC,2),'; pegs give',round(np.interp(e_.max(),G2,pegL),2),'and at 41 mm',round(np.interp(41,G2,pegC),2),'at 21.5',round(np.interp(21.5,G2,pegC),2))
# ---- pattern wheels. Line: 50 teeth faces, 6.8 degrees. Column: two
LINES=50; END3=G*(LINES-1); N1=N['K1']; COL=155.; END6=COL/(r_(N1)*np.pi/180); print('line wheel turns',END3,'column wheel',round(END6,2))
def pattern(faces,s): return U([hub((0,0),R2)]+[tooth(a,s) for a in faces])
facesL=[fL-G*k for k in range(53)]; facesC=[fC+a for a in (0,END6)]; WL=pattern(facesL,1); WC=pattern(facesC,-1)
def rides(hook,c,W,s,back):                                  # catch lifted by a wheel wound back past it
    out=[]
    for a in back: w=translate(rotate(W,s*a,origin=(0,0)),*c); f=lambda q: hit(turned(hook,-q,B6 if s>0 else B5),w); out.append(0. if not f(0) else bis(f,9.,0.))
    return out
ride=rides(hookL,H3,WL,1,G*20+np.linspace(0,G,35)); print('wound back, the teeth lift the catch by up to',round(max(ride),2),'degrees')
def holds(hook,piv,c,W,s,a0,sg=-1):                          # for each swing of a catch: where a face near it comes to rest, from the place a0
    out=[]
    for q in np.arange(0,16,.25):
        h=turned(hook,sg*q,piv); f=lambda a: hit(translate(rotate(W,s*a,origin=(0,0)),*c),h); a=a0
        if f(a0): out.append(None if q else 0.); continue      # already through
        while a<a0+(G if s>0 else 90) and not f(a): a+=.1
        out.append(round(float(bis(f,a-.1,a) if a<a0+(G if s>0 else 90) else 999.),3))
    return out
one=lambda s,f: pattern([f],s)
hL=holds(hookL,B6,H3,one(1,fL),1,-1.); hC=holds(hookC,B5,H6,one(-1,fC),-1,-1.); h2L=holds(secL,B6,H3,one(1,aL-dL),1,-1.); h2C=holds(secC,B5,H6,one(-1,aC+dC),-1,-1.)
print('main catch holds the face at',hL[:20]); print('second',h2L[:30]); print('column',hC[:24],h2C[:30])
# ---- gears
def gear(n,ph=0,bore=0,ad=.29,dd=.36): r=r_(n); u=360/n; q=[]; [q.extend(polar(R,ph+(i+k)*u) for k,R in ((-.31,r-dd*P4),(-.235,r-.1*P4),(-.13,r+ad*P4),(.13,r+ad*P4),(.235,r-.1*P4),(.31,r-dd*P4))) for i in range(n)]; return Polygon(q).difference(hub((0,0),bore)) if bore else Polygon(q)
def rack(x0,x1,y,sg,deep,at): i0,i1=np.ceil((x0-at)/P4-.2),np.floor((x1-at)/P4+.2); t=[Polygon([(at+(i+k)*P4,y+sg*h) for k,h in ((-.31,.36*P4),(-.235,.1*P4),(-.13,-.29*P4),(.13,-.29*P4),(.235,.1*P4),(.31,.36*P4))]) for i in np.arange(i0,i1+1)]; return U([box(x0,min(y+sg*.35*P4,y+sg*deep),x1,max(y+sg*.35*P4,y+sg*deep)),*t]).intersection(box(x0,y-60,x1,y+60))
def mesh(n1,p1,c1,n2,c2):                                    # the phase that puts a gap of wheel 2 where wheel 1 has a tooth
    a=np.degrees(np.arctan2(*(A(*c2)-A(*c1))[::-1])); f=((a-p1)/(360/n1))%1; return a+180+(f+.5)*360/n2
pW=mesh(N['B3'],0,H3,N['W4'],AX); pS=mesh(N['W4'],pW,AX,N['S2'],C4); pU=mesh(N['B3'],0,H3,N['U7'],A7); pM=mesh(N['W4'],pW,AX,N['M2'],M2); p6=mesh(N['M2'],pM,M2,N['B3'],H6)
for n1,p1,c1,n2,p2,c2,w in ((42,0,H3,71,pW,AX,'line-idler'),(71,pW,AX,52,pS,C4,'idler-shaft'),(42,0,H3,42,pU,A7,'line-trays'),(48,pM,M2,42,p6,H6,'column pair')):
    v=[]
    for a in np.arange(0,360/n1,360/n1/8): v.append(translate(gear(n1,p1+a),*c1).intersection(translate(gear(n2,p2-a*n1/n2),*c2)).area)
    print('teeth',w,'most overlap',round(max(v),4),'mm2'); assert max(v)<.02
yR=A7[1]-r_(N['S5'])-j; yr=A7[1]-r_(N['R5'])-j; Y1=355.; yK=Y1-r_(N1)-j       # pitch lines of the racks
# ---- parts to be drawn. Outline about its own axis (x to the front, z up); then from where to where along the engine. mv: what moves it
rings=lambda q: [[[round(float(a),2),round(float(b),2)] for a,b in r.coords[:-1]] for r in [shapely.geometry.polygon.orient(q).exterior,*q.interiors]]
def polys(q,o=(0,0)): q=shapely.transform(shapely.simplify(q,.02),lambda v: np.c_[v[:,0]-o[0],o[1]-v[:,1]]); return [rings(x) for x in (q.geoms if hasattr(q,'geoms') else [q]) if x.area>.4]
PARTS=[]; E_=(0.,0.)
def part(name,note,mat,shape,x,mv='fixed',o=E_,src=''): PARTS.append(dict(name=name,note=note,mat=mat,p=polys(shape,o),x=[round(min(x),2),round(max(x),2)],mv=mv,o=[float(v) for v in o],src=src))
cp=lambda a,b: (-885.5-b,-885.5-a); ce=lambda a,b: (-997+a,-997+b); te=lambda a,b: (-832+a,-832+b); ring=lambda r,b: hub((0,0),r).difference(hub((0,0),b)); sh=lambda g,c: translate(g,-c[0],-c[1])
def put(name,note,mat,shape,x,mv,o,src='A/166'): part(name,note,mat,translate(shape,*o),x,mv,o,src)      # shape given about its own axis
DOWN=[]; along=lambda c: -885.5-c
def down(name,note,mat,shape,y,mv='fixed',o=E_,src='A/166'):  # a part that stands upright: outline in (along the engine, to the front), from y[0] down to y[1]
    q=shapely.transform(shapely.simplify(shape,.02),lambda v: np.c_[v[:,0],v[:,1]-o[0]]); DOWN.append(dict(name=name,note=note,mat=mat,p=[rings(x) for x in (q.geoms if hasattr(q,'geoms') else [q])],y=[round(min(y)-float(o[1]),2),round(max(y)-float(o[1]),2)],mv=mv,o=[float(v) for v in o],src=src))
cut_=lambda c,r,a=45,w=1.5: hub(c,r).difference(rotate(box(c[0]-r-1,c[1]-w/2,c[0]+r+1,c[1]+w/2),a,origin=tuple(c)))
def screw(name,note,c,r,x0,x1,sh,x2,mv='fixed',o=E_,a=45,src='A/166'):      # a slotted screw along the engine: head from x0 (its outer face) to x1, shank of radius sh on to x2
    m=x0+(x1-x0)*.45; part(name,note,'steel',cut_(c,r,a),(x0,m),mv,o,src); part(name,'','steel',hub(c,r),(m,x1),mv,o,src); part(name,'','steel',hub(c,sh),(x1,x2),mv,o,src)
S='The long shaft under the engine carries these two cams. Once a turn they rock a lever.'
put('Cam that pushes the bars',S,'steel',cN.difference(hub((0,0),15.05)),ce(193,201.5),'cam',C4); put('Cam that brings them back',S,'steel',cM.difference(hub((0,0),15.05)),ce(206,214.5),'cam',C4)
for a,b,r in ((186,193,22.2),(201.5,206,22.2),(214.5,248,21.6)): put('Cam that brings them back','','steel',ring(r,15.05),ce(a,b),'cam',C4)      # one hub for both, pinned to the shaft: A/163 shows the pin, A/166 the left end
def crosspin(name,note,at,r,h,turn_,mv,o,src):                 # a round pin across a shaft: five slices
    for k in range(-2,3): d=k*.4*r; part(name,note if k==0 else '','bright',translate(rotate(box(-h,-np.sqrt(r*r-d*d),h,np.sqrt(r*r-d*d)),turn_,origin=(0,0)),*o),(ce(at,at)[0]+d-.2*r,ce(at,at)[0]+d+.2*r),mv,o,src)
crosspin('Pin of the two cams','',222,5.6,21.75,0,'cam',C4,'A/163')
for n,g,x in (('Lever of the bars',U([E3,hub(E5,13.)]).difference(hub(E5,7.4)),(122,131)),('Lever of the bars',U([E2,hub(E5,12.6)]).difference(hub(E5,7.4)),(193.4,201)),('Lever of the bars',U([E1,hub(E5,12.6)]).difference(hub(E5,7.4)),(206.4,214))): part(n,'The cams rock it, and its long arm slides the lower bar 13/16 inch to the back and home again.','steel',g,ce(*x) if x[0]>150 else cp(32,41),'lever',E5,'A/166')
put('Lever of the bars','','steel',ring(11.5,7.4),(cp(41,41)[0]+9.2,ce(214,214)[0]),'lever',E5)
rk_='He drew two of these rockers. While its foot is free it only goes along with the bar. When an arm of the pattern wheel stands behind its foot, it tips.'
wide=[box(-160,201,-55,220).difference(box(-148.8,190,-130.3,230)).difference(box(-106,190,-67.,230)),box(90,201,148,220).difference(slots[2])]
EAR=(52.9,165.3); part('Lower bar','','steel',U([box(p,184.6,q,201.2) for p,q in ((-349,-333),(-38,-21.5),(44.5,61.3),(359,375.5))]),cp(29.5,43.5),'e',E_)      # the guides E are square loops: the upper bar lies in them
part('Keeper pin of the upper bar','It passes over the upper bar, so that it cannot lift out of its guides.','bright',hub(EAR,3.15),cp(20,53.5),'e',E_,'A/166'); part('Keeper pin of the upper bar','','bright',hub(EAR,6.9),cp(51.5,54.5),'e',E_); part('Keeper pin of the upper bar','','bright',hub(EAR,5.4),cp(19,22),'e',E_)
for c in (UU,WW): part('Pin of a rocker','The rocker hangs on it, between two ears of the lower bar.','bright',hub(c,5.1),cp(21,52.5),'e',E_,'A/166')
part('Lower bar','The lever slides it once every turn. Its peg lets the lines go.','steel',bar.difference(U(slots)),cp(29.5,43.5),'e',E_,'A/166')
for a,b in ((22,29.5),(43.5,51.5)): part('Lower bar','','steel',U([box(-160,201,-55,220),box(90,201,148,220),*[box(p,168,q,220.) for p,q in ((-349,-333),(-38,-21.5),(359,375.5))],box(44.5,165.3,61.3,220.).union(hub(EAR,8.4)).difference(hub(EAR,3.2)),*[Polygon([(c[0]-10,219),(c[0]+10,219),(c[0]+7,262),(c[0]-7,262)]).union(hub(c,11)).difference(hub(c,5.2)) for c in (UU,WW)]]),cp(a,b),'e',E_)
part('Upper bar','The rocker takes it along. At the foot of a page it is thrown twice as far, and then it lets the next column go and starts the winding back.','brass',barF.difference(U([box(-90,150,-60,168.4)])),cp(31,42),'f',E_,'A/166')
for g,c,m,n in ((RB,UU,'rockB','Line rocker'),(RA,WW,'rockA','Column rocker')):
    u=g.difference(hub(c,5.2)); part(n,rk_,'steel',u.intersection(box(-500,0,500,c[1]+66)),cp(31.5,41.5),m,c,'A/166'); part(n,rk_,'steel',u.intersection(box(-500,c[1]+66,500,500)),cp(11.5,41.5),m,c)
part('Peg that lets a line go','','bright',hub(PEGv,PEGR),cp(43.5,67.5),'e',E_); part('Peg that lets a column go','','bright',hub(PEGo,PEGR),cp(42,67.5),'f',E_)
lugs_=dict(L=Polygon([(298.6,244),(299.4,262),(304.6,262.6),(306,246)]),C=Polygon([(-325.6,244),(-324.4,261),(-318.4,262.4),(-318,246)]))
for t,h,sec,run,p,k,n in ((topL,hookL,secL,runL,B6,'L','line'),(topC,hookC,secC,runC,B5,'C','column')):
    bore=hub(p,7.95); q=lambda g,b=bore: U([g,hub(p,12.6)]).difference(b); x1=f'Its hook holds the {n} pattern wheel. When the peg presses it, the wheel can turn.'; x2='The Science Museum added this second catch: it falls in before the first one lifts, so the wheel cannot run away. Its outline here is ours.'
    way=box(p[0]-3,p[1],p[0]+3,p[1]+11.3); nm=f'Catch for the {n}s'; H='hook'+k
    part(nm,x1,'steel',q(t),cp(52.5,58.5),H,p,'A/166'); part(nm,x1,'steel',hub(p,13.).difference(bore),cp(-53.2,52.5),H,p); part(nm,x1,'steel',U([lugs_[k],hub(p,13.)]).difference(bore),cp(-51.4,-44.2),H,p)      # the arm behind the front plate, its long sleeve and the lug for the spring
    part(nm,x1,'steel',U([h,hub(p,13.)]).difference(U([bore,way])),cp(105,109),H,p,'A/166'); part(nm,x1,'steel',hub(p,13.).difference(U([bore,way])),cp(109,124),H,p,'A/166')
    down('Screw of a catch','It holds the catch on its shaft, together with a small key on the other side.','steel',cut_((along(116.5),p[0]),5.75,0),(p[1]-20,p[1]-17.6),H,p); down('Screw of a catch','','steel',hub((along(116.5),p[0]),5.75),(p[1]-17.6,p[1]-15),H,p); down('Screw of a catch','','steel',hub((along(116.5),p[0]),2.8),(p[1]-15,p[1]-7),H,p)
    part('Key of a catch','It keeps the catch from slipping round on its shaft.','bright',box(p[0]-2.95,p[1]+7.4,p[0]+2.95,p[1]+11.2),cp(104.6,124.4),H,p,'A/166')
    part(f'Second catch for the {n}s',x2,'brass',q(t,hub(p,8.05)),cp(60,66),'run'+k,p,'the Science Museum’s change'); part(f'Second catch for the {n}s',x2,'brass',hub(p,10.5).difference(hub(p,8.05)),cp(66,104.1),'run'+k,p)      # a tube through the front plate, with the first catch's shaft inside it. OURS
    arm=run.difference(t).union(hub(p,12.6)).difference(hub(p,8.05)); part(f'Second catch for the {n}s',x2,'brass',arm,cp(101.3,104.1),'run'+k,p,'the Science Museum’s change'); part(f'Second catch for the {n}s',x2,'brass',sec,cp(101.3,109),'run'+k,p)
    part('Shaft of the catches','It turns with its catch, in both plates.','steel',hub(p,7.9),cp(-66.5,100),H,p,'A/166'); part('Shaft of the catches','','steel',hub(p,7.9).difference(box(p[0]-3,p[1]+7.35,p[0]+3,p[1]+9)),cp(100,127),H,p)
# the four leaf springs on the back plate. Each presses on a lug and brings a catch or a trip home
sg_='A leaf spring, screwed to the back plate. It presses on a small lug and brings {} home again.'
def leaf(nm,who,eye,y0,foot,ys,rs,yp,rp,mv):
    x=eye[0]; n=sg_.format(who); f=Polygon([(x+a,b) for a,b in foot]+[(x-a,b) for a,b in foot[::-1]]); part(nm,n,'steel',f.difference(U([hub((x,ys),2.2),hub((x,yp),rp)])),cp(-53.4,-51.4),'fixed',E_,'A/166'); part(nm,n,'steel',box(x-1.1,y0+.05,x+1.1,y0+7),cp(-53.4,-44.2),'fixed',E_)
    part(nm,n,'steel',U([hub(eye,2.3),box(x-.45,eye[1],x+.45,y0)]),cp(-51.4,-44.2),mv,(x,y0),'A/166'); screw('Screw of a leaf spring','',(x,ys),rs,along(-49.),along(-51.4),2.15,along(-62)); part('Pin of a leaf spring','','bright',hub((x,yp),rp-.05),cp(-60,-50.6),'fixed',E_,'A/166')
ft=[(.8,0),(1.6,2.),(4.5,6.),(6,9.),(5.6,13.),(3.6,20.),(.2,27.)]; fu=[(.7,0),(1.5,2.),(4,5.),(5.2,9.),(4.6,13.),(2.2,20.),(.2,26.)]
for nm,who,eye,y0,F0_,ys,rs,yp,rp,mv in (('Leaf spring of the line catch','the line catch',(307.6,255.),291.,ft,302.8,4.3,311.,1.3,'leafL'),('Leaf spring of the column catch','the column catch',(-315.85,255.),291.,ft,302.8,4.3,311.,1.3,'leafC'),('Leaf spring of the column trip','the column trip',(-22.35,275.),305.,fu,315.3,3.9,322.7,1.2,'leafA'),('Leaf spring of the line trip','the line trip',(13.25,275.),305.,fu,315.3,3.9,323.5,1.2,'leafB')): leaf(nm,who,eye,y0,[(a,b+y0) for a,b in F0_],ys,rs,yp,rp,mv)
for W_,c,m,n,nn in ((WL,H3,'A3','Line pattern wheel','One tooth lets the page on by one line. Fifty lines fill it.'),(WC,H6,'A6','Column pattern wheel','One tooth for each column of figures.')):
    s=1 if c is H3 else -1; other=[(97,101,pattern([ (fL if s>0 else fC)-s*12*i for i in range(28)] if s>0 else [fC],s)),(113,117,pattern([fL-6.0*i for i in range(60)] if s>0 else [fC,fC+110,fC+196],s)),(121,125,ring(R1,1).union(hub((0,0),20)))]
    put(n,nn+' A weight pulls it round.','brass',W_.difference(hub((0,0),9.6)),cp(105,109),m,c)
    for a,b,g in other: put('Spare pattern wheel','Four stand side by side, for pages set out in other ways.','brass',g.difference(hub((0,0),9.6)),cp(a,b),m,c)
    for a,b in ((101,105),(109,113),(117,121)): put(n,'','brass',ring(105,9.6),cp(a,b),m,c)
    put('Drum of the weight','The cord of the weight is wound on it.','iron',ring(116.5,9.6),cp(58,71),m,c); put('Drum of the weight','','iron',ring(121,9.6),cp(56.5,58),m,c); put('Drum of the weight','','iron',ring(121,9.6),cp(71,72.5),m,c)
aL3=U([hub((0,0),21.3),Polygon([(-20,-9.6),(-129.5,-5.8),(-129.5,5),(-20,9.6)])]).difference(hub((0,0),9.6)); lugL=box(-130.4,-2.,-122.5,1.8); lugR=box(121.6,-2.,129.1,1.8)
for g,l,c,m in ((aL3,lugL,H3,'A3'),(U([hub((0,0),21.3),Polygon([(20,-9.6),(129.1,-5.8),(129.1,5),(20,9.6)])]).difference(hub((0,0),9.6)),lugR,H6,'A6')): put('Arm for the end of a page' if m=='A3' else 'Arm for the last column','Its lug comes to stand behind the rocker’s foot.','steel',g,cp(-1,8),m+'arm',c); put('Arm for the end of a page' if m=='A3' else 'Arm for the last column','','bright',l,cp(8,18.5),m+'arm',c)
gn='He gives the size of these wheels and the pitch of 0.4 inch. The number of teeth is ours.'
put('Wheel on the line shaft',gn,'brass',gear(42,0,9.6),cp(-22,-5),'A3',H3); put('Winding wheel',gn,'brass',gear(71,pW,14.3),cp(-22,-5),'A4',AX); put('Wheel of the winding clutch','It turns on a sleeve that stands still, so the long shaft under it does not drag it along. At the foot of a column the clutch takes it round once and winds the trays back to the top.','brass',gear(52,pS,20.4),cp(-43,-5),'S2',C4); put('Wheel that moves the trays',gn,'brass',gear(42,pU,12.2),cp(-22,-5),'A7',A7); put('Wheel on the column shaft',gn,'brass',gear(42,p6,9.6),cp(-43.5,-26.5),'A6',H6); put('Column winding wheel','When the winding wheel is shifted across to it, the columns can be wound back. That is done by hand.','brass',gear(48,pM,9.),cp(-43.5,-26.5),'M2',M2)
part('Shaft of the line pattern wheels','','steel',hub(H3,9.5),cp(-66,128),'A3',H3); part('Shaft of the column pattern wheels','','steel',hub(H6,9.5),(cp(128,128)[0],te(276,276)[0]),'A6',H6); part('Shaft of the column winding wheel','','steel',hub(M2,8.9),cp(-66.5,-20),'fixed',M2)
for (a,b),r in (((-66.5,91.),14.3),((91.,94.7),8.),((94.7,112.5),14.3),((112.5,116.2),8.),((116.2,141.5),14.3)): part('Shaft of the winding wheel','It has two grooves. The latch drops into one of them and holds the winding wheel in front of one pattern wheel’s gear or the other’s.','steel',hub(AX,r),cp(a,b),'A4',AX,'A/166')
la=AX-A(80.5,468.4); LP=A(29.9,478.6)+la; lt=lambda pts: [(x+la[0],y+la[1]) for x,y in pts]
latch=U([hub(LP,12.),Polygon(lt([(29.9,467),(39.8,471.6),(62.8,466.8),(66.5,481),(64,478.8),(60,477.8),(55,478.7),(41.8,481.5),(29.9,490)])),Polygon([*arc(17.8,-174.8,-49.8,AX),*lt([(95,456.4),(98.5,457),(103.4,456.3),(104.5,470),(101,471.2),(98,474),(96.2,477.3),(91.2,478.5),(90.4,472)]),*arc(9.8,0,-180,AX),*lt([(71.9,475),(71.8,481),(71.5,482.7),(68.4,483.3),(66.5,481),(63,474)])]),hub(A(103.4,463.2)+la,6.9)]).difference(U([hub(A(103.4,463.2)+la,4.1),hub(LP,5.)]))
part('Drop latch, 2Z','Lift it by its ring, slide the winding wheel along, and let it fall into the other groove. Then the wheel winds back the columns instead of the lines.','steel',latch,cp(91.15,94.55),'fixed',E_,'A/166'); screw('Screw of the drop latch','',LP,7.8,along(97),along(94.6),4.9,along(80),a=79)
part('Shaft of the lever','','steel',hub(E5,7.3),(cp(91,91)[0],ce(222,222)[0]),'fixed',E5)
# trips and stop
part('Column trip','It keeps the stop weight from falling. The column rocker pushes it aside when the last column is being set.','steel',TA.difference(hub(PV,4.4)),cp(12.5,19.5),'tripA',PV,'A/166'); part('Line trip','It keeps the stop weight from falling. The line rocker pushes it aside at the foot of the page.','steel',TB.difference(hub(PV2,4.4)),cp(22.5,29),'tripB',PV2,'A/166')
part('Column rocker','','steel',Polygon([(-78,273),(-45.5,273),(-45,271),(-41,269.3),(-37.6,271.5),(-37,279),(-78,285)]).difference(hub(WW,12.2)),cp(12.5,41.5),'rockA',WW); part('Line rocker','','steel',Polygon([(108,262.5),(108,273.4),(77.8,273.4),(74,277.4),(70.5,273.5),(70.5,267)]).difference(hub(UU,12.2)),cp(22.5,41.5),'rockB',UU)
for nm,p,m,(a,b),g in (('Column trip',PV,'tripA',(12.5,19.5),Polygon([(-20.,266),(-14.7,266),(-15.2,278.3),(-20.,279.2)])),('Line trip',PV2,'tripB',(22.5,29.),Polygon([(15.6,266),(20.9,266),(20.3,278),(15.6,279)]))):
    for x in ((-53.2,a),(b,76.2)): part(nm,'','steel',hub(p,7.9).difference(hub(p,4.4)),cp(*x),m,p,'A/166')
    part(nm,'','steel',U([g,hub(p,7.9)]).difference(hub(p,4.4)),cp(-51.4,-44.2),m,p,'A/166'); part('Shaft of the trips','It is fixed in both plates. The trip rocks on it.','steel',hub(p,4.3),cp(-66.5,91.5),'fixed',p,'A/166')
part('Shaft of the stop pulley','He runs it through to the back plate. Our winding wheel stands 10 mm nearer to it, so here it ends in front of that wheel.','steel',hub(L3,6.1),cp(-3,91.5),'fixed',L3)
sp='Two arms hold it, one behind each trip. Only when both trips are aside at once does it turn, and the stop weight falls.'
part('Stop pulley',sp,'brass',hub(L3,63.8).difference(hub(L3,6.2)),cp(-1.6,.8),'stop',L3,'A/166'); part('Stop pulley',sp,'steel',U([L2,hub3]).difference(hub(L3,6.2)),cp(12.5,19.5),'stop',L3); part('Stop pulley',sp,'steel',U([L3p,hub3]).difference(hub(L3,6.2)),cp(22.5,29),'stop',L3); part('Stop pulley','','steel',hub(L3,9.4).difference(hub(L3,6.2)),cp(.8,29),'stop',L3)
part('Stop for the rocker’s foot','','iron',box(STOPX,346,STOPX+9,357.5).union(box(STOPX,352,STOPX+9,366)),cp(12,22),'fixed',E_); part('Stop for the rocker’s foot','','iron',box(STOPX,346,STOPX+9,472),cp(19,22.3),'fixed',E_); part('Stop for the rocker’s foot','','iron',box(STOPX,460,STOPX+9,472),cp(19,76.6),'fixed',E_)
# ---- the winding clutch and what throws it out: A/165 figs 1 and 2, at full size. Fig. 1 looks along the shaft from its left end; fig. 2 is seen from the front. The wheel it winds is on A/166
# f: degrees, 0 to the front, 90 up, as everything on this shaft turns. On A/166 thin red lines run out from the shaft: the clutch's arm at rest at 137.2, where it meets the wheel's lug at 153.3, where it lets go at 80.6;
# the wheel's lug at the top of a page at 90, at the foot at 162.1. Measured on the scan to a tenth or two
PH=137.2; turn_=lambda g,f: rotate(g,-f,origin=(0,0)); fan=lambda r0,r1,a,b: Polygon(arc(r1,-b,-a,n=24)+arc(r0,-a,-b,n=24)); B15=hub((0,0),15.05); way=box(-19.25,-4.45,0,4.45)
c_='It turns with the long shaft all the time. When the upper bar is thrown far, it is pushed along the shaft and takes the winding wheel with it.'
half_=lambda f: turn_(box(0,-13,120,13).intersection(hub((0,0),90.2)),f); barC=U([half_(PH),half_(PH+180),hub((0,0),23)])
for a,b,g in ((11.9,23.2,hub((0,0),23)),(23.2,32,hub((0,0),31.4)),(32,49.2,hub((0,0),23)),(49.2,58,hub((0,0),31.4)),(58,64.3,hub((0,0),23)),(64.3,72.5,barC),(72.5,83.1,hub((0,0),23))): put('Winding clutch',c_,'steel',g.difference(U([B15,way])),ce(a,b),'clutch',C4,'A/165')
PUSH=[(box(58.4,-5.85,71.7,5.85),PH,98.1),(box(40.9,-4,54,4),PH+180,97.8)]      # the two lugs that push the wheel round. Each pair of lugs has its own two radii, so that every lug meets only its own partner
for g,f,x in PUSH: put('Winding clutch',c_,'bright',turn_(g,f),ce(72.5,x),'clutch',C4,'A/165')
# the two lugs that are pushed back are wedges, thin edge first, like the ramps they slide on: the bent lines on 3a and 3c in fig. 2 are where their slope cuts their round sides. printer-table.js draws them. x: thin edge, thick edge
OUT_=[dict(r=[83.6,90.05],f=PH,x=[72.5,84.1]),dict(r=[73.75,79.75],f=PH+180,x=[72.5,83.8])]; WIDE=13.
put('Key of the winding clutch','It lies half in the shaft and half in the clutch. So the clutch turns with the shaft and can still slide along it.','bright',box(-19.1,-4.35,-12.6,4.35),ce(9.4,101.4),'cam',C4)
for a,b,r in ((2.15,6,20.),(6,7.1,18.2),(7.1,8.2,17.1),(8.2,9.3,16.6)): put('Collar of the long shaft','It keeps the shaft from sliding to the left.','steel',ring(r,13.55),ce(a,b),'cam',C4,'A/165')
put('Collar beside the winding wheel','It is pinned to the shaft and keeps the sleeve of the wheel in its place.','steel',ring(20.7,15.05),ce(101.5,110),'cam',C4,'A/165'); crosspin('Pin of the collar','',105.7,2.2,20.85,-PH,'cam',C4,'A/165')
# the wheel's own two lugs and its boss, on the fixed sleeve
TWO=fan(58,70.9,-4.6,4.6),fan(42.1,54.7,175.6,184.4); put('Wheel of the winding clutch','','bright',U(TWO),ce(103.5,116.5),'lugs',C4); put('Wheel of the winding clutch','','brass',ring(28,20.4),ce(154.5,177.5),'S2',C4)
sl='It stands still round the turning shaft, and the winding wheel turns on it. A thin rod to the front keeps it from being dragged round.'; ROD=(107.9,0.)
put('Fixed sleeve of the winding wheel',sl,'steel',ring(20.3,15.1),ce(113,177.7),'fixed',C4,'A/165'); put('Fixed sleeve of the winding wheel',sl,'steel',U([hub((0,0),29.6),Polygon([(20,-8.9),(98,-4.8),(98,4.8),(20,8.9)]),hub(ROD,11)]).difference(U([hub((0,0),15.1),hub(ROD,3.75)])),ce(177.7,183.8),'fixed',C4,'A/165')
put('Washer of the winding wheel','Two screws hold it to the end of the sleeve. It keeps the wheel on.','steel',ring(28,15.2).difference(U([hub((0,17.9*s_),2.65) for s_ in (-1,1)])),ce(110.3,111.35),'fixed',C4); put('Washer of the winding wheel','','steel',ring(28,15.2).difference(U([hub((0,17.9*s_),1.95) for s_ in (-1,1)])),ce(111.35,113),'fixed',C4); put('Washer of the winding wheel','','steel',ring(28,20.35),ce(113,116.3),'fixed',C4)
for s_ in (-1,1): c=A(0,17.9*s_); put('Screw of the washer','','steel',cut_(c,2.6,45),ce(110.1,111.3),'fixed',C4); put('Screw of the washer','','steel',hub(c,1.9),ce(111.3,121.5),'fixed',C4)
# the ring that throws the clutch out. Two bolts through the arms of the bearing hold it, on two tubes
rg='A fixed ring with two short ramps. Once in every turn two lugs of the clutch run up them, and they push it back out of the wheel. The museum’s book says that no detail of the plate for these ramps was drawn. We read figures 1 and 2 of A/165 as that detail.'
eyes=[hub((s_*107.9,0),14.5) for s_ in (-1,1)]; ring_=U([hub((0,0),90.05),*eyes]).buffer(13,quad_segs=24).buffer(-13,quad_segs=24).difference(U([hub((0,0),73.6),*[hub((s_*107.9,0),4.95) for s_ in (-1,1)]])); put('Ring of the winding clutch',rg,'steel',ring_,ce(100.5,109.2),'fixed',C4,'A/165')
RAMPS=[dict(r=[83.5,90.05],f=[64.5,83.1,85.2],x=[97.9,84.1]),dict(r=[73.7,79.8],f=[244.7,263.5,265.2],x=[97.2,83.8])]      # f: where a lug comes onto it, the end of the climb, the end of the flat top. x: how far its face stands from the bearing there, on the scale of fig. 2
for s_ in (-1,1):
    o=A(s_*107.9,0); tb='It keeps the ring at its distance from the bearing.'
    for a,b,r in ((2.15,5.4,11.4),(5.4,6.4,10.1),(6.4,7.4,9.1),(7.4,8.4,8.5),(8.4,94.5,7.5),(94.5,95.5,8.5),(95.5,96.5,9.1),(96.5,97.4,10.1),(97.4,100.45,11.4)): put('Distance tube of the ring',tb,'steel',translate(ring(r,4.95),*o),ce(a,b),'fixed',C4,'A/165')
    put('Bolt of the ring','It goes through the bearing’s arm, the tube and the ring.','steel',cut_(o,7.5,0),ce(-36.4,-34.6),'fixed',C4,'A/165'); put('Bolt of the ring','','steel',hub(o,7.5),ce(-34.6,-28.8),'fixed',C4); put('Bolt of the ring','','steel',hub(o,4.9),ce(-28.8,120.7),'fixed',C4); put('Nut of the ring','','steel',box(o[0]-8.6,-8.6,o[0]+8.6,8.6).difference(hub(o,4.95)),ce(109.25,117.7),'fixed',C4,'A/165')
put('Bolt of the ring','','steel',hub(ROD,3.7),ce(120.7,185.3),'fixed',C4)
# what the ramps leave the clutch: how far it may stand in, for every quarter of a degree of the shaft
def face(R,f): return np.interp(f,R['f'],[R['x'][0],R['x'][1],R['x'][1]])
def room():
    out=np.full(1440,99.); t=np.linspace(-WIDE,WIDE,209)
    for k in range(1440):
        for L,R in zip(OUT_,RAMPS):
            for r in np.linspace(L['r'][0]+.01,L['r'][1]-.01,5):
                f=(np.degrees(np.arcsin(t/r))+L['f']+k/4)%360; m=(f>=R['f'][0])&(f<=R['f'][2]); x=L['x'][1]-(t+WIDE)/(2*WIDE)*(L['x'][1]-L['x'][0])
                if m.any(): out[k]=min(out[k],(face(R,f[m])-x[m]).min())
    return np.maximum(out,0.)
ROOM=room(); SLIP=103.5-max(x for *_,x in PUSH)               # the lugs are clear of each other as soon as the clutch stands in no further than this
near_=np.nonzero(ROOM<90)[0]; assert np.all(np.diff(near_)==1); OUTAT=float(near_[np.nonzero(ROOM[near_]<=SLIP)[0][0]]/4); TOUCH=max(bis(lambda a: not hit(turn_(p,0),turn_(w,a)),0.,30.) for p,w in ((PUSH[0][0],TWO[0]),(PUSH[1][0],turn_(TWO[1],180))))
SEAT_=90.; OVER_=(PH+OUTAT+TOUCH-SEAT_)%360; WIND=END3*N['B3']/N['S2']
# the lever: pivot, wedge and fork from A/166. The wedge rises .36 mm for each mm the upper bar goes. As drawn, the lever's nose meets it when the bar has gone 21.85 mm, 1.2 more than on an ordinary line, and the clutch would then slide
# 12.2 mm. That is .9 mm too far: its bar would scrape along the ramp opposite. So the nose is .6 mm shorter here, and the clutch slides 11. OURS
WEDGE=.36; ARM=float((C4[1]-319.3)/(319.3-176.5)); FAR=37.17; FROM=FAR-11./(WEDGE*ARM); NOSE=61.5-(FROM-21.85)*WEDGE
print('clutch: ramps hold it from',near_[0]/4,'to',near_[-1]/4,'degrees and leave it at most',ROOM[near_[0]].round(2),'mm; it lets the wheel go at',OUTAT,'after taking it round from',round(OUTAT-OVER_-WIND,1),'(his line: 303.3); the wheel’s lug stands at',round(SEAT_,1),'at the top of a page and is taken',round(OVER_,2),'degrees past it; lugs touch',round(TOUCH,2),'degrees apart; the lever is met at',round(FROM,2),'mm, its nose shorter by',round((FROM-21.85)*WEDGE,2)); assert 72.5+(FAR-FROM)*WEDGE*ARM < min(R['x'][1] for R in RAMPS)-.25      # the bar clears the ramps

W0=-885.5; down('Upper bar','The rocker takes it along. At the foot of a page it is thrown twice as far, and then it lets the next column go and starts the winding back.','brass',U([Polygon([(W0-42,.5),(W0-56.5,40.5),(W0-42,40.5)]),Polygon([(W0-32,.5),(W0-17.3,40.5),(W0-32,40.5)])]),(168.5,184.5),'f',E_)
# ---- table: frame, slides, carriages, trays
FR='The table that carries the trays stands on the machine’s own legs.'
ENDS=[(x,y) for x in (-400.,392.5) for y in (308.,429.)]
wallF=U([box(-557,239.5,557,440.5)]).difference(U([shapely.box(a,b,c,d).buffer(14) for a,b,c,d in ((-530,310,-430,400),(423,310,530,400))])).difference(box(-545,425,545,445)); wallF=U([wallF,box(-415.5,292,-384.5,444),box(377,292,408.5,444),*[U([hub(c,20),box(c[0]-20,c[1],c[0]+20,262)]) for c in (B5,B6)]])      # his end posts carry the end supports of the lower bar, and two bosses the catches' shafts
wallF=wallF.difference(U([hub(c,r) for c,r in ((H3,10.5),(H6,10.5),(A7,12.35),(M2,8.95),(AX,14.45),(B5,8.05),(B6,8.05),(PV,4.35),(PV2,4.35),*[(c,4.05) for c in ENDS])])); part('Table frame',FR,'iron',wallF,te(0,12.5),'fixed',E_,'A/147, A/166')
part('Table frame',FR,'iron',box(-557,239.5,557,425).difference(U([shapely.box(a,b,c,d).buffer(20) for a,b,c,d in ((-520,310,-360,385),(-300,310,-60,385),(0,310,60,385),(180,310,330,385),(385,310,520,385))])).difference(hub(A7,12.35)),te(609,623),'fixed',E_,'A/147')
for s in (-1,1): part('Table slides','The upper carriage runs on these from column to column.','bright',Polygon([(s*563.5-7,269.4),(s*563.5,262),(s*563.5+7,269.4)]),te(12.5,609),'fixed',E_,'A/147')
part('Table frame',FR,'iron',U([box(-557,376,-300,388),box(-160,376,-20,388),box(260,376,557,388)]),te(12.5,609),'fixed',E_,'A/147')
part('Carriage for the columns','It carries both trays across, from one column of figures to the next.','iron',box(-572,210,572,250).difference(U([shapely.box(a,218,b,242).buffer(4) for a,b in ((-545,-330),(-310,-120),(-90,60),(180,330),(350,545))])),te(285,297),'dx',E_,'A/147'); part('Carriage for the columns','It carries both trays across, from one column of figures to the next.','iron',box(-572,210,572,250).difference(U([shapely.box(a,218,b,242).buffer(4) for a,b in ((-545,-330),(-310,-120),(-90,60),(180,330),(350,545))])),te(596,608),'dx',E_,'A/147')
for a in (285,596): part('Slides for the lines','','bright',box(-645,200.5,645,210),te(a+3,a+9),'dx',E_,'A/147')
for s in (-1,1): part('Carriage for the columns','','iron',U([box(min(s*551,s*576),247,max(s*551,s*576),262)]).difference(Polygon([(s*563.5-8,270),(s*563.5,261.4),(s*563.5+8,270)])),te(285,608),'dx',E_)
xk=(A(312.,0)[0]); rk1=[]
for s in (-1,1): part('Column shaft','A pair of bevel wheels brings the turning of the column pattern wheel to it.','steel',box(0,0,.01,.01),te(0,1),'none')
PARTS=[p for p in PARTS if p['mv']!='none']
# where the trays lie. As read off A/147 the type stands 4.4 and 2.6 mm inside the rims on the first line. The wheel's other types would then strike the rim: they need 16 mm at the top of the page and 21 at the foot. So both trays are longer than he drew them, and their rims .7 mm lower. OURS
ROOM_,FOOT_=16.,21.1; b0=219.4-ROOM_; PAN=dict(big=(b0,219.4+END3*r_(N['S5'])*np.pi/180+FOOT_),small=(-219.4-ROOM_,-219.4+END3*r_(N['R5'])*np.pi/180+FOOT_)); print('trays',{k:[round(float(q),1) for q in v] for k,v in PAN.items()},'mm; he drew 401 and 167 long')
cL,cS=(191.5,647.),(-253.,-35.5)
for (a,b),(i0,i1),m,n in ((cL,PAN['big'],'big','large'),(cS,PAN['small'],'small','small')):
    for w in (285,599): part(f'Carriage of the {n} tray','','iron',box(a,186,b,200.4),te(w+2,w+10),m,E_,'A/147')
    part(f'Carriage of the {n} tray','It takes the tray one line on after every result.','iron',box(a,172,b,186),te(285,611),m,E_,'A/147')
    t=f'The {n} type is pressed into the plaster in this tray. The hardened plaster was to be the mould for a printing plate.'
    part(f'Tray for the {n} type',t,'copper',box(i0-12,164,i1+12,171.9),te(298,597),m,E_,'A/147')
    for x0,x1,w0,w1 in ((i0-12,i0,298,597),(i1,i1+12,298,597),(i0,i1,298,311),(i0,i1,584,597)): part(f'Tray for the {n} type',t,'copper',box(x0,151.7,x1,164),te(w0,w1),m,E_,'A/147')
    part('Plaster',t,'plaster',box(i0,155.8,i1,164),te(311,584),m,E_)
bigR=rack(104,647,yR,-1,8.4,A7[0]); smallR=rack(90,355,yr,-1,7.,A7[0]+P4*0)
for a,b in ((311,323),(573,585)): part('Rack of the large tray','','brass',bigR,te(a,b),'big',E_,'A/147'); put('Wheel under the large tray','It turns with the shaft, and slides along it when the trays go to the next column.','brass',gear(40,-90+4.5+0*pU,18.4),te(a,b),'A7x',A7,'A/147'); part('Rack of the large tray','','iron',box(637,186,647,yR-8.2).union(box(196,186,206,yR-8.2)),te(a,b),'big',E_)
part('Rack of the small tray','','brass',smallR,te(440,457),'small',E_,'A/147'); small5='It is two fifths the size of the wheels beside it, so this tray moves two fifths as far. The rack runs between its two side plates.'; put('Wheel under the small tray',small5,'brass',gear(16,-90+360/32,18.4),te(436,460),'A7x',A7,'A/147'); part('Rack of the small tray','','iron',U([box(-60,186,-48,yr-3.4),box(-60,yr-7,92,yr-3.4)]),te(440,457),'small',E_)
for r5,w5 in ((32.5,(429,436)),(32.5,(460,466.5)),(22.3,(401,429))): put('Wheel under the small tray',small5,'brass',ring(r5,18.4),te(*w5),'A7x',A7,'A/147')      # its side plates and its long boss, as he draws them
sn='He draws the shaft 24 mm thick, with a square key and a sleeve over it.'; keyed_=hub((0,0),12.2).difference(box(8.65,-3.,20,3.))
put('Shaft that moves the trays','It turns with the line pattern wheel. A long groove lets the sleeve on it slide from column to column.','steel',hub((0,0),12.2),(cp(-2.4,-2.4)[0],te(125,125)[0]),'A7',A7,'A/147'); put('Shaft that moves the trays','','steel',keyed_,te(125,600),'A7',A7,'A/147'); put('Shaft that moves the trays','','steel',hub((0,0),12.2),te(600,626),'A7',A7,'A/147')
put('Sleeve of the tray wheels','It carries all three wheels under the trays, and slides along the shaft with them.','steel',ring(18.4,12.25).difference(box(0,-3.,14.3,3.)),te(303,590),'A7x',A7,'A/147'); put('Key of the tray wheels','It lies half in the shaft and half in the sleeve, so the two turn together.','bright',box(8.7,-2.95,14.2,2.95),te(290,597),'A7x',A7,'A/147')
# along the front-to-back shaft: outlines in (along the engine, down), run from back to front
SIDE=[]
def side(name,note,mat,shape,y,mv,o,src='A/147'): SIDE.append(dict(name=name,note=note,mat=mat,p=polys(translate(shape,*o) if mv in('K1',) else shape,o),y=[float(y[0]),float(y[1])],mv=mv,o=[float(v) for v in o],src=src))
K1=(-832+312.,Y1); side('Column shaft','A pair of bevel wheels brings the turning of the column pattern wheel to it.','steel',hub((0,0),12.9),(-600,630),'K1',K1)
for s in (-1,1): side('Table frame',FR,'iron',box(-832,269,-209,425).difference(hub(K1,13.05)),(min(s*557,s*570),max(s*557,s*570)),'fixed',E_)
for s in (-1,1): side('Wheel for the columns','It moves the upper carriage across, by a rack.','brass',gear(N1,-90+180/N1,13.),(min(s*575,s*589),max(s*575,s*589)),'K1',K1); side('Rack for the columns','','brass',rack(K1[0]-14,K1[0]+COL+16,yK,-1,9.,K1[0]),(min(s*575,s*589),max(s*575,s*589)),'dx',E_); side('Rack for the columns','','iron',U([box(K1[0]-14,247,K1[0]+4,yK-8.9),box(K1[0]+COL-2,247,K1[0]+COL+16,yK-8.9)]),(min(s*573,s*589),max(s*573,s*589)),'dx',E_)
Vv=(ce(49.8,49.8)[0],319.3); lv='The wedge on the upper bar pushes its top aside, and its fork slides the clutch.'; cl=lambda pts: Polygon([(-997+a,b) for a,b in pts]); y5=C4[1]-647.9
ay=float(C4[1]); side('Clutch lever',lv,'steel',cl([(48.6,164.5),(59,164.5),(59,184.5),(60.3,300),(60.3,335),(53.5,495),(49,ay-42),(47.4,ay-36),(47.4,ay-33),(33.8,ay-33),(33.8,ay-36),(36.8,ay-42),(37.5,500),(39.3,330),(40.5,300),(42.5,270),(44.5,230),(46.5,200)]).difference(hub(Vv,5.75)),(-9.3,1.),'levV',Vv,'A/166')
for k in range(5): x0=-9.3+2.06*k; xe=NOSE+WEDGE*(1-x0-2.06)-.02; side('Clutch lever',lv,'steel',cl([(58.9,165.),(xe-.45,165.),(xe,176.5),(xe-.05,184.),(58.9,184.)]),(x0,x0+2.06),'levV',Vv,'A/166')      # its nose, filed to the slope of the wedge
# its fork is drawn by printer-table.js: 16.6 wide at the height of the shaft, and a little less above and below, because it tips by two degrees while the clutch slides. The taper is ours
FORK=dict(at=[f3([C4[0]])[0],round(-997+40.6-float(Vv[0]),2),round(float(Vv[1])-ay,2)],half=8.3,taper=round(float(np.tan(np.radians(2.15))),5),out=[33,36.2],inn=24.7,low=20.8)
for y in ((-13.3,-9.3),(1.,7.1)): side('Clutch lever','','steel',hub(Vv,10.6).difference(hub(Vv,5.75)),y,'levV',Vv,'A/166')
side('Pin of the clutch lever','','steel',hub(Vv,5.7),(-21,14.5),'fixed',Vv,'A/166')
for y in ((-21,-13.5),(7.3,14.5)): side('Pin of the clutch lever','','iron',U([hub(Vv,11),box(Vv[0]-36,308.3,Vv[0],330.3)]).intersection(box(cp(76.5,76.5)[0],300,Vv[0]+20,340)).difference(hub(Vv,5.72)),y,'fixed',Vv,'A/166')
# plates of the control
def plate(holes): return U([box(-372,285,372,430).buffer(14),box(-345,220,-292,300),box(282,220,335,300),hub(B5,25),hub(B6,25),box(-186,420,-112,E5[1]+22),box(20,420,134,517),box(6,440,30,490),box(-45,248,40,300).buffer(4),box(-415.5,292,-380,444),box(380,292,408.5,444)]).difference(U([*[shapely.box(*b).buffer(16) for b in ((-190,310,-120,400),(60,310,120,330),(-20,390,0,410))],*[hub(c,r+.15) for c,r in holes]]))
part('Plate of the control','','iron',plate([(H3,9.6),(H6,9.6),(AX,14.3),(E5,7.4),(B5,10.5),(B6,10.5),(PV,4.2),(PV2,4.2),(L3,6.),((114,505),2.55),*[(c,3.9) for c in ENDS]]).difference(box(-13,150,4,300)),cp(76.5,91),'fixed',E_,'A/166')
part('Plate of the control','','iron',U([box(-186,425,-112,E5[1]+22),box(20,425,125,AX[1]+30)]).difference(U([hub(E5,11.7),hub(AX,14.45)])),te(-14,0) if 0 else te(0,12.5),'fixed',E_,'A/166')
# the end supports of the lower bar, 4D1 and 3D2: two cast frames, which also hold the two plates apart
en='A cast frame between the two plates. The lower bar slides in the channel at its top.'
frame_=Polygon([(5,200),(69,200),(74.5,273),(76.4,277),(76.4,441),(-53.4,441),(-53.4,294.5),(-23,294.5),(-12,290),(-4,282),(-.5,273)]).difference(U([box(-7,328.5,36,405.5).buffer(10),box(29.3,195,43.7,220.15)])); frame_=shapely.transform(frame_,lambda v: np.c_[-885.5-v[:,0],v[:,1]])
for x0,x1,xm in ((-407.,-393.5,-400.),(386.,399.5,392.5)):
    side('End support of the lower bar',en,'iron',frame_,(x0,x1),'fixed',E_,'A/166'); side('Cap of the end support','It closes the channel over the lower bar.','iron',box(along(63.5),191.5,along(9.5),200),(x0,x1),'fixed',E_,'A/166')
    for y in (308.,429.):
        for a,b in ((68.4,76.4),(-53.4,-45.4)): part('End support of the lower bar',en,'iron',box(xm-12,y-12,xm+12,y+12).difference(hub((xm,y),4.05)),cp(a,b),'fixed',E_,'A/166')
        for a,b,c in ((95.5,91.,66.),(-70.5,-66.,-43.)): part('Bolt of the end support','','steel',hub((xm,y),6.7),cp(a,b),'fixed',E_,'A/166'); part('Bolt of the end support','','steel',hub((xm,y),4.),cp(b,c),'fixed',E_)
    for c in (19.,54.): q=(along(c),(x0+x1)/2); down('Screw of the cap','','steel',cut_(q,5.5,90),(187.6,189.6)); down('Screw of the cap','','steel',hub(q,5.5),(189.6,191.5)); down('Screw of the cap','','steel',hub(q,3.),(191.5,214))
# ---- legs and floor (A/163)
FL=844.; leg='Legs from Babbage’s general view, A/163. It shows them from the front only; their depth here is ours. They stand on the floor, outside the engine’s own rails.'
for s in (-1,1):
    for w in ((12.5,55),(566,608.5)): part('Leg of the table',leg,'iron',box(min(s*520,s*568),425,max(s*520,s*568),FL),te(*w),'fixed',E_,'A/163')
    side('Leg of the table',leg,'iron',U([Polygon([*[(-777+a*1.0,766-b) for a,b in ((0,18),(60,82),(130,125),(210,150),(258,155))],*[(-777+a,766-b) for a,b in ((258,185),(200,180),(120,155),(50,112),(0,64))]]),Polygon([*[(-266-a,766-b) for a,b in ((0,18),(60,82),(130,125),(210,150),(258,155))],*[(-266-a,766-b) for a,b in ((258,185),(200,180),(120,155),(50,112),(0,64))]])]),(min(s*530,s*558),max(s*530,s*558)),'fixed',E_,'A/163')
# the stop weight and its trough (A/163): a lever on a pivot, seen from the front
PT=(-766.5,810.); BC=(-885.1,757.); tr=U([ring(25,20.8).intersection(box(-30,2,30,30))]); tr=translate(tr,BC[0],BC[1]); armT=U([Polygon([(BC[0]+18.5,BC[1]+12.5),(BC[0]+13.5,BC[1]+19.5),(BC[0]+19,BC[1]+26),(PT[0]-3,PT[1]+9),(PT[0]+3,PT[1]-9),(BC[0]+22,BC[1]+16)]),hub(PT,13)]).difference(hub(PT,8.4)); armW=U([hub(PT,13),Polygon([(PT[0]-6,PT[1]),(PT[0]+4.6,753),(PT[0]+13.8,753),(PT[0]+7,PT[1])]),hub((PT[0]+9.2,753.4),6)]).difference(U([hub(PT,8.4),hub((PT[0]+9.2,753.4),1.6)]))
tw='The stop weight falls into it and tips it. Its other arm pulls the wire that lets go of the crank.'; side('Trough of the stop weight',tw,'steel',U([tr,armT]),(108,134),'trough',PT,'A/163'); side('Pin of the trough','','steel',hub(PT,8.3),(92,167),'fixed',PT,'A/163')
for y in ((92,104),(155,167)): side('Pin of the trough','','iron',U([hub(PT,15),box(PT[0]-15,PT[1],PT[0]+15,FL if y[0]<100 else FL-15.9)]).difference(hub(PT,8.35)),y,'fixed',PT,'A/163')
side('Trough of the stop weight',tw,'steel',armW,(116,127),'trough',PT,'A/163')
# raised pulleys for the two driving weights: he leaves about 11 inches for a fall of 26. The museum raised them on arms, and so do we; the outline is ours
ex='Babbage’s weights would reach the floor long before the foot of the page. The Science Museum hung them over raised pulleys. We do the same, in our own shape.'
HANG=dict(A=-453.,B=446.,r=38.,h=129.,top=32.)
part('Arms for the weights',ex,'iron',U([box(-483,-14,476,8),box(-334,8,-300,232),box(290,8,324,232)]).difference(U([*[hub((x,0),4.1) for x in (HANG['A'],-136.3,128.,HANG['B'])],hub(B5,10.65),hub(B6,10.65)])),cp(76.5,91),'fixed',E_,'the Science Museum’s change')
for x in (HANG['A'],-136.3,128.,HANG['B']): part('Pulley of the weights',ex,'brass',hub((x,0),20).difference(hub((x,0),4.1)),cp(60,69),'fixed',(x,0.),'the Science Museum’s change'); part('Pulley of the weights','','steel',hub((x,0),4),cp(58,91),'fixed',(x,0.))
part('Guide of the stop weight’s cord','He draws the cord bent aside here, clear of the clutch, but not what bends it.','brass',hub((114,505),6.4).difference(hub((114,505),2.6)),cp(-4,3),'fixed',(114.,505.),'A/166'); part('Guide of the stop weight’s cord','','steel',hub((114,505),2.5),cp(-4,91),'fixed',(114.,505.))
# ---- written out
CRANK0=298.5; out=dict(crank=CRANK0,gap=GAP,pitch=P4,teeth=N,centre=dict(H3=f3(H3),H6=f3(H6),AX=f3(AX),M2=f3(M2),A7=f3(A7),C4=f3(C4),E5=f3(E5),B5=f3(B5),B6=f3(B6),UU=f3(UU),WW=f3(WW),L3=f3(L3),PV=f3(PV),PV2=f3(PV2),V=f3(Vv),K1=f3(K1)),
 e=f3(e_),lever=f3(sw),pegL=f3(pegL),pegC=f3(pegC),dp=.25,es=1.5,tripA=[f3(v) for v in tA],tripB=[f3(v) for v in tB],let=dict(A=float(relA),B=float(relB)),aside=ASIDE,over=OVER,stops=float(STOPS),tip=[f3(v) for v in push_],
 G=G,lines=LINES,end3=END3,end6=END6,free=dict(L=float(freeL),C=float(freeC)),hold=dict(L=hL,C=hC,L2=h2L,C2=h2C),off2=dict(L=dL,C=dC),ride=f3(ride),
 foot=dict(B=polys(RB.intersection(box(90,300,140,360)),(0,0)),A=polys(RA.intersection(box(-140,300,-60,360)),(0,0)),lugB=polys(translate(lugL,*H3)),lugA=polys(translate(lugR,*H6)),stop=[STOPX-.15,WW[0]+5.6+.45]),
 mm=dict(big=float(r_(N['S5'])*np.pi/180),small=float(r_(N['R5'])*np.pi/180),col=float(r_(N1)*np.pi/180)),clutch=dict(fork=FORK,seat=float(round(SEAT_,3)),out=OUTAT,over=OVER_,wedge=WEDGE,arm=ARM,nose=FROM,need=float(round(SLIP,2)),lugs=[dict(r=L['r'],f=L['f'],x=[round(-997+v,2) for v in L['x']]) for L in OUT_],wide=WIDE,room=dict(at=float(near_[0]/4),left=f3(ROOM[near_])),ramps=[dict(r=R['r'],f=R['f'],x=[round(-997+v,2) for v in R['x']],back=-997+100.5) for R in RAMPS]),plaster=155.8,pan=PAN,floor=FL,drum=116.5,hang=HANG,parts=PARTS,side=SIDE,down=DOWN)
if 'dry' not in sys.argv: json.dump(out,open(os.path.join(WEB,'printer-table.json'),'w',encoding='utf8'),separators=(',',':'),ensure_ascii=False); print('written',os.path.getsize(os.path.join(WEB,'printer-table.json')),'bytes;',len(PARTS),'+',len(SIDE),'+',len(DOWN),'parts;',round(time.process_time(),1),'s')
