"""The two lock linkages as solids (t-131): cam follower's shaft, arm, bar, bell crank, link, lock. Outlines: Codex's reading of A/159 and A/160. Writes web/links.json.
World: mm, X right along the engine, Y down the plan, Z up; origin = the sixth column's wheel axis (our left column), Z = 0 at the hundreds wheel's toothed rim. Closed lock = the pose drawn solid."""
import json, os, numpy as np
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
H = os.path.dirname(os.path.abspath(__file__)); PX = 294.4/25.4; K = json.load(open(os.path.join(H,'../codex/outlines-lift-links.json'))); P, TR = K['parts'], K['trains']
S = 1.783                                                            # A/163, px a mm. The numbers below come from stand.py
XB = 177.4965+(6111.5-5384.0)/S                                      # cam shaft B: seventh column + 408.0 mm (A/164 gives 408.6)
YB = -414.6/PX                                                       # B lies on bar 7G, 414.6 px above the figure wheels' axis on A/177
ZBAR = -50.752-(3437.5-2074.5)/S; ZCAM = ZBAR+(3426.6-3348.5)/S      # bar tops below the units wheel's rim; underside of cam 1 above the bar tops
AX = dict(even=(2369.5+2685.5)/2,odd=(4414.5+4730.5)/2); X0 = dict(even=0.,odd=177.4965); B = np.array([8652.19,4267.74])
TURN_L = np.radians(-2.); WL = (float(-.3442*np.cos(TURN_L)+88.9027*np.sin(TURN_L)),float(-.3442*np.sin(TURN_L)-88.9027*np.cos(TURN_L)))      # the lever shaft of a column as drawn, turned with its column (web_export.py). On a mirrored column it stands the same way on the other side
T = 8.4; YL = -8.4                                                   # lock's thickness and place across the engine, from A/171; the bell crank and link get the same thickness (ours)
r3 = lambda p: [round(float(v),3) for v in p]
def rings(g, o=(0,0), flip=False, tol=.02):
    g = g.simplify(tol); assert g.geom_type == 'Polygon', g.geom_type; return [[r3((x-o[0],(-1 if flip else 1)*(y-o[1]))) for x, y in r.coords[:-1]] for r in (g.exterior,*g.interiors)]
poly = lambda n: Polygon(np.array(P[n]['px'])/PX).buffer(0); disc = lambda n: Point(*(np.array(P[n]['center_px'])/PX)).buffer(P[n]['radius_px']/PX,48)
def rod4x(n, e, r):
    '''Rod 4X. The outline had its shank 179 px wide; on the ink it is 137 (ink_check.py found this on 24 December: 1981 to 2120 at y 5600). The two eyes were right'''
    q = poly(n); return unary_union([q.buffer(-(179-137)/2/PX),Point(*e).buffer(q.bounds[3]-e[1],48),Point(*r).buffer(r[1]-q.bounds[1],48)])
