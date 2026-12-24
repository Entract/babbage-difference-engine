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
S='The long shaft under the engine carries these two cams. Once a turn they rock a lever.'
put('Cam that pushes the bars',S,'steel',cN.difference(hub((0,0),17.5)),ce(193,201.5),'cam',C4); put('Cam that brings them back',S,'steel',cM.difference(hub((0,0),17.5)),ce(206,214.5),'cam',C4)
for n,g,x in (('Lever of the bars',U([E3,hub(E5,13.)]).difference(hub(E5,7.4)),(122,131)),('Lever of the bars',U([E2,hub(E5,12.6)]).difference(hub(E5,7.4)),(193.4,201)),('Lever of the bars',U([E1,hub(E5,12.6)]).difference(hub(E5,7.4)),(206.4,214))): part(n,'The cams rock it, and its long arm slides the lower bar 13/16 inch to the back and home again.','steel',g,ce(*x) if x[0]>150 else cp(32,41),'lever',E5,'A/166')
put('Lever of the bars','','steel',ring(11.5,7.4),(cp(41,41)[0]+9.2,ce(214,214)[0]),'lever',E5)
rk_='He drew two of these rockers. While its foot is free it only goes along with the bar. When an arm of the pattern wheel stands behind its foot, it tips.'
wide=[box(-160,201,-55,220).difference(box(-148.8,190,-130.3,230)).difference(box(-106,190,-67.,230)),box(90,201,148,220).difference(slots[2])]
part('Lower bar','The lever slides it once every turn. Its peg lets the lines go.','steel',bar.difference(U(slots)),cp(29.5,43.5),'e',E_,'A/166')
for a,b in ((22,29.5),(43.5,51.5)): part('Lower bar','','steel',U([box(-160,201,-55,220),box(90,201,148,220),*[box(p,168,q,220.) for p,q in ((-349,-333),(-38,-21.5),(44.5,61.3),(359,375.5))],*[Polygon([(c[0]-10,219),(c[0]+10,219),(c[0]+7,262),(c[0]-7,262)]).union(hub(c,11)).difference(hub(c,5.2)) for c in (UU,WW)]]),cp(a,b),'e',E_)
part('Upper bar','The rocker takes it along. At the foot of a page it is thrown twice as far, and then it lets the next column go and starts the winding back.','brass',barF.difference(U([box(-90,150,-60,168.4)])),cp(31,42),'f',E_,'A/166')
for g,c,m,n in ((RB,UU,'rockB','Line rocker'),(RA,WW,'rockA','Column rocker')):
    u=g.difference(hub(c,5.2)); part(n,rk_,'steel',u.intersection(box(-500,0,500,c[1]+66)),cp(31.5,41.5),m,c,'A/166'); part(n,rk_,'steel',u.intersection(box(-500,c[1]+66,500,500)),cp(11.5,41.5),m,c)
part('Peg that lets a line go','','bright',hub(PEGv,PEGR),cp(43.5,67.5),'e',E_); part('Peg that lets a column go','','bright',hub(PEGo,PEGR),cp(42,67.5),'f',E_)
for t,h,sec,run,p,k,n in ((topL,hookL,secL,runL,B6,'L','line'),(topC,hookC,secC,runC,B5,'C','column')):
    q=lambda g: U([g,hub(p,12.6)]).difference(hub(p,8.05)); x1=f'Its hook holds the {n} pattern wheel. When the peg presses it, the wheel can turn.'; x2='The Science Museum added this second catch: it falls in before the first one lifts, so the wheel cannot run away. Its outline here is ours.'
    part(f'Catch for the {n}s',x1,'steel',q(t),cp(52.5,58.5),'hook'+k,p,'A/166'); part(f'Catch for the {n}s',x1,'steel',q(h),cp(105,109),'hook'+k,p,'A/166')
    part(f'Second catch for the {n}s',x2,'brass',q(t),cp(60,66),'run'+k,p,'the Science Museum’s change'); arm=run.difference(t).union(hub(p,12.6)).difference(hub(p,8.05)); part(f'Second catch for the {n}s',x2,'brass',arm,cp(110.1,112.9),'run'+k,p,'the Science Museum’s change'); part(f'Second catch for the {n}s',x2,'brass',sec,cp(105,112.9),'run'+k,p)
    part('Shaft of the catches','','steel',hub(p,7.9),cp(44,127),'fixed',p)
