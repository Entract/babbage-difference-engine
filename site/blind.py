"""The sceptic's engine: a second program, written to know nothing. It shares no code with engine.js; overlaps are found by shapely (GEOS), a public geometry library.
What it is given: solids (outlines with heights), where each one turns, and how the crank moves the driven shafts. Bodies get random numbers for names. There are no digits, no carry, no tens and no list of who pushes whom.
One rule: two solids may not share space. When they do, the one further from the crank gives way, by the smallest turn that clears it. If it can't, the machine has jammed.
One thing is not solid: the spring latch of each carry lever, given as the height of its notches (traced).
    Three columns: 1,1,2 makes the squares. The third column's solids are the same ones, seen in a mirror and set where web/stage.js draws them; its shafts follow their own cams half a turn later.
    Four columns: 0,1,0,6 makes the cubes. The fourth is the sixth again, two columns further left.
    python blind.py 199+1 [nibs=5] [seed=1] [turns=1] [no=shape] """
import json, sys, os, random, hashlib, time, numpy as np
from shapely import Polygon, transform, STRtree
from shapely.ops import unary_union
import shapely
H = os.path.dirname(os.path.abspath(__file__)); J = lambda n: json.load(open(os.path.join(H,n)))
PLAIN = 'plain=1' in sys.argv                                     # a control: the third column's sectors as a plain mirror image, short teeth towards the giver
def solids(): return J('model.json')
def outline(t):                                                    # flat triangles -> their outline
    e = {}; t = np.array(t).reshape(-1,3,2)
    return shapely.union_all([Polygon(q) for q in t if abs((q[1]-q[0])[0]*(q[2]-q[0])[1]-(q[1]-q[0])[1]*(q[2]-q[0])[0]) > 1e-9],grid_size=.0005)