out = dict(at=r3((XB,-YB,ZCAM)),bar=round(ZBAR,3),px=round(PX,5),chains={})
X0['third'] = -177.4965; AX['third'] = AX['odd']; out['second'] = dict(chains={},lifts={},turns={})      # the third column: an odd one, two along from the seventh, its locks on the same bar 13A
for N, n, lo, spindle, arm, bar, st, xr in (('even','even',5,'4A_axis','4O','12A','even',11092),('odd','odd',7,'7A_axis','7K','13A','odd',10195),('third','odd',7,'7A_axis','7K','13A','odd',10195)):
    t = TR[n+'_lock']; g = 'G0' if n == 'even' else 'G1'; o159 = np.array(t['pivot_159'])/PX; G, e, r, w = (np.array(t[k])/PX for k in ('fulcrum_160','output_160','end_pin_160','bar_point_160'))
    X = lambda x: X0[N]+x-AX[N]/PX; Z = lambda y: ZBAR+8231/PX-y                                      # A/160, already in mm
    q = np.array(P[bar+'_drive']['px'][:2]); ybar = (np.interp(t['seat_159'][0],q[:,0],q[:,1])+98.5/2-B[1])/PX+YB; half = 98.5/PX/2; bx = lambda x: XB+(x-B[0])/PX
    a = unary_union([poly(arm),disc(spindle+'_boss')]); strip = Polygon([(x,y) for x, y in ((X(1800/PX) if n == 'even' else X(3700/PX),ybar-half),(bx(xr),ybar-half),(bx(xr),ybar+half),(X(1800/PX) if n == 'even' else X(3700/PX),ybar+half))])
    if N == 'third': strip = Polygon([(X(3700/PX),ybar-half),(X0['odd']+(3700-AX['odd'])/PX,ybar-half),(X0['odd']+(3700-AX['odd'])/PX,ybar+half),(X(3700/PX),ybar+half)])      # only the piece of bar we had left off
    # the bar's top is cut away at two places: for the arm (outline in plan) and for the bell crank's toe (outline in elevation, straight across)
    slot = Polygon([(bx(x),YB+(y-B[1])/PX) for x, y in P[bar+'_pocket']['px']]).buffer(0); deep = 9.8      # the notch at the end of 12A on A/163, 17.5 px
    q = np.array(P[n+'_9Y_pocket']['px'] )/PX; toe = [(X(q[:,0].min()),X(q[:,0].max())),round((q[:,1].max()-8231/PX),3)]
    if n == 'even': toe[0] = tuple(X(v/PX) for v in (2912-4,2999+4)) if abs(q[:,0].min()*PX-2912) > 40 else toe[0]
    print('eye radius px',round((poly(n+'_4X').bounds[3]-e[1])*PX,1))
    top = strip.difference(slot.buffer(.02)); tops = sorted(top.geoms,key=lambda k: k.bounds[0]) if top.geom_type != 'Polygon' else [top]
    crank = unary_union([poly(n+'_9Y1'),disc(g+'_boss'),Point(*e).buffer(poly(n+'_4X').bounds[3]-e[1],48)]); toe_arm = unary_union([poly(n+'_9Y2'),disc(g+'_boss')])
    link = rod4x(n+'_4X',e,r); foot = poly(n+'_L').intersection(Polygon([(0,4600/PX),(1e4,4600/PX),(1e4,1e4),(0,1e4)]))
    (out['second']['chains'] if N == 'third' else out['chains'])[n] = dict(cams=lo,pivot=r3((XB+(o159[0]*PX-B[0])/PX,YB+(o159[1]*PX-B[1])/PX)),p=r3((np.array(t['seat_159'])-t['pivot_159'])/PX),b=r3(w-G),v=r3(e-G),rod=r3(r-e),k=71.85/176.17,G=r3((X(G[0]),Z(G[1]))),e=r3((X(e[0]),Z(e[1]))),r=r3((X(r[0]),Z(r[1]))),
        ybar=round(ybar,3),yl=YL,t=T,half=round(half,3),shoulder=round(Z(4600/PX),3),deep=deep,depth=round(257/PX,3),toe=[r3(toe[0]),toe[1]],rs=round(P[spindle+'_axis_journal' if spindle+'_axis_journal' in P else spindle+'_journal']['radius_px']/PX,3),rg=round(P[g+'_journal']['radius_px']/PX,3),rb=round(P[g+'_boss']['radius_px']/PX,3),
        arm=rings(a,o159),strip=rings(strip),tops=[rings(k) for k in tops],crank=rings(crank,G,True),toearm=rings(toe_arm,G,True),link=rings(link,e,True),foot=rings(foot,r,True),slot=rings(slot))
    if N != 'third': print(n,'bar Y %.1f'%ybar,'bar top %.1f'%ZBAR,'cam stack at',out['at'],'G',out['chains'][n]['G'],'toe slot',toe,'pieces of bar top',len(tops),'foot bounds',[round(v) for v in foot.bounds])
# The bell crank's long arm in plan: bent round the shaft's collar. Traced from A/177 (px), from the middle of the figure wheels' axis there. A/161 shows the same bend.
AX177 = np.array([6511.,4592.]); f = lambda q: [r3((np.array(p)-AX177)/PX) for p in q]
out['bend'] = dict(outer=f([(6126,4482),(6142,4442),(6177,4373),(6231,4308),(6300,4261.5),(6400,4233),(6477,4226),(6773,4226)]),inner=f([(6201,4575),(6211.5,4527),(6238,4465),(6285,4404),(6338,4354),(6400,4327),(6485,4317),(6773,4317)]),end=r3(((4482-4592)/PX,(4575-4592)/PX)))
json.dump(out,open(os.path.join(H,'../../site/links.json'),'w'),separators=(',',':'))