for W_,c,m,n,nn in ((WL,H3,'A3','Line pattern wheel','One tooth lets the page on by one line. Fifty lines fill it.'),(WC,H6,'A6','Column pattern wheel','One tooth for each column of figures.')):
    s=1 if c is H3 else -1; other=[(97,101,pattern([ (fL if s>0 else fC)-s*12*i for i in range(28)] if s>0 else [fC],s)),(113,117,pattern([fL-6.0*i for i in range(60)] if s>0 else [fC,fC+110,fC+196],s)),(121,125,ring(R1,1).union(hub((0,0),20)))]
    put(n,nn+' A weight pulls it round.','brass',W_.difference(hub((0,0),9.6)),cp(105,109),m,c)
    for a,b,g in other: put('Spare pattern wheel','Four stand side by side, for pages set out in other ways.','brass',g.difference(hub((0,0),9.6)),cp(a,b),m,c)
    for a,b in ((101,105),(109,113),(117,121)): put(n,'','brass',ring(105,9.6),cp(a,b),m,c)
    put('Drum of the weight','The cord of the weight is wound on it.','iron',ring(116.5,9.6),cp(58,71),m,c); put('Drum of the weight','','iron',ring(121,9.6),cp(56.5,58),m,c); put('Drum of the weight','','iron',ring(121,9.6),cp(71,72.5),m,c)
