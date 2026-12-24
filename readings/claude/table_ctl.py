"""What moves the plaster trays (t-152): the control of Babbage's sheet A/166. Shapes and contacts. table.py writes them out.
Read off gridded enlargements (scratch z2.py), circles fitted to the ink. In mm on the end view: x to the front, y DOWN, about the printer's cam shaft 2D. Angles: plus = clockwise on the sheet.
Along the engine: CP is the distance down the plan of A/166; page x = -885.5 - CP."""
import numpy as np, shapely
from shapely.geometry import Polygon, Point, box
from shapely.affinity import rotate, translate
A=lambda *v: np.array(v,float); hub=lambda c,r: Point(*c).buffer(r,48); U=shapely.union_all
P4=.4*25.4                                                   # tooth pitch 0.4 in: his drawn radii and distances fit it to 0.4 mm. The counts are OURS
r_=lambda n: n*P4/2/np.pi
H3,H6=A(224.4,354.9),A(-232.8,354.9)                         # pattern wheels' shafts, 18 in apart on A/147 and A/166
C4=A(-4.22,638.96); GAP=9.04                                 # the long shaft, as built from A/167. A/147 with A/166 would have it 9 mm lower: levers 5E3 and 5B are that much shorter here. OURS
N=dict(B3=42,W4=71,S2=52,M2=48,U7=42,S5=40,R5=16,K1=28)
def meet(a,ra,b,rb,near):                                    # the point at ra from a and rb from b
    d=np.hypot(*(b-a)); u=(b-a)/d; x=(ra*ra-rb*rb+d*d)/2/d; h=np.sqrt(ra*ra-x*x); q=[a+u*x+s*h*A(-u[1],u[0]) for s in (1,-1)]; return min(q,key=lambda p: np.hypot(*(p-near)))
j=.15; AX=meet(C4,r_(N['S2']+N['W4'])+j,H3,r_(N['W4']+N['B3'])+j,A(80.7,468.5)); M2=meet(H6,r_(N['B3']+N['M2'])+j,AX,r_(N['M2']+N['W4'])+j,A(-89.8,381.)); A7=H3+A(-106.4,-83.3)*(r_(84)+j)/np.hypot(106.4,83.3)
B5,B6=A(-317.,236.),A(307.1,236.); PV,PV2,L3=A(-21.8,263.3),A(13.6,263.),A(18.3,346.)
UU,WW=A(118.2,273.4),A(-87.4,273.); E5=A(-149.9,510.7-GAP)
def polar(r,a): return A(r*np.cos(np.radians(a)),r*np.sin(np.radians(a)))
def arc(r,a,b,c=(0,0),n=None): return [tuple(polar(r,t)+c) for t in np.linspace(a,b,n or max(2,int(abs(b-a)/2)+1))]
# ---- cams 4R1 and 4R2 about 4C, and lever 5E
R0,RI=128.7,116.7; an=lambda x,y: np.degrees(np.arctan2(y,x))
n_=Polygon(arc(RI,an(60.2,-101),360+an(7.2,-117))+[(38.2,-124.)]); m_=Polygon(arc(R0,an(-120.8,-46)+0,an(-127.8,14)-360+360,n=2)[:1]+[(-115.8,-18),(-116.8,-13)]+arc(R0,an(-127.8,14),an(-120.8,-46)+0,n=170))
a3,a4=an(-120.8,-46)%360,an(-127.8,14)%360                   # the dip lies between
m_=Polygon([tuple(polar(R0,a3)),(-115.8,-18),(-116.8,-13),tuple(polar(R0,a4))]+arc(R0,a4,a3-360))
E2=translate(Polygon([(-149,499),(-28,503),(-10,511),(10,516),(34,516.5),(34,524),(3,531),(-5,528),(-25,520),(-50,517),(-149,522.4)]),0,-GAP)
E1=translate(Polygon([(-161.4,512),(-160,631),(-152,645),(-147,668),(-147,694.5),(-140,695),(-137,680),(-132,661),(-138,647),(-143,630),(-145,612),(-143,580),(-138.6,512)]),0,-GAP)
E3=U([Polygon([(-161,E5[1]),(-146,217),(-133,217),(-139,E5[1])]),hub((-139.6,210.6),9.)]); HEAD=np.hypot(-139.6-E5[0],210.6-E5[1])
cam=lambda c,t: translate(rotate(c,-t,origin=(0,0)),*C4)      # the shaft turns anticlockwise
hit=lambda a,b: a.intersects(b) and a.intersection(b).area>.004
def bis(f,a,b,e=.002):                                       # f(a) false, f(b) true: the last place that is still free
    while abs(b-a)>e: m=(a+b)/2; a,b=(a,m) if f(m) else (m,b)
    return a
