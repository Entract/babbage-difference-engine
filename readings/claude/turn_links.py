"""What turns the shafts (t-131): follower, link, rack, toothed segment. Three chains: right wheels' drive arms (cams 19A/20A), sectors' restoring arms (17A/18A), carry levers' reset (23A/24A).
Run this one: it runs lift_links.py (and lock_links.py) first, then adds these to web/links.json. Teeth: racks.json (rack_teeth.py). World as in lock_links.py, Y down the plan.
Our right column is the seventh, an ODD one, so its two racks and segments are Babbage's drawn ones seen in a mirror, as in the museum's engine (Swade p. 47, 162). The left column's is as drawn.
Heights: the bars stand level with the follower arm they are pinned to, which is where A/163 draws them. A/160 has the whole rack group about 17 mm lower against the lifting bars; it can't be right, since the links would then miss their arms."""
from lift_links import *
RK = json.load(open(os.path.join(H,'racks.json'))); DR = json.load(open(os.path.join(H,'../../site/drive.json'))); B7 = 11.592
half = lambda rows, lo, hi: sorted([(r,(a+b)/2) for r, a, b, s in rows if lo <= r <= hi and s > 20])
def segment(d, first, n, sides, hub):
    """teeth on the pitch, then the body's two sides and hub, all as drawn; origin on the shaft, y down"""
    prof = half(d['seg'],47.2,53.2); at = lambda r, t: (r*np.sin(np.radians(t)),-r*np.cos(np.radians(t))); root = prof[0][0]; p = []
    for k in range(n):
        t = first+k*d['q']
        if k: p.append(at(root,t-d['q']/2))
        p += [at(r,t-np.degrees(w/r)) for r, w in prof]+[at(r,t+np.degrees(w/r)) for r, w in prof[::-1]]
    body = Polygon(p+sides).buffer(0); return unary_union([body if body.geom_type == 'Polygon' else max(body.geoms,key=lambda g: g.area),Point(0,0).buffer(hub,64)]).difference(Point(0,0).buffer(12.9,64))
def rack(d, n, blk):
    """rack tooth k stands at x0+k*pitch; heights above the shaft; blk = the block's outline as drawn, above the teeth"""
    prof = half(d['rack'],48.25,53.8); p = []
    for k in range(n): x = d['x0']+k*d['p']; p += [(x-w,-r) for r, w in prof[::-1]]+[(x+w,-r) for r, w in prof]
    return Polygon(p+blk).buffer(0)
F, W = RK['figure'], RK['warning']; f5 = lambda q: [((x-1147)/B7,(y-693)/B7) for x, y in q]; f3 = lambda q, c: [((x-c[0])*1.8/B7,(y-c[1])*1.8/B7) for x, y in q]
SF = segment(F,F['t0']-6*F['q'],13,f5([(1291,162),(1238,363),(1257,369),(1255,400),(1267,432),(1293,453),(1283,470),(914,822),(897,831),(858,797),(818,793),(813,776),(612,822)]),264/B7)
SW = segment(W,W['t0']-1*W['q'],6,f3([(827,265),(789,404),(799,406),(797,425),(805,445),(815,453),(810,462),(643,496),(635,490),(643,465),(634,443),(640,435),(553,323)],(744.,562.)),120*1.8/B7)
c = (747.,1136.); RF = rack(F,13,f3([(874,789),(874,763),(982,763),(982,692),(874,692),(874,738),(156,738),(156,692),(51,692),(51,766),(156,766),(156,789)],c))
RW = rack(W,7,f3([(874,213),(874,189),(981,189),(981,119),(874,119),(874,163),(509,163),(509,119),(404,119),(404,190),(509,190),(509,213)],(744.,562.)))
print('rack valid',RF.is_valid,RW.is_valid,RF.geom_type,RW.geom_type,'areas',round(SF.area),round(SW.area),round(RF.area),round(RW.area))
def put(g, m, s): return [[r3((x*m*s,y*s)) for x, y in r.coords[:-1]] for r in ((lambda q: (q.exterior,*q.interiors))(g.simplify(.01)))]      # m: mirrored; s = -1: turned half round (the sectors' rack lies on the other side)
CL = json.load(open(os.path.join(H,'../codex/outlines-cams-left.json')))['parts']; CR = json.load(open(os.path.join(H,'../codex/outlines-cams.json')))
BL, BR = np.array([3419.5,3974.79]), np.array([8837.9,3958.3]); A161 = lambda x, y: ((x-507)*5200/1500/PX+177.4965,(y-643)*5200/1500/PX)
out['turns'] = {}
#        key   cams pin (A/170, from B)                  far end of the link (A/161)  shaft         as drawn/mirror, side  rest window     bar behind the teeth, mm from the shaft
PH, PI, PK = (np.array(CL['PH_head']['center_px'])-BL)/PX, (np.array([6970.75,5547.45])-BR)/PX, (np.array(CL['PK_head']['center_px'])-BL)/PX
T1 = (('arm',19,PH,(1035,435),(177.4965,0.),SF,RF,-1,1,(190,350),(68.9,76.5),-81.5),
    ('T',  17,PI,(650,980),(88.7483,SY),SF,RF,-1,-1,(255,355),(68.9,76.5),0.),
    ('a',  23,PK,(1025,133),WL,SW,RW,1,1,(100,285),(68.9,76.8),-.8))
# the second adder: the sixth column's racks as drawn, the fifth's mirrored. The bars' ends stand where the other bars' do (A/163 draws both groups ending together)
T2 = (('arm',25,PH,(1035,435),(0.,0.),SF,RF,1,1,(10,170),(68.9,76.5),81.5),
    ('T',  27,PI,(650,980),(-88.7483,SY),SF,RF,1,-1,(75,175),(68.9,76.5),0.),
    ('a',  21,PK,(1025,133),(-177.4965-WL[0],WL[1]),SW,RW,-1,1,(280,465),(68.9,76.8),.8))
for (key, lo, pin, joint, axis, seg, rk, m, s, rest, bar, at), OUT in [(r,out['turns']) for r in T1]+[(r,out['second']['turns']) for r in T2]:
    # As drawn the drive arm swings 83.2 degrees, but a wheel standing at 0 leaves it only 81.9 between two lugs, and it jams. OURS: its pin set 2% (4.6 mm) nearer the follower's shaft
    pv = np.array(DR['followers'][str(lo)]['pivot'])*[1,-1]; j = np.array(A161(*joint)); pin = pv+(pin-pv)*(.98 if key == 'arm' else 1.); P0 = np.array([XB,YB])+pin; z = [p['z'] for p in DR['followers'][str(lo)]['parts'] if p['kind'] == 'arm'][0]
    OUT[key] = dict(cams=lo,rest=rest,pivot=r3(np.array([XB,YB])+pv),p=r3(pin-pv),rod=r3(j-P0),axis=axis,side=s,set=dict(far=key == 'arm',at=at),R=round((W if key == 'a' else F)['R'],4),segment=put(seg,m,s),rack=put(rk,m,s),bar=[-s*bar[0],-s*bar[1]],z=round(ZCAM+sum(z)/2,2),end=round(j[0],2))
    k = OUT[key]; print(key,'arm %.1f mm = %.2f in'%(np.hypot(*k['p']),np.hypot(*k['p'])/25.4),'link %.1f'%np.hypot(*k['rod']),'height',k['z'],'pin y %.1f, rack bar y %.1f'%(P0[1],axis[1]+k['bar'][0]))
json.dump(out,open(os.path.join(H,'../../site/links.json'),'w'),separators=(',',':'))
import forks      # the forked ends go in last
