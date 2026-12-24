"""Turn the crank many times: does the left column build the right table? Then break the timing on purpose."""
from crank import *
import copy, random, time
def one(j):
    a, b, n, name, tab, kw = j
    try: o, F, g = run(a, b, n, tab=tab, **kw); return j[:4], [x[0] for x in o], [x[1] for x in o]
    except Jam as e: return j[:4], str(e), []
def shift(key, row, d0, d1):
    t = copy.deepcopy(timing.T); a, b, v = t[key][row]; t[key][row] = (a+d0, b+d1, v); return t
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    random.seed(1848); t0 = time.time(); N = timing.T; CAMS = os.environ.get('DE2_DRIVE') == 'cams'
    if CAMS: import cam_drive; N = cam_drive.tab(lock_late=3.); SFX += '-on-cams'+('-codex' if 'codex' in cam_drive.SRC else '')          # restoring shaft moved by the traced cams
    if os.environ.get('DE2_DRIVE') == 'cams3': import cam_shafts as cam_drive, cam_drive as cd_; N = cam_drive.tab(late1=3.,rest=.8,drop=5.); CAMS = True; SFX += '-on-3-cams'+('-codex' if 'codex' in cd_.SRC else '')          # three shafts on traced cams
    if os.environ.get('DE2_DRIVE') == 'babbage': import cam_all; N = cam_all.tab(off_locks=float(os.environ.get('LOCKS','0'))); CAMS = True; SFX += '-as-read'          # locks and levers too
    J = [(0,37,7,'table',N,{}),(0,123,8,'table',N,{}),(0,99,6,'table',N,{}),(995,7,3,'table',N,{}),(0,111,6,'table',N,{})]+[(random.randrange(1000),random.randrange(1000),1,'sum',N,{}) for _ in range(12)]
    nohalf = copy.deepcopy(N); nohalf['sz'] = [(-3,5,-.68*25.4),(176,183,0.)]
    noreset = copy.deepcopy(N); noreset['a'] = [(294,295,0.)]
    once = copy.deepcopy(N); once['c'] = [(74,126,-360.),(254,358,-720.)]
    X = [(199,1,2,'lock leaves 8 deg late',shift('even',2,8,8),{}),
         (199,1,2,'arms start 8 deg of crank early',shift('c',0,-8,-8),{}),
         (199,1,2,'warning axis never drops',{**N,'dz':[(67,75,0.)]},{}),
         (200,5,2,'sectors never lift halfway',nohalf,{}),
         (0,99,3,'levers never reset',noreset,{}),
         (0,9,1,'giving starts before the lock is out',shift('arm',0,-6,0),{}),
         (0,9,1,'giver lock leaves 10 deg late',shift('odd',0,10,10),{}),
         (200,5,1,'giver lock never opens for restoring',{**N,'odd':[r for r in N['odd'] if r[0] not in (110,)]},{}),
         (0,5,2,'number never restored',{**N,'T':[(114,174,0.)]},{}),
         (199,1,1,'CONTROL one carry turn, not two',once,{}),
         (199,1,1,'CONTROL true timing',N,{})]
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'; J = J if part != 'broken' else []; X = X if part != 'sums' else []
    from concurrent.futures import as_completed
    with ProcessPoolExecutor(4 if part == 'sums' else 3) as ex:
        fs = {ex.submit(one, j): i for i, j in enumerate(J+X)}; R = [None]*len(fs)
        for f in as_completed(fs): R[fs[f]] = r = f.result(); print('  done', round(time.time()-t0), 's', r[0], r[1] if isinstance(r[1],str) else r[1][-1], flush=True)
    print('=== table', READER, 'on traced cams' if CAMS else 'on the timing chart', round(time.time()-t0), 's'); ok = tot = 0
    for (a,b,n,nm), o, v in R[:len(J)]:
        want = [(f'{(a+b*(i+1))%1000:03d}', f'{b:03d}') for i in range(n)]; good = sum(x == y for x, y in zip(o,want)) if isinstance(o,list) else 0; ok += good; tot += n
        if nm == 'table': print(f' start {a:03d}, add {b:03d} each turn:', ' '.join(x[0] for x in o) if isinstance(o,list) else o)
        elif good != n: print(' WRONG', a, b, o)
    print(' turns right:', ok, 'of', tot)
    for (a,b,n,nm), o, v in R[len(J):]: print(f' sabotage, {nm}: {a} + {b} ->', [x[0]+'/'+x[1] for x in o] if isinstance(o,list) else 'JAM: '+o)
    json.dump([[*k, o] for k, o, v in R], open(os.path.join(H,f'crank-test-{part}{SFX}.json'),'w'), indent=0)