def lever(t):
    n,m=cam(n_,t),cam(m_,t); g=lambda E,s: rotate(E,-s,origin=tuple(E5))
    lo=-bis(lambda q: hit(g(E2,-q),n),-7.,1.2) if hit(g(E2,-1.2),n) else -1.2; hi=bis(lambda s: hit(g(E1,s),m),-1.2,7.) if hit(g(E1,7.),m) else 7.
    return lo,hi
# ---- bars. e, f: how far the lower and the upper bar stand to the back of where he drew them
bar=box(-415,201,430,220); slots=[box(-148.8,190,-130.3,230),box(-106,190,-67.,230),box(101.7,190,138.3,230)]
barE=U([bar.difference(U(slots)),*[box(a,168,b,220) for a,b in ((-349,-333),(-38,-21.5),(44.5,61.3),(359,375.5))],Polygon([(-96.8,219),(-76.8,219),(-79.5,262),(-93.5,262)]),Polygon([(108.5,219),(128,219),(125.3,262),(111.5,262)])])
barF=U([box(-357.5,168.5,401,184.5),box(115.6,184,124.2,195),box(134.4,184,143.,195),box(-89.2,158,-80.6,169),box(-71.6,158,-63,169)])
PEGe,PEGv=A(-286.6,210.5),A(334.4,210.); PEGo=A(-273.5,177.); PEGR=4.4
def rocker(c,s):                                             # he drew the same rocker twice. s: x of its axis; c: which one
    g=lambda q: [(x+c[0],y+c[1]) for x,y in q]
    return U([Polygon(g([(8.8,-85),(15.6,-84.5),(16.4,-72),(20,-69.),(20,-62.),(15.8,-60),(9,-12),(-7,-12),(6,-76)])),hub(c,13.7),Polygon(g([(-9,10),(4.6,10),(-2.4,62),(-2.,70),(1.2,75.4),(5.6,77.4),(5.6,83.6),(-13.6,83.6)]))])
RB=rocker(UU,1); RA=rocker(WW,1); RB=U([RB,Polygon([(108,262.5),(108,273.4),(77.8,273.4),(74,277.4),(70.5,273.5),(70.5,267)])]); RA=U([RA,Polygon([(-78,273),(-45.5,273),(-45,271),(-41,269.3),(-37.6,271.5),(-37,279),(-78,285)])])
STOPX=UU[0]+5.6+.6                                           # the fixed end stop, faint blue on the plan of A/166
# ---- catches
R1,R2=129.1,121.9                                            # pattern wheel, over and under the teeth
hookL=Polygon([(300,247),(318,240),(345,281),(341.5,289),(328.2,284.2),(334.6,279.8)]); topL=Polygon([(299.6,228),(306.6,166),(312,166),(312.8,228)])
catchL=U([hookL,topL,hub(B6,12.6),Polygon([(298.6,244),(299.4,262),(304.6,262.6),(306,246)])])
hookC=Polygon([(-309,226.8),(-268.4,219),(-265.2,234.4),(-273.4,228.4),(-305,239.5)]); topC=Polygon([(-324.6,228),(-318.,166),(-309.6,166),(-309.4,228)])
catchC=U([hookC,topC,hub(B5,12.6),Polygon([(-325.6,244),(-324.4,261),(-318.4,262.4),(-318,246)])])
tip=lambda g,c: g.distance(Point(*c))
def turned(g,s,c): return rotate(g,s,origin=tuple(c))
def pushed(arm,c,peg,e,lim=20):                              # anticlockwise swing that the peg gives this arm when the bar has gone e to the back
    p=hub((peg[0]-e,peg[1]),PEGR); f=lambda s: hit(turned(arm,-s,c),p)
    if not f(0): return 0.
    return -bis(lambda q: f(-q),-lim,0.)
freeL=bis(lambda s: tip(turned(hookL,-s,B6),H3)>R1+.3,0,15); freeC=bis(lambda s: tip(turned(hookC,-s,B5),H6)>R1+.3,0,15)
G=360/53                                                     # one line of the pattern wheel. A full ring of 53 teeth, for 50 lines: the second catch meets the ring six teeth away from the first and needs teeth there too. OURS
tooth=lambda a,s: Polygon([tuple(polar(R2-1,a)),tuple(polar(R1,a)),tuple(polar(R1,a-s*.8)),tuple(polar(R2-1,a-s*2.4))])     # a radial face, and a slope behind it that lifts the catch when the wheel is wound back. s: the way it turns
def face(hook,c,s):                                          # polar angle of a tooth's face when it comes to rest on the catch
    f=lambda a: hit(translate(tooth(a,s),*c),hook); a0=np.degrees(np.arctan2(*(A(*hook.centroid.coords[0])-c)[::-1])); a=a0-s*9
    while not f(a): a+=s*.05
    return a
