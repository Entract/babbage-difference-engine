"""Does each traced outline lie on Babbage's ink? For every outline kept in scan pixels: the distance from points along it to the nearest ink line.
python -X utf8 ink_check.py            Control: the same outlines moved 1 mm aside must do much worse.
What it cannot tell: whether a line belongs to that part, or which side of it is metal. Hidden sides, drawn dashed or not at all, count against an outline here."""
import json, os, glob, sys, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image; Image.MAX_IMAGE_PIXELS = None
from scipy import ndimage as nd
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H,'../..'); MM = 294.4/25.4
SCAN = {os.path.basename(f)[1:4]: f for f in glob.glob(S+'/drawings/a*.jpg') if 'a178' not in f}
def ink(n):
    '''distance to the nearest ink, in pixels, at half size. Ink: darker or redder than the paper round it'''
    im = Image.open(SCAN[n]).convert('RGB'); im = im.resize((im.width//2,im.height//2),Image.BOX); a = np.asarray(im,float); v = a.min(2); bg = nd.uniform_filter(v,41); return nd.distance_transform_edt(~(v < bg-9)).astype('f4')*2
def outlines():
    for f in sorted(glob.glob(S+'/clean/codex/outlines*.json')):
        d = json.load(open(f,encoding='utf8')); own = str(d.get('source','')) or ''
        for k, p in d['parts'].items():
            n = str(p.get('sheet') or '')[:3] or (own[1:4] if own.startswith('a') else ''); role = str(p.get('role','metal'))
            if n in SCAN and len(p.get('px') or []) > 2: yield 'Codex', os.path.basename(f)[9:-5].strip('-') or 'adding parts', n, k, role, [q[:2] for q in p['px']]
    for f, name in (('outlines.json','adding parts'),('outlines2.json','adding parts'),('outlines3.json','adding parts')):
        d = json.load(open(os.path.join(H,f),encoding='utf8'))
        for k, p in (d['parts'] if 'parts' in d else d).items():
            q = p['px'] if isinstance(p,dict) and 'px' in p else p
            if isinstance(q,list) and len(q) > 2 and isinstance(q[0],(list,tuple)) and len(q[0]) >= 2: yield 'Claude', name, '171', k, 'metal', [r[:2] for r in q]
def walk(p, step=4.):
    p = np.array(p,float); p = np.r_[p,p[:1]] if np.hypot(*(p[0]-p[-1])) > .5 else p; L = np.hypot(*np.diff(p,axis=0).T); s = np.r_[0,np.cumsum(L)]; t = np.arange(0,s[-1],step); return np.c_[np.interp(t,s,p[:,0]),np.interp(t,s,p[:,1])]
def sheet(job):
    n, items = job; D = ink(n); out = []
    for who, grp, k, role, p in items:
        q = walk(p); at = lambda q: D[np.clip((q[:,1]/2).round().astype(int),0,D.shape[0]-1),np.clip((q[:,0]/2).round().astype(int),0,D.shape[1]-1)]; d = at(q); c = np.concatenate([at(q+np.array(v)*MM) for v in ((.707,.707),(-.707,.707))]); out.append((who,grp,n,k,role,len(q),float(np.median(d)),float((d <= 4).mean()),float(np.median(c)),float((c <= 4).mean())))
    return out
if __name__ == '__main__':
    J = {}
    for who, grp, n, k, role, p in outlines(): J.setdefault(n,[]).append((who,grp,k,role,p))
    with ProcessPoolExecutor(4) as ex: R = [r for x in ex.map(sheet,sorted(J.items(),key=lambda j: -len(j[1]))) for r in x]
    json.dump(R,open(os.path.join(H,'ink-check.json'),'w',encoding='utf8'),ensure_ascii=False,indent=0)
    G = {}; [G.setdefault((r[0],r[1],r[2]),[]).append(r) for r in R if r[4] not in ('envelope','reference')]
    print(f'{len(R)} outlines on {len(J)} sheets. On the ink means within 4 px, a third of a millimetre on the full-size sheets'); print('who     group                 sheet outlines  points   on ink   moved 1 mm')
    for g, v in sorted(G.items()): w = np.array([r[5] for r in v],float); print(f'{g[0]:7} {g[1]:22} A/{g[2]} {len(v):5} {int(w.sum()):8}   {np.average([r[7] for r in v],weights=w):6.1%}   {np.average([r[9] for r in v],weights=w):6.1%}')
    v = [r for r in R if r[4] not in ('envelope','reference')]; w = np.array([r[5] for r in v],float); print(f"all: {np.average([r[7] for r in v],weights=w):.1%} on ink, control {np.average([r[9] for r in v],weights=w):.1%}")
    print('least on ink:'); [print(f'  {r[7]:5.0%} of {r[5]:5} points, middle {r[6]:4.1f} px   {r[0]} A/{r[2]} {r[3]} ({r[4]})') for r in sorted(v,key=lambda r: r[7])[:45]]