class Body: pass
class Machine:
    TOL, STEP, REACH = .03, .05, 5.                                # mm2 two outlines may share (line width of the drawing); search step and reach, degrees
    def __init__(s, bodies, seed):
        rnd = random.Random(seed); s.b = bodies; rnd.shuffle(s.b); s.rnd = rnd
        for i, b in enumerate(s.b): b.id = i
        for b in s.b: b.x, b.dirty = 0., True
        s.pairs = []; s.settled = []; s.place(-3.); s.mounted = 0
        for i, a in enumerate(s.b):
            for c in s.b[i+1:]:
                if not (a.free or c.free): continue
                d = np.hypot(*(np.array(a.pivot)-c.pivot)); k = []
                for p in a.parts:
                    for q in c.parts:
                        if a.moves or c.moves or (d < p.r1+q.r1+.5 and p.r0 < d+q.r1+.5 and q.r0 < d+p.r1+.5): k.append((p,q))
                if k: s.pairs.append((a,c,k))
        s.of = {b.id: [] for b in s.b}
        for p in s.pairs: s.of[p[0].id].append(p); s.of[p[1].id].append(p)
        for p in s.pairs:                                          # numbers are set by hand with the shafts already placed: where two parts touch, the loose one settles by the smallest turn that clears everything
            if s.shared(p) <= s.TOL: continue
            c = [(abs(n),n*s.STEP,b) for b in p[:2] if b.free for n in range(-int(s.REACH/s.STEP),int(s.REACH/s.STEP)+1) if n]; c.sort(key=lambda v: v[0])
            for _, x, b in c:
                if all(s.shared(q,x,b) <= s.TOL for q in s.of[b.id]): b.x = x; s.settled.append((b.true,round(x,2))); break
        keep = []
        for p in s.pairs:                                          # fixed together or running in each other from the start: a wheel on its shaft
            if s.shared(p) > 1.: s.mounted += 1; s.of[p[0].id].remove(p); s.of[p[1].id].remove(p)
            else: keep.append(p)
        s.pairs = keep
    def place(s, th):
        for b in s.b:
            n = b.at(th)
            if n != getattr(b,'pose',None): b.pose = n; b.shape = None
    def poly(s, b, p, x):
        turn, lift, dx, dy = b.pose; key = (round(turn+x,4),dx,dy); g = p.now.get(key)
        if g is None:
            a = np.radians(-(turn+x)); co, si = np.cos(a), np.sin(a); px, py = b.pivot; m = np.array([[co,si],[-si,co]]); g = transform(p.g,lambda v: (v-(px,py))@m+(px+dx,py+dy))
            if len(p.now) > 60: p.now.clear()
            p.now[key] = g; shapely.prepare(g)
        return g
    def shared(s, pair, x=None, who=None):
        a, c, k = pair; xa = x if who is a else a.x; xc = x if who is c else c.x; la, lc = a.pose[1], c.pose[1]; w = 0.
        for p, q in k:
            if min(p.z1+la,q.z1+lc)-max(p.z0+la,q.z0+lc) < .02: continue
            A, C = s.poly(a,p,xa), s.poly(c,q,xc)
            if not shapely.intersects(A,C): continue
            u, v = A.bounds, C.bounds; bx = (max(u[0],v[0])-.1,max(u[1],v[1])-.1,min(u[2],v[2])+.1,min(u[3],v[3])+.1)
            w = max(w,shapely.clip_by_rect(A,*bx).intersection(shapely.clip_by_rect(C,*bx)).area)
        return w
    def step(s, th):
        old = {b.id: b.pose for b in s.b}; s.place(th); FAR = 99; rank = {b.id: FAR if b.free else 0 for b in s.b}; todo = {b.id for b in s.b if b.pose != old[b.id]}; moved = set(todo); free = [b for b in s.b if b.free]
        for _ in range(40):
            if not todo: break
            now, todo = todo, set(); s.rnd.shuffle(free)
            for b in free:
                near = [p for p in s.of[b.id] if (p[0].id in now or p[1].id in now)]; hit = []
                for p in near:
                    o = p[1] if p[0] is b else p[0]
                    if rank[o.id] < rank[b.id] and s.shared(p) > s.TOL: hit.append(rank[o.id])
                if not hit:
                    if b.id in now or rank[b.id] < FAR: pass
                    continue
                rk = min(rank[b.id],1+max(hit)); walls = [p for p in s.of[b.id] if rank[(p[1] if p[0] is b else p[0]).id] < rk]; best = None; x0 = b.x
                for n in range(1,int(s.REACH/s.STEP)+1):
                    for d in (n,-n):
                        x = x0+d*s.STEP; w = 0.
                        for p in walls:
                            w = max(w,s.shared(p,x,b))
                            if best and w >= best[0]: break
                        if best is None or w < best[0]: best = (w,x)
                        if w <= s.TOL: break
                    if best[0] <= s.TOL: break
                here = max(s.shared(p) for p in walls)
                if best[0] > .12 and min(here,best[0]) > .12: raise RuntimeError(f'jammed at {th%360:.2f} degrees: body {b.id} ({b.true}, by {[(p[1] if p[0] is b else p[0]).true for p in walls if s.shared(p) > s.TOL]}) is held and pushed at once ({min(here,best[0]):.2f} mm2)')
                if best[0] < here-1e-9: b.x = best[1]; moved.add(b.id); todo.add(b.id)
                rank[b.id] = rk
        for b in free:                                             # the spring latch rolls into the nearest notch if nothing is in the way
            if b.spring is None or rank[b.id] < FAR: continue
            V, D = b.spring
            for _ in range(12):
                i = int(np.abs(V-b.x).argmin()); n = [j for j in (i-1,i+1) if 0 <= j < len(V) and D[j] > D[i]+1e-4]
                if not n: break
                x = V[max(n,key=lambda j: D[j])]; w = max([s.shared(p,x,b) for p in s.of[b.id]],default=0)
                if w > s.TOL and w > max(s.shared(p) for p in s.of[b.id]): break
                b.x = float(x)
