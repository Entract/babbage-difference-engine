"""The clutch in the crank's drive (t-154): bolt 3K, body 1J, the bevel wheel's lugs 7S, scoop lever 9D with its lozenge. Read from A/159 (plan and end view, full size); wire and pulleys from A/163.
Lengths in mm about the crank's axis where the bolt's pivot crosses it: x along the crank to the handle, r out from the axis, f to the front. python -X utf8 clutch.py [dry]"""
import json, os, sys, numpy as np
from shapely.geometry import Polygon, Point, box
from shapely.affinity import rotate, translate
from shapely.ops import unary_union as U
H = os.path.dirname(os.path.abspath(__file__)); WEB = os.path.join(H,'../../site')
S, X0, Y0, B = 11.56, 4887., 4284., 3547.                    # px per mm (from the pivots of the cam followers on the same sheet), bolt's pivot, cam shaft
pl = lambda P: [[round((x-X0)/S,3),round((y-Y0)/S,3)] for x,y in P]
bolt = pl([(4838,3430),(4937,3430),(4941,5365),(4922,5365),(4922,5491),(4860,5491),(4863,5365),(4843,5365)])
lug = pl([(4673,5183),(4916,5183),(4927,5344),(4833,5344)]); body = pl([(4655,3430),(4762,3430),(4762,5140),(4655,5140)])
loz = pl([(4952,4514),(4935,4488),(4925,4460),(4921,4430),(4919,4390),(4919,4352),(4975,4120),(4998,4015),(5008,4003),(5022,4000),(5036,4003),(5046,4015),(5052,4097),(4958,4495)])
loz = [[round(x+.3,3),y] for x,y in loz]                     # OURS: .3 mm towards the handle. As read, it brushes the bolt by .26 mm on an ordinary turn
piv = pl([(4978,2703)])[0]; eye = pl([(4987,6200)])[0]
# his two drawn positions of the lozenge: do they turn about that pivot?
top, tip = (5022-4946)/(2703-4000), (4952-4847)/(2703-4514); print('lever swing from the lozenge’s top %.2f, from its tip %.2f degrees' % (np.degrees(top),np.degrees(tip)))
home = -np.degrees((top+tip)/2)          # and .6 degrees more, OURS: tipped as he dotted it (5.4 degrees), the short end of the bolt would stand .5 mm inside the body
R = lambda q: round(q/S,2)
c = dict(at=round((X0-B)/S,2),bolt=bolt,lug=lug,body=body,lozenge=loz,pivot=piv,eye=eye,home=round(float(home)+.6,2),half=R(75),reach=[98.1,104.4],scoop=round((6200-2703)/S,1))
# end view, about the axis: first number towards the long end of the bolt
C0 = (2172.,7290.); ev = lambda P: Polygon([((C0[0]-x)/S,(C0[1]-y)/S) for x,y in P]); hub = lambda r: Point(0,0).buffer(r,64); w = 6.45
oval = lambda a,b: U([Point(s*(a-b),0).buffer(b,64) for s in (-1,1)]+[box(-(a-b),-b,a-b,b)])
ring = oval(59.9,42.6).difference(oval(47.6,34.4)).difference(box(-6.4,-50,6.4,50)); boss = U([ev([(2064,7010),(2050,6960),(2035,6892),(2300,6892),(2285,6960),(2270,7010)]),ev([(2064,7570),(2050,7620),(2035,7688),(2300,7688),(2285,7620),(2270,7570)])])
flange = hub(74.).intersection(box(-90,-27.2,90,27.2)); rim = flange.difference(hub(64.6)); slot = box(-90,-w-.08,90,w+.08)
def rings(g): return [[[[round(x,2),round(y,2)] for x,y in list(q.coords)[:-1]] for q in (p.exterior,*p.interiors)] for p in (g.geoms if hasattr(g,'geoms') else [g])]
px = lambda x: round((x-X0)/S,2); P = []
def part(name,note,mat,mv,kind,shape,span,src='A/159'): P.append(dict(name=name,note=note,mat=mat,mv=mv,kind=kind,p=rings(shape) if kind != 'turned' else shape,x=[round(min(span),2),round(max(span),2)] if span else None,src=src))
bn = 'It joins the crank to the bevel wheel. It can tip on two screws. Upright, its long end stands between two lugs of the wheel and drives it. Tipped, it passes them by.'
part('Bolt of the clutch',bn,'copper','bolt','x',U([ring,box(47.7,-w,92.7,w),box(-73.9,-w,-47.7,w)]),(px(4839),px(4937))); part('Bolt of the clutch',bn,'copper','bolt','x',box(92.6,-w,104.4,w),(px(4861),px(4922)))
eyes = Point(0,0).buffer(13.4,48).difference(Point(0,0).buffer(6.35,32)); part('Bolt of the clutch',bn,'copper','bolt','v',eyes,(34.5,42.6)); part('Bolt of the clutch',bn,'copper','bolt','v',eyes,(-42.6,-34.5))
jn = 'It is keyed to the crank’s shaft and turns with it. Its two slots carry the bolt round.'
part('Body of the clutch',jn,'steel','hand','x',flange.difference(hub(19.6)),(px(4655),px(4762))); part('Body of the clutch',jn,'steel','hand','x',rim.difference(slot),(px(4762),px(4962)))
part('Body of the clutch',jn,'steel','hand','x',U([boss,hub(27.2)]).difference(hub(19.6)),(px(4762),px(5068))); part('Body of the clutch',jn,'steel','hand','x',hub(29).difference(hub(19.6)),(px(5068),203.7-(X0-B)/S))
for s in (1,-1): part('Screws of the bolt','The bolt tips on these two screws.','steel','hand','v',Point(0,0).buffer(6.2,32),(s*34.5,s*43.6)); part('Screws of the bolt','','steel','hand','v',Point(0,0).buffer(4,32),(s*20,s*34.6))
part('Shaft of the crank','','steel','hand','x',hub(19.4),(-354.4,203-(X0-B)/S))
ln = 'The bolt drives the wheel by these lugs. The Science Museum left one of the two off.'
lg = hub(91.6).difference(hub(77.7)).intersection(U([box(0,w+.02,120,20.5),box(0,-20.5,120,-w-.02)])); part('Lugs of the bevel wheel',ln,'brass','driven','x',lg,(-10.4,px(4915)))
# the lever, seen from above (x along the crank, second number to the BACK). Heights from the crank's axis; the plate it lies on is 114.5 below
pg = lambda Q: Polygon([(x,-f) for x,f in Q]); PV = Point(piv[0],-piv[1]); LO, LT = -114.5, -107.1; tw = 'The wire from the plaster trays pulls this lever across. The lozenge on it then stands in the way of the bolt.'
at = json.load(open(os.path.join(WEB,'links.json')))['at']; Q_ = next(p for p in json.load(open(os.path.join(WEB,'frame.json')))['parts'] if p['name'] == 'Cam stack, upper plate')['rings']; plate = translate(Polygon(Q_[0],Q_[1:]).buffer(0),-at[0]-c['at'],-at[1])
arm = U([PV.buffer(14.7,48),pg(pl([(4887,2790),(5078,2790),(5078,6298),(4887,6298)]))]).difference(PV.buffer(8.7,32)); part('Lever of the clutch',tw,'steel','lever','z',arm,(LO,LT))
for i in range(12):                                          # its top is hollowed to the circle the bolt runs in (A/159, section)
    a, b = -45+i*7.2, -45+(i+1)*7.2; g = pg(loz).intersection(box(-50,a,50,b)); m = max(abs(a),abs(b))
    if g.area > .01: part('Lozenge','The bolt runs up its slope and is tipped out of the wheel.','copper','lever','z',g,(LT,-float(np.sqrt(98.3**2-m*m)) if m < 98 else LT))
hole = pg(pl([(4974,6183),(5000,6183),(5000,6217),(4974,6217)])); part('Lever of the clutch',tw,'steel','lever','z',pg(pl([(4955,6140),(5020,6140),(5020,6260),(4955,6260)])).difference(hole),(LT,-92.))
part('Pin of the lever','','steel','fixed','z',PV.buffer(8.5,32),(-133.5,-104)); part('Ear for the lever','He draws the pin in a notch of the plate, with nothing under it. This ear is ours.','iron','fixed','z',U([PV.buffer(19,48),box(piv[0]-19,-piv[1]-45,piv[0]+19,-piv[1])]).difference(U([PV.buffer(8.6,32),plate.buffer(.05)])),(-133.5,LO),'ours')
json.dump(dict(c,parts=P),open(os.path.join(H,'clutch.dry.json') if 'dry' in sys.argv else os.path.join(WEB,'clutch.json'),'w',encoding='utf8'),separators=(',',':'),ensure_ascii=False); print({k:v for k,v in c.items() if k not in('bolt','lug','body','lozenge')},len(P),'parts')
