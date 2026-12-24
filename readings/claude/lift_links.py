"""The three up-and-down linkages our two columns use (t-131): sectors (cams 9A/10A), right wheels' shaft (1A/2A), carry levers (15A/16A). Run this one: it runs lock_links.py first, then adds these to web/links.json.
Chain: follower's shaft, arm, bar, rocker about H, fork, collar on the shaft. Outlines: Codex's reading of A/159, A/160 and A/177. The carry levers' rocker toe (7R2) is hidden on A/160, so its toe is OURS:
the figure wheels' toe made longer until the levers drop the .34 inch Babbage wrote."""
from lock_links import *
# second reading (links_second.py): the tip of arm 3Q stands in the middle of its pocket. The first reading had its seat .9 mm and one edge .6 mm to the right, into the pocket's wall
TR['odd_figure']['seat_159'] = [10492.6,4263.]; P['3Q']['px'][4] = [10543.,4262.]
pt = lambda n: np.array(P[n]['px'],float)/PX
def scale_y(p, cy, k): p = p.copy(); low = p[:,1] > cy; p[low,1] = cy+(p[low,1]-cy)*k; return p
out['lifts'] = {}
#        key   cams  spindle arm  bar   train          H    fork     column axis  toe            window: crank angles at which the shaft rests high
ROWS = (('sz', 9,'5E','5J2','23E','odd_sector','H1','5P1_7','odd','odd_5P2','odd_sector',(200,340)),
    ('gz', 1,'3G','3Q','7G','odd_figure','H1','16Q1_7','odd','odd_16Q_down','odd_figure',(90,340)),
    ('dz',15,'2D','2U','4D','even_warning','H0','7R1_6','even','even_16Q_down','even_figure',(200,340)))
SY = 49.702      # the sector shafts' line, moved .49 mm so that every column is alike (columns.md)
AXES = dict(sz=(88.7483,SY),gz=(177.4965,0.),dz=WL)
# the second adder: sixth column gives to the fifth. Each column stands turned 2 degrees about its axis (web_export.py), so the lever shafts are 3.1 mm along from where A/177 has them, one way and the other
ROWS2 = (('sz',11,'6E','6K2','24E','even_sector','H0','5P1_6','even','even_5P2','even_sector',(20,160)),
    ('gz', 3,'8G','8M','10C','even_figure','H0','16Q1_6','even','even_16Q_down','even_figure',(270,530)),
    ('dz',13,'6D','6S','5D','odd_warning','H1','7R1_7','third','odd_16Q_down','odd_figure',(20,240)))