def build(left, right, nibs=4, no='', third=None, fourth=None):
    m = solids(); K = J('blind-motion.json'); K['third']['plain'] = PLAIN; mo = K['motion']; cache = {}
    # arm=28: the three wheels stand for the 29th to 31st of a full column, so the two arms are the last two of thirty. Only the shaft's second round is kept, the one in which a long carry reaches them.
    # start=, set=: when the carry shaft starts and how far its arms are set back; lock=: the left lock closes that many degrees later after the carry
    X = dict(a.split('=') for a in sys.argv[1:] if a.split('=')[0] in ('arm','start','set','lock') and '=' in a); far = 0.
    if 'locks=drawn' in sys.argv: mo['even'] = K['drawn']['even']      # a control: the left lock as Babbage drew its cams
    if 'set' in X: K['late'] = float(X['set'])
    if 'start' in X: mo['c'] = [[a+float(X['start'])-mo['c'][0][0],b+float(X['start'])-mo['c'][0][0],v] for a,b,v in mo['c']]
    if 'arm' in X: n = int(X['arm']); far = 22.5*(n+(n > 14))-360; a, b, _ = mo['c'][0]; mo['c'] = [[(a+b)/2,b,-360.]]
    if 'lock' in X: d = float(X['lock']); mo['even'] = [[a+d,b+d,v] if 150 < a < 181 else [a,b+d,v] if a < 150 < b else [a,b,v] for a,b,v in mo['even']]
    def val(k, th, mo=mo):
        t = mo[k]; n = np.floor((th+3)/360); r = th-360*n; last = 0. if k == 'c' else t[-1][2]; v = last
        for a, b, to in t:
            if r >= b: v = to
            elif r > a: return v+(to-v)*(r-a)/(b-a)
            else: break
        return v
    slide = lambda k, th: K['OUT']+(K['SEAT']-K['OUT'])*(1-val(k,th)); still = lambda th: (0.,0.,0.,0.); B = []; dig = lambda n: [n//100%10,n//10%10,n%10]
    how = dict(drive_g=lambda t: (val('arm',t),val('gz',t),0.,0.),zero_g=lambda t: (0.,val('gz',t),0.,0.),restorer=lambda t: (val('T',t),val('sz',t),0.,0.),warning_shaft=lambda t: (val('a',t),val('dz',t),0.,0.),
        carry_shaft=lambda t: (K['C1']+K['late']+val('c',t),0.,0.,0.),lock_l=lambda t: (0.,0.,-slide('even',t)*m['LD'][0],slide('even',t)*m['LD'][1]),lock_g=lambda t: (0.,0.,-slide('odd',t)*m['LD2'][0],slide('odd',t)*m['LD2'][1]))
    for j in (0,1): how[f'support{j}'] = how['warning_shaft']; how[f'lever{j}'] = how['warning_shaft']; how[f'arm{j}'] = lambda t, j=j: (K['C1']+K['late']+far+22.5*(1-j)+val('c',t),0.,0.,0.)
    for j in range(3): how[f's{j}'] = lambda t: (0.,val('sz',t),0.,0.); how[f'l{j}'] = lambda t, d=dig(left)[j]: (-9.*d,0.,0.,0.); how[f'g{j}'] = lambda t, d=dig(right)[j]: (9.*d,0.,0.,0.)
    one = lambda p: p
    put = [(n,n,how.get(n,still),one,1) for n in m['bodies']]
    if third is not None:
        t3 = K['third']; m2 = K['motion2']; W = lambda k: (lambda t: val(k,t-180,m2)); v = {k: W(k) for k in m2}; rot = lambda p, a: p@np.array([[np.cos(np.radians(a)),np.sin(np.radians(a))],[-np.sin(np.radians(a)),np.cos(np.radians(a))]]); flip = np.array([-1.,1.]); RX = np.array([t3['RC'][0],0.])
        G = lambda p: (rot(np.asarray(p,float),-t3['RHO'])+RX)*flip; HH = lambda p: G(rot(np.asarray(p,float)-(t3['SC'][0],-t3['SC'][1]),-(t3['PSI']-t3['RHO']))+(t3['SC2'][0],-t3['SC2'][1])); L = lambda p: rot(np.asarray(p,float)-RX,t3['lock'])-RX
        ld = rot(np.array([-m['LD2'][0],m['LD2'][1]]),t3['lock']); sl = lambda t: K['OUT']+(K['SEAT']-K['OUT'])*(1-v['even'](t))
        h3 = dict(restorer=lambda t: (-v['T'](t),v['sz'](t),0.,0.),warning_shaft=lambda t: (-v['a'](t),v['dz'](t),0.,0.),carry_shaft=lambda t: (-(K['C1']+K['late']+v['c'](t)),0.,0.,0.))
        for j in (0,1): h3[f'support{j}'] = h3[f'lever{j}'] = h3['warning_shaft']; h3[f'arm{j}'] = lambda t, j=j: (-(K['C1']+K['late']+22.5*(1-j)+v['c'](t)),0.,0.,0.)
        for j in range(3): h3[f's{j}'] = lambda t: (0.,v['sz'](t),0.,0.); h3[f'l{j}'] = lambda t, d=dig(third)[j]: (9.*d,0.,0.,0.)
        for n in m['bodies']:
            if n.startswith('detent'): continue
            if n[:-1] in ('l','lever','support','arm') or n in ('reset_stops','warning_shaft','carry_shaft','comb_l','drive_l','zero_l'): put.append(('x'+n,n,h3.get(n,still),(lambda p: (np.asarray(p,float)+RX)*flip) if n == 'comb_l' and 'comb=turned' not in sys.argv else G,-1))      # comb=turned: the mistake this program caught, kept as a control
            if n[:-1] == 's' or n in ('restorer','sector_stop'): put.append(('x'+n,n,h3.get(n,still),HH,-1))
        put.append(('xlock_g','lock_g',lambda t: (0.,0.,sl(t)*ld[0],sl(t)*ld[1]),L,1)); put = [(a,n,{'drive_l': lambda t: (-v['arm'](t),v['gz'](t),0.,0.),'zero_l': lambda t: (0.,v['gz'](t),0.,0.)}.get(a,f),g,k) for a, n, f, g, k in put]      # the middle column now has to give as well, so its own shaft moves
    if fourth is not None:                                         # the sixth column's parts once more, two columns to the left, on the same bars; and now the fifth column has to give, so its own shaft moves too
        step = np.array([-2*K['third']['RC'][0],0.]); Y = lambda p: np.asarray(p,float)+step
        put = [(a,n,how['drive_g'] if a == 'xdrive_l' else how['zero_g'] if a == 'xzero_l' else f,g,k) for a, n, f, g, k in put]
        for n in m['bodies']:
            if n.startswith('detent') or n == 'comb_g' or n[0] == 'g' or n in ('drive_g','zero_g','lock_g'): continue
            put.append(('y'+n,n,(lambda t, d=dig(fourth)[int(n[1])]: (-9.*d,0.,0.,0.)) if n[0] == 'l' and n[1:].isdigit() else how.get(n,still) if n not in ('drive_l','zero_l') else still,Y,1))
    for name, n, at, W3, side in put:
        q = m['bodies'][n]
        if n.startswith('detent') or name in no.split(','): continue  # the latch: its shape comes in as the spring's notches
        b = Body(); b.true = name; b.pivot = tuple(W3(q['pivot'])) if W3 is not one else tuple(q['pivot']); b.at = at; b.free = n[0] in 'lgs' and n[1:].isdigit() or n.startswith('lever'); b.moves = n.startswith('lock'); b.spring = ((np.array(K['spring'][0])*side)[::side],np.array(K['spring'][1])[::side]) if n.startswith('lever') else None; b.parts = []
        P = q['prisms']
        if name[0] == 'x' and n[0] == 's' and n[1:].isdigit() and not K['third'].get('plain'): P = [P[0],[P[1][0],*P[2][1:]],[P[2][0],*P[1][1:]],P[3]]      # double-depth teeth always face the giving, right-hand wheel (Swade pp. 28, 56), so mirroring swaps the depths of the two runs
        for k, (i,z0,z1) in enumerate(P):
            key = (i,nibs if n[0] == 'l' and n[1:].isdigit() and k == 2 else 4,name[0] in 'xy' and (name[0],n))
            if key not in cache:
                g = outline(m['tris'][i])
                if key[1] != 4: tooth = max(g.geoms,key=lambda u: u.centroid.y); g = unary_union([shapely.affinity.rotate(tooth,360/nibs*u,origin=q['pivot']) for u in range(nibs)])      # the same nib, cut at other places round the rim
                if W3 is not one: g = transform(g,W3)
                r = shapely.get_coordinates(g)-b.pivot; cache[key] = (g,shapely.distance(shapely.Point(b.pivot),g),np.hypot(*r.T).max())
            p = Body(); p.g, p.r0, p.r1 = cache[key]; p.z0, p.z1, p.now = z0, z1, {}; b.parts.append(p)
        B.append(b)
    return B
def read(M, base):                                                 # outside the machine: look at the wheels, as a person would, and count teeth
    w = {b.true: b.pose[0]+b.x for b in M.b}; return (''.join(str(round(-w.get(f'yl{j}',0)/9)%base) for j in range(3)), ''.join(str(round(w.get(f'xl{j}',0)/9)%base) for j in range(3)), ''.join(str(round(-w[f'l{j}']/9)%base) for j in range(3)), ''.join(str(round(w[f'g{j}']/9)%base) for j in range(3)))
if __name__ == '__main__':
    o = dict(a.split('=') for a in sys.argv[1:] if '=' in a); nibs = int(o.get('nibs',4)); base = 40//nibs; turns = int(o.get('turns',1))
    for q in [a for a in sys.argv[1:] if ('+' in a or ',' in a) and '=' not in a]:
        n = list(map(int,q.replace('+',',').split(','))); t0 = time.time(); k = len(n); M = Machine(build(*n[-2:],nibs,o.get('no',''),n[-3] if k > 2 else None,n[0] if k > 3 else None),int(o.get('seed',1))); got = []; val10 = [int(str(v),base) for v in [0]*(4-k)+n]; want = []; wd = lambda v: ''.join(str(v//base**k%base) for k in (2,1,0))
        try:
            for i in range(1,1440*turns+1):
                M.step(-3+i*.25)
                if i%1440 == 0: got.append(' '.join(read(M,base)[4-k:]))
        except RuntimeError as e: got.append(str(e))
        z, a, b, c = val10
        for _ in range(turns): b = (b+c)%base**3; z = (z+a)%base**3; a = (a+b)%base**3; want.append(' '.join(map(wd,(z,a,b,c)[4-k:])))      # ordinary arithmetic, afterwards
        print(f'{q} base {base}: wheels {" | ".join(got)}  arithmetic {" | ".join(want)}  {"ok" if got == want else "DIFFERENT"}  ({time.time()-t0:.0f} s, seed {o.get("seed",1)}, {len(M.b)} bodies, {len(M.pairs)} pairs, {M.mounted} mounted, settled {M.settled})',flush=True)