fL=face(hookL,H3,1); fC=face(hookC,H6,-1)
# the second catches, after the museum's idea: they catch the wheel while the first is out. Their shapes and places are OURS
dL,dC=3.4,60.
def second(c,piv,ang,s):                                     # tip whose face lies at polar angle ang about c; s: the way the wheel turns
    q=lambda r,a: tuple(polar(r,a)+c); return Polygon([q(R1+.35,ang),q(R1+12,ang),q(R1+15,ang+s*5),q(R1+9,ang+s*1.5),q(R1+.8,ang+s*.8)])
def arm2(t,piv,c,s): p=A(*t.centroid.coords[0]); return U([t,shapely.LineString([tuple(piv),tuple(p)]).buffer(5.).difference(hub(c,R1+7.)),hub(piv,12.6)])
kL=round((-76-fL)/G-.5); aL=fL+kL*G+dL; secL=second(H3,B6,aL,1); runL=U([arm2(secL,B6,H3,1),topL])
aC=180+38.; dC=(fC-aC)%360; secC=second(H6,B5,aC,-1); runC=U([arm2(secC,B5,H6,-1),topC])

# ---- the two trips and the stop pulley (read on a closer enlargement; his dashed lines show each let go)
T1=U([Polygon([(-29.6,264),(-14.5,268),(-17,274),(-22,283),(-37.8,320.6),(-45,318.8),(-29.4,265)]),hub(PV,7.9)]); T2=Polygon([(-67.2,258),(-21,256.8),(-24,270),(-67.2,264.8)]); TA=U([T1,T2])
S1=Polygon([(6.4,261.6),(-24.4,291.6),(-19,296.4),(11.,273.6),(12,262)]); S2=Polygon([(20.8,267.4),(24,272),(29,276),(35,278),(78.3,279.2),(76.6,285.8),(37,288.6),(28,287),(20,282.4),(12.4,275),(9,268)]); TB=U([S1,S2,hub(PV2,7.9)])
L2=Polygon([(-45.6,319.2),(-47.4,324.2),(9,349.8),(13,337.4)]); L3p=Polygon([(-24.2,291.8),(-28.2,295.),(9.4,343.4),(18.6,336)])
CUTA=Polygon([(-45.6,319.2),(13,337.4),(13,300),(-45.6,300)]); hub3=hub(L3,10.2)
def trip(T,piv,rk,rp,sg,e,phi):                              # how far a rocker, tilted phi with the bar e to the back, turns the trip
    a=translate(rotate(rk,-phi,origin=tuple(rp)),-e,0); f=lambda s: hit(turned(T,sg*s,piv),a)
    return 0. if not f(0) else bis(f,24.,0.)
def letgo(T,piv,sg,L):                                       # the least swing with which the pulley's arm L can pass by
    g=[rotate(L,q,origin=tuple(L3)) for q in np.arange(.5,14,1.)]; return bis(lambda s: not any(hit(turned(T,sg*s,piv),x) for x in g),0.,24.) if any(hit(T,x) for x in g) else 0.
# once let go, how far the pulley's arms hold each trip aside as they go by, and where the line trip's tail stops them for good
def aside(T,piv,L,q):
    g=rotate(L,q,origin=tuple(L3)); return next((float(s) for s in np.arange(0,12,.1) if not hit(turned(T,s,piv),g)),None)
STOPS=next(q for q in np.arange(30.,46.,.1) if aside(TB,PV2,L3p,q) is None)-.1
ASIDE={k:[aside(T,p,L,min(q,STOPS)) for q in range(0,int(STOPS)+2)] for k,T,p,L in (('A',TA,PV,L2),('B',TB,PV2,L3p))}
def over(q):                                                 # and the furthest the line trip may still stand aside when the arm comes there
    g=rotate(L3p,q,origin=tuple(L3)); lo=aside(TB,PV2,L3p,q); s=next((float(s) for s in np.arange(lo,14,.1) if hit(turned(TB,s,PV2),g)),None); return 99. if s is None else s-.1
OVER=[over(min(q,STOPS)) for q in range(0,int(STOPS)+2)]