aL3=U([hub((0,0),21.3),Polygon([(-20,-9.6),(-129.5,-5.8),(-129.5,5),(-20,9.6)])]).difference(hub((0,0),9.6)); lugL=box(-130.4,-2.,-122.5,1.8); lugR=box(121.6,-2.,129.1,1.8)
for g,l,c,m in ((aL3,lugL,H3,'A3'),(U([hub((0,0),21.3),Polygon([(20,-9.6),(129.1,-5.8),(129.1,5),(20,9.6)])]).difference(hub((0,0),9.6)),lugR,H6,'A6')): put('Arm for the end of a page' if m=='A3' else 'Arm for the last column','Its lug comes to stand behind the rocker’s foot.','steel',g,cp(-1,8),m+'arm',c); put('Arm for the end of a page' if m=='A3' else 'Arm for the last column','','bright',l,cp(8,18.5),m+'arm',c)
gn='He gives the size of these wheels and the pitch of 0.4 inch. The number of teeth is ours.'
put('Wheel on the line shaft',gn,'brass',gear(42,0,9.6),cp(-22,-5),'A3',H3); put('Winding wheel',gn,'brass',gear(71,pW,11.8),cp(-22,-5),'A4',AX); put('Wheel of the winding clutch','It hangs loose on the long shaft. At the foot of a column the clutch takes it round once and winds the trays back to the top.','brass',gear(52,pS,17.5),cp(-43,-5),'S2',C4); put('Wheel that moves the trays',gn,'brass',gear(42,pU,11.),cp(-22,-5),'A7',A7); put('Wheel on the column shaft',gn,'brass',gear(42,p6,9.6),cp(-43.5,-26.5),'A6',H6); put('Column winding wheel','When the winding wheel is shifted across to it, the columns can be wound back. That is done by hand.','brass',gear(48,pM,9.),cp(-43.5,-26.5),'M2',M2)
part('Shaft of the line pattern wheels','','steel',hub(H3,9.5),cp(-66,128),'A3',H3); part('Shaft of the column pattern wheels','','steel',hub(H6,9.5),(cp(128,128)[0],te(276,276)[0]),'A6',H6); part('Shaft of the winding wheel','','steel',hub(AX,11.7),cp(-62,91),'fixed',AX); part('Shaft of the column winding wheel','','steel',hub(M2,8.9),cp(-62,-20),'fixed',M2)
part('Shaft of the lever','','steel',hub(E5,7.3),(cp(91,91)[0],ce(222,222)[0]),'fixed',E5)
# trips and stop
part('Column trip','It keeps the stop weight from falling. The column rocker pushes it aside when the last column is being set.','steel',TA.difference(hub(PV,4.4)),cp(12.5,19.5),'tripA',PV,'A/166'); part('Line trip','It keeps the stop weight from falling. The line rocker pushes it aside at the foot of the page.','steel',TB.difference(hub(PV2,4.4)),cp(22.5,29),'tripB',PV2,'A/166')
part('Column rocker','','steel',Polygon([(-78,273),(-45.5,273),(-45,271),(-41,269.3),(-37.6,271.5),(-37,279),(-78,285)]).difference(hub(WW,12.2)),cp(12.5,41.5),'rockA',WW); part('Line rocker','','steel',Polygon([(108,262.5),(108,273.4),(77.8,273.4),(74,277.4),(70.5,273.5),(70.5,267)]).difference(hub(UU,12.2)),cp(22.5,41.5),'rockB',UU)
part('Shaft of the trips','','steel',hub(PV,4.3),cp(12,91),'fixed',PV); part('Shaft of the trips','','steel',hub(PV2,4.3),cp(12,91),'fixed',PV2); part('Shaft of the stop pulley','','steel',hub(L3,6.1),cp(-3,91),'fixed',L3)
sp='Two arms hold it, one behind each trip. Only when both trips are aside at once does it turn, and the stop weight falls.'
part('Stop pulley',sp,'brass',hub(L3,63.8).difference(hub(L3,6.2)),cp(-1.6,.8),'stop',L3,'A/166'); part('Stop pulley',sp,'steel',U([L2,hub3]).difference(hub(L3,6.2)),cp(12.5,19.5),'stop',L3); part('Stop pulley',sp,'steel',U([L3p,hub3]).difference(hub(L3,6.2)),cp(22.5,29),'stop',L3); part('Stop pulley','','steel',hub(L3,9.4).difference(hub(L3,6.2)),cp(.8,29),'stop',L3)
part('Stop for the rocker’s foot','','iron',box(STOPX,346,STOPX+9,357.5).union(box(STOPX,352,STOPX+9,366)),cp(12,22),'fixed',E_); part('Stop for the rocker’s foot','','iron',box(STOPX,346,STOPX+9,472),cp(19,22.3),'fixed',E_); part('Stop for the rocker’s foot','','iron',box(STOPX,460,STOPX+9,472),cp(19,76.6),'fixed',E_)
# clutch
bw=[polar(1,-42),polar(1,138)]; barC=shapely.LineString([tuple(polar(112,-42)),tuple(polar(112,138))]).buffer(9.5,cap_style='flat').union(hub((0,0),23)).difference(hub((0,0),17.5)); OUTR,INR=92.,68.; lug=lambda r,a,w: rotate(box(r-6.5,-w,r+6.5,w),a,origin=(0,0))
c_='It turns with the long shaft all the time. When the upper bar is thrown far, it is pushed along the shaft and takes the winding wheel with it.'
put('Winding clutch',c_,'steel',barC,ce(64,72),'clutch',C4); put('Winding clutch',c_,'bright',lug(OUTR,-42,6),ce(72,97),'clutch',C4); put('Winding clutch',c_,'bright',lug(INR,138,5),ce(72,97),'clutch',C4); put('Winding clutch',c_,'steel',ring(26,17.5),ce(13,64),'clutch',C4)
for a,b in ((22,30.5),(48.5,57)): put('Winding clutch',c_,'steel',ring(36,17.5),ce(a,b),'clutch',C4)
LW=float(np.degrees(12.3/OUTR)); put('Wheel of the winding clutch','','bright',U([lug(OUTR,0,6),lug(INR,180,3.4)]),ce(100,116.5),'lugs',C4)
ramp=Polygon([(.7,0),(41,0),(41,19.5),(.7,0)])
fk=ring(33,26.6).intersection(box(-40,-40,40,8)); put('Clutch lever','The wedge on the upper bar pushes its top aside, and its fork slides the clutch.','steel',fk,ce(32.5,46.5),'fork',C4)
# ---- table: frame, slides, carriages, trays
FR='The table that carries the trays stands on the machine’s own legs.'
wallF=U([box(-557,239.5,557,440.5)]).difference(U([shapely.box(a,b,c,d).buffer(14) for a,b,c,d in ((-530,310,-400,400),(395,310,530,400))])).difference(U([hub(c,r) for c,r in ((H3,10.5),(H6,10.5),(A7,12.8),(M2,8.95),(AX,12.5))])).difference(box(-545,425,545,445)); part('Table frame',FR,'iron',wallF,te(0,12.5),'fixed',E_,'A/147, A/166')
part('Table frame',FR,'iron',box(-557,239.5,557,425).difference(U([shapely.box(a,b,c,d).buffer(20) for a,b,c,d in ((-520,310,-360,385),(-300,310,-60,385),(0,310,60,385),(180,310,330,385),(385,310,520,385))])).difference(hub(A7,12.8)),te(609,623),'fixed',E_,'A/147')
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
for a,b in ((311,323),(573,585)): part('Rack of the large tray','','brass',bigR,te(a,b),'big',E_,'A/147'); put('Wheel under the large tray','It turns with the shaft, and slides along it when the trays go to the next column.','brass',gear(40,-90+4.5+0*pU,11.),te(a,b),'A7x',A7,'A/147'); part('Rack of the large tray','','iron',box(637,186,647,yR-8.2).union(box(196,186,206,yR-8.2)),te(a,b),'big',E_)
part('Rack of the small tray','','brass',smallR,te(443,455),'small',E_,'A/147'); put('Wheel under the small tray','It is two fifths the size of the wheels beside it, so this tray moves two fifths as far.','brass',gear(16,-90+360/32,11.),te(443,455),'A7x',A7,'A/147'); part('Rack of the small tray','','iron',U([box(-60,186,-48,yr-3.4),box(-60,yr-7,92,yr-3.4)]),te(443,455),'small',E_)
part('Shaft that moves the trays','','steel',hub(A7,10.9),(cp(-2.4,-2.4)[0],te(622,622)[0]),'A7',A7,'A/147')
# along the front-to-back shaft: outlines in (along the engine, down), run from back to front
SIDE=[]
def side(name,note,mat,shape,y,mv,o,src='A/147'): SIDE.append(dict(name=name,note=note,mat=mat,p=polys(translate(shape,*o) if mv in('K1',) else shape,o),y=[float(y[0]),float(y[1])],mv=mv,o=[float(v) for v in o],src=src))
K1=(-832+312.,Y1); side('Column shaft','A pair of bevel wheels brings the turning of the column pattern wheel to it.','steel',hub((0,0),12.9),(-600,630),'K1',K1)
for s in (-1,1): side('Table frame',FR,'iron',box(-832,269,-209,425).difference(hub(K1,13.05)),(min(s*557,s*570),max(s*557,s*570)),'fixed',E_)
for s in (-1,1): side('Wheel for the columns','It moves the upper carriage across, by a rack.','brass',gear(N1,-90+180/N1,13.),(min(s*575,s*589),max(s*575,s*589)),'K1',K1); side('Rack for the columns','','brass',rack(K1[0]-14,K1[0]+COL+16,yK,-1,9.,K1[0]),(min(s*575,s*589),max(s*575,s*589)),'dx',E_); side('Rack for the columns','','iron',U([box(K1[0]-14,247,K1[0]+4,yK-8.9),box(K1[0]+COL-2,247,K1[0]+COL+16,yK-8.9)]),(min(s*573,s*589),max(s*573,s*589)),'dx',E_)
Vv=(cp(46,64)[0]+9.,320.); xF=ce(32.5,46.5); side('Clutch lever','The wedge on the upper bar pushes its top aside, and its fork slides the clutch.','steel',Polygon([(Vv[0]-7,170),(Vv[0]+5.,170),(Vv[0]+9,320),(xF[1],560),(xF[1],C4[1]-26),(xF[0],C4[1]-26),(xF[0],560),(Vv[0]-9,320)]).difference(hub(Vv,5.1)),(-9.5,.7),'levV',Vv,'A/166'); side('Pin of the clutch lever','','steel',hub(Vv,5.),(-21,13),'fixed',Vv,'A/166')
for y in ((-21,-10.5),(1.7,13)): side('Pin of the clutch lever','','iron',U([hub(Vv,11),box(Vv[0]-36,309,Vv[0],331)]).intersection(box(cp(76.5,76.5)[0],300,Vv[0]+20,340)).difference(hub(Vv,5.1)),y,'fixed',Vv,'A/166')
# plates of the control
def plate(holes): return U([box(-372,285,372,430).buffer(14),box(-345,220,-292,300),box(282,220,335,300),hub(B5,25),hub(B6,25),box(-186,420,-112,E5[1]+22),box(20,420,134,517),box(-45,248,40,300).buffer(4)]).difference(U([*[shapely.box(*b).buffer(16) for b in ((-190,310,-120,400),(60,310,120,330),(-20,390,0,410))],*[hub(c,r+.15) for c,r in holes]]))
part('Plate of the control','','iron',plate([(H3,9.6),(H6,9.6),(AX,11.7),(E5,7.4),(B5,8),(B6,8),(PV,4.4),(PV2,4.4),(L3,6.2),((114,505),2.55)]).difference(box(-13,150,4,300)),cp(76.5,91),'fixed',E_,'A/166')
part('Plate of the control','','iron',U([box(-186,425,-112,E5[1]+22),box(20,425,125,AX[1]+30)]).difference(U([hub(E5,11.7),hub(AX,11.8)])),te(-14,0) if 0 else te(0,12.5),'fixed',E_,'A/166')
for x in (-385,385): part('Plate of the control','','iron',hub((x,307),13),(cp(76.5,76.5)[0],te(0,0)[0]),'fixed',E_); part('Plate of the control','','iron',hub((x*.96,418),13),(cp(76.5,76.5)[0],te(0,0)[0]),'fixed',E_)
# ---- legs and floor (A/163)
FL=844.; leg='Legs from Babbage’s general view, A/163. It shows them from the front only; their depth here is ours.'
for s in (-1,1):
    for w in ((12.5,55),(566,608.5)): part('Leg of the table',leg,'iron',box(min(s*520,s*568),425,max(s*520,s*568),FL),te(*w),'fixed',E_,'A/163')
    side('Leg of the table',leg,'iron',U([Polygon([*[(-777+a*1.0,766-b) for a,b in ((0,18),(60,82),(130,125),(210,150),(258,155))],*[(-777+a,766-b) for a,b in ((258,185),(200,180),(120,155),(50,112),(0,64))]]),Polygon([*[(-266-a,766-b) for a,b in ((0,18),(60,82),(130,125),(210,150),(258,155))],*[(-266-a,766-b) for a,b in ((258,185),(200,180),(120,155),(50,112),(0,64))]])]),(min(s*530,s*558),max(s*530,s*558)),'fixed',E_,'A/163')
    side('Plinth',leg,'iron',box(ce(-46,0)[0],766.6,-120,FL),(min(s*512,s*576),max(s*512,s*576)),'fixed',E_,'A/163')