AXES2 = dict(sz=(-88.7483,SY),gz=(0.,0.),dz=(-177.4965-WL[0],WL[1]))
for (key, lo, spin, arm, bar, tr, h, fork, ax, toe, col, rest), AXS, OUT in [(r,AXES,out['lifts']) for r in ROWS]+[(r,AXES2,out['second']['lifts']) for r in ROWS2]:
    t = TR[tr]; o159 = np.array(t['pivot_159'])/PX; G, e, w = (np.array(t[k])/PX for k in ('fulcrum_160','output_160','bar_point_160')); hx, hy = G
    if key == 'dz': w = np.array([w[0],t['input_y_if_matching_travel']/PX])
    if key == 'dz': k5 = (hx-(AXS['dz'][0]-X0[ax]+AX[ax]/PX))/(hx-e[0]); e = np.array([hx-(hx-e[0])*k5,e[1]]); w = np.array([w[0],hy+(w[1]-hy)*k5]); print('lever shaft moved along: toe and fork made longer or shorter by',round(k5,3))
    X = lambda x: X0[ax]+x-AX[ax]/PX; Z = lambda y: ZBAR+8231/PX-y; bx = lambda x: XB+(x-B[0])/PX; by = lambda y: YB+(y-B[1])/PX
    top = Z(5485/PX) if key == 'sz' else ZBAR; depth = (5746-5485)/PX if key == 'sz' else 257/PX; half = 98.5/PX/2; ybar = by(t['seat_159'][1]); left = X((1800 if ax == 'even' else 3700)/PX)
    d = pt(bar+'_drive'); q = np.array(P[bar+'_drive']['px']); right = bx(q[:,0].max()); strip = Polygon([(left,ybar-half),(right,ybar-half),(right,ybar+half),(left,ybar+half)])
    if bar == '7G': ring = Polygon([(bx(x),by(y)) for x, y in P['7G_drive']['px']]).buffer(0).difference(Polygon([(bx(x),by(y)) for x, y in P['7G_window']['px']])); hole = Polygon([(bx(x),by(y)) for x, y in P['7G_window']['px']]); strip = unary_union([strip,ring]).difference(hole)
    slot = Polygon([(bx(x),by(y)) for x, y in P[bar+'_pocket']['px']]).buffer(0); upper = strip.difference(slot.buffer(.02))
    a = unary_union([poly(arm),disc(spin+'_boss')])
    tp = pt(toe); deep2 = 0.; toeslot = None
    if key == 'dz': tp = scale_y(tp,8231/PX*0+hy,((8405/PX-hy)/(tp[:,1].max()-hy) if ax != 'third' else (w[1]-hy+12.6/PX)/(tp[:,1].max()-hy)))
    toepoly = unary_union([Polygon(tp).buffer(0),disc(h+'_boss')]); toepoly = max(toepoly.geoms,key=lambda k: k.area) if toepoly.geom_type != 'Polygon' else toepoly
    if key == 'gz': k = pt(toe.split('_')[0]+'_16Q_pocket'); toeslot, deep2 = (X(k[:,0].min()),X(k[:,0].max())), k[:,1].max()-8231/PX
    if key == 'dz':                                                     # the pocket: everywhere the toe goes, seen from the bar
        xs = []
        for ang in np.arange(0,11.01,.5):
            for s in (1,-1):
                if s > 0 and ang: continue
                r = np.radians(s*ang); m = np.c_[tp[:,0]-hx,tp[:,1]-hy]@np.array([[np.cos(r),np.sin(r)],[-np.sin(r),np.cos(r)]]); v = w-G; dx = (np.cos(r)*v[0]-np.sin(r)*v[1])-v[0]; g = Polygon(m+[hx-dx,hy]).intersection(Polygon([(0,8231/PX),(2000,8231/PX),(2000,3000),(0,3000)])); xs += [g.bounds[0],g.bounds[2]]
        toeslot, deep2 = (X(min(xs)-.05),X(max(xs)+.05)), 8420/PX-8231/PX
    if toeslot: upper = upper.difference(Polygon([(toeslot[0],-1e3),(toeslot[1],-1e3),(toeslot[1],1e3),(toeslot[0],1e3)]))
    ups = [rings(k) for k in (upper.geoms if upper.geom_type != 'Polygon' else [upper]) if k.area > .5]
    f = P[fork]['px']; bl = np.array(P[fork+'_boreline']['center_px']); fk = Polygon((np.array(f)-bl)/PX).buffer(0); shiftx = (e[0]-hx)           # fork drawn from its spindle; H lies at -shiftx
    fk = fk.intersection(Polygon([(-1e3,-1e3),(-shiftx,-1e3),(-shiftx,1e3),(-1e3,1e3)])); fk = max(fk.geoms,key=lambda k: k.area) if fk.geom_type != 'Polygon' else fk
    U, Lw = pt(col+'_upper'), pt(col+'_lower'); S1 = pt(col+'_sleeve'); fc = dict(odd_sector='odd_5P1',even_sector='even_5P1',odd_figure='odd_16Q_fork',even_figure='even_16Q_fork')[col]
    axis = AXS[key]; near = (np.array(t['output_160'])/PX)[0]; slide = np.array([e[0]-near,0.]); pad = lambda q: np.where(q[:,:1] < hx-20,q+slide,q)      # a shortened fork takes its pad and the collars with it
    OUT[key] = dict(cams=lo,rest=rest,pivot=r3((XB+(o159[0]*PX-B[0])/PX,YB+(o159[1]*PX-B[1])/PX)),p=r3((np.array(t['seat_159'])-t['pivot_159'])/PX),b=r3(w-G),v=r3(e-G),G=r3((X(hx),Z(hy))),axis=axis,ybar=round(ybar,3),half=round(half,3),top=round(top,3),depth=round(depth,3),deep=9.8,
        toe=None if toeslot is None else [r3(toeslot),round(deep2,3)],rs=round(P[spin+'_journal']['radius_px']/PX,3),rg=round(P[h+'_journal']['radius_px']/PX,3),rb=round(P[h+'_boss']['radius_px']/PX,3),arm=rings(a,o159),strip=rings(strip),tops=ups,toearm=rings(toepoly,G,True),fork=rings(fk),forkz=round((7379-7227)/PX,3),
        collars=[[round(Z(U[:,1].max()),3),round(Z(U[:,1].min()),3)],[round(Z(Lw[:,1].max()),3),round(Z(Lw[:,1].min()),3)]],rc=round(np.ptp(U[:,0])/2,3),sleeve=[round(Z(S1[:,1].min()),3),round(np.ptp(S1[:,0])/2,3)],neck=round((4670.5-4474.5)/2/PX,3),rshaft=round(289/2/PX,3),
        forkside=rings(Polygon(pad(pt(fc))),G,True),collarside=[rings(Polygon(U+slide),G,True),rings(Polygon(Lw+slide),G,True)])
    k = OUT[key]; print(key,'bar Y %.1f top %.1f'%(ybar,top),'H',k['G'],'fork axis from H %.1f, adder says %.1f'%(shiftx,axis[0]-k['G'][0]),'toe slot',k['toe'],'tops',len(ups),'collars',k['collars'],'shaft pivot',k['pivot'])
json.dump(out,open(os.path.join(H,'../../site/links.json'),'w'),separators=(',',':'))