part('Plinth',leg,'iron',box(-512,790,512,FL),ce(-46,-4),'fixed',E_,'A/163'); part('Bearing of the long shaft','','iron',U([box(-50,690,42,FL),hub(C4,40)]).difference(hub(C4,17.5)),ce(-46,-4),'fixed',E_,'A/163')
# the stop weight and its trough (A/163): a lever on a pivot, seen from the front
PT=(-766.5,810.); BC=(-885.1,757.); tr=U([ring(25,20.8).intersection(box(-30,2,30,30))]); tr=translate(tr,BC[0],BC[1]); armT=U([Polygon([(BC[0]+22,BC[1]+16),(BC[0]+19,BC[1]+26),(PT[0]-3,PT[1]+9),(PT[0]+3,PT[1]-9)]),hub(PT,13)]).difference(hub(PT,8.4)); armW=U([hub(PT,13),Polygon([(PT[0]-6,PT[1]),(PT[0]+4.6,753),(PT[0]+13.8,753),(PT[0]+7,PT[1])]),hub((PT[0]+9.2,753.4),6)]).difference(U([hub(PT,8.4),hub((PT[0]+9.2,753.4),1.6)]))
tw='The stop weight falls into it and tips it. Its other arm pulls the wire that lets go of the crank.'; side('Trough of the stop weight',tw,'steel',U([tr,armT]),(108,134),'trough',PT,'A/163'); side('Pin of the trough','','steel',hub(PT,8.3),(92,167),'fixed',PT,'A/163')
for y in ((92,104),(155,167)): side('Pin of the trough','','iron',U([hub(PT,15),box(PT[0]-15,PT[1],PT[0]+15,FL if y[0]<100 else 825)]).difference(hub(PT,8.35)),y,'fixed',PT,'A/163')
side('Trough of the stop weight',tw,'steel',armW,(116,127),'trough',PT,'A/163')
# raised pulleys for the two driving weights: he leaves about 11 inches for a fall of 26. The museum raised them on arms, and so do we; the outline is ours
ex='Babbage’s weights would reach the floor long before the foot of the page. The Science Museum hung them over raised pulleys. We do the same, in our own shape.'
part('Arms for the weights',ex,'iron',U([box(-440,-14,440,8),box(-334,8,-300,232),box(290,8,324,232)]).difference(U([*[hub((x,0),4.1) for x in (-410,-136.3,128.,410)],hub(B5,8.05),hub(B6,8.05)])),cp(76.5,91),'fixed',E_,'the Science Museum’s change')
for x in (-410,-136.3,128.,410): part('Pulley of the weights',ex,'brass',hub((x,0),20).difference(hub((x,0),4.1)),cp(60,69),'fixed',(x,0.),'the Science Museum’s change'); part('Pulley of the weights','','steel',hub((x,0),4),cp(58,91),'fixed',(x,0.))
part('Guide of the stop weight’s cord','He draws the cord bent aside here, clear of the clutch, but not what bends it.','brass',hub((114,505),6.4).difference(hub((114,505),2.6)),cp(-4,3),'fixed',(114.,505.),'A/166'); part('Guide of the stop weight’s cord','','steel',hub((114,505),2.5),cp(-4,91),'fixed',(114.,505.))
# ---- written out
CRANK0=298.5; out=dict(crank=CRANK0,gap=GAP,pitch=P4,teeth=N,centre=dict(H3=f3(H3),H6=f3(H6),AX=f3(AX),M2=f3(M2),A7=f3(A7),C4=f3(C4),E5=f3(E5),B5=f3(B5),B6=f3(B6),UU=f3(UU),WW=f3(WW),L3=f3(L3),PV=f3(PV),PV2=f3(PV2),V=f3(Vv),K1=f3(K1)),
 e=f3(e_),lever=f3(sw),pegL=f3(pegL),pegC=f3(pegC),dp=.25,es=1.5,tripA=[f3(v) for v in tA],tripB=[f3(v) for v in tB],let=dict(A=float(relA),B=float(relB)),aside=ASIDE,over=OVER,stops=float(STOPS),tip=[f3(v) for v in push_],
 G=G,lines=LINES,end3=END3,end6=END6,free=dict(L=float(freeL),C=float(freeC)),hold=dict(L=hL,C=hC,L2=h2L,C2=h2C),off2=dict(L=dL,C=dC),ride=f3(ride),
 foot=dict(B=polys(RB.intersection(box(90,300,140,360)),(0,0)),A=polys(RA.intersection(box(-140,300,-60,360)),(0,0)),lugB=polys(translate(lugL,*H3)),lugA=polys(translate(lugR,*H6)),stop=[STOPX-.15,WW[0]+5.6+.45]),
 mm=dict(big=float(r_(N['S5'])*np.pi/180),small=float(r_(N['R5'])*np.pi/180),col=float(r_(N1)*np.pi/180)),clutch=dict(lug=LW,out=305.,over=4.,ramp=.5,arm=float((C4[1]-320)/(320-176)),need=16.),plaster=155.8,pan=PAN,floor=FL,drum=116.5,parts=PARTS,side=SIDE)
if 'dry' not in sys.argv: json.dump(out,open(os.path.join(WEB,'printer-table.json'),'w',encoding='utf8'),separators=(',',':'),ensure_ascii=False); print('written',os.path.getsize(os.path.join(WEB,'printer-table.json')),'bytes;',len(PARTS),'+',len(SIDE),'parts;',round(time.process_time(),1),'s')
