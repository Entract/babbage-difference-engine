"""Finds surfaces of the room that lie in the same plane and cover each other. In a headset they flicker. Where both have the same colour nobody sees it.
python flicker.py ROOM.json [how near, in metres]"""
import sys, json, numpy as np
r=json.load(open(sys.argv[1],encoding='utf8')); near=float(sys.argv[2]) if len(sys.argv)>2 else .0004
sheets=[]      # the pictures and the signs that the page draws itself
Q=[]; cov=set()
for s in r['signs']: cov.add(s['piece'])
for p in r['pictures']:
    if p.get('pieces'): cov.update(range(p['pieces'][0],p['pieces'][0]+p['pieces'][1]))
    else: Q.append(('picture '+p['id'],p['o'],p['u'],p['v'],p['n']))
cov.update(range(r['board']['piece'],r['board']['piece']+0))
for i,q in enumerate(r['quads']):
    name=q['mat']+(' (sheet)' if i in cov else '')
    Q.append((f"{i} {name}",q['o'],q['u'],q['v'],q['n']))
O=np.array([q[1] for q in Q],float); U=np.array([q[2] for q in Q],float); V=np.array([q[3] for q in Q],float); N=np.cross(U,V); area=np.linalg.norm(N,axis=1); N/=area[:,None]; want=np.array([q[4] for q in Q],float); flip=(N*want).sum(1)<0; N[flip]*=-1
d=(O*N).sum(1); key=np.round(N,3); found=0
groups={}
for i,k in enumerate(map(tuple,key)): groups.setdefault(k,[]).append(i)
C=np.stack([O,O+U,O+U+V,O+V],1)
for k,g in groups.items():
    g=np.array(g); o=np.argsort(d[g]); g=g[o]; n=np.array(k); n/=np.linalg.norm(n); a=np.array([0,1,0]) if abs(n[1])<.9 else np.array([1,0,0]); x=np.cross(a,n); x/=np.linalg.norm(x); y=np.cross(n,x); P=np.stack([C[g]@x,C[g]@y],-1); lo=P.min(1); hi=P.max(1); D=d[g]
    for i in range(len(g)):
        j=i+1
        while j<len(g) and D[j]-D[i]<near:
            w=np.minimum(hi[i],hi[j])-np.maximum(lo[i],lo[j])
            if (w>.002).all() and w[0]*w[1]>2e-5: found+=1; print(f"{(D[j]-D[i])*1000:.2f} mm apart, {w[0]*1000:.0f} x {w[1]*1000:.0f} mm in common: {Q[g[i]][0]}  |  {Q[g[j]][0]}  at {np.round((np.maximum(lo[i],lo[j])+w/2)@np.stack([x,y])+n*D[i],2)}") if found<=40 else None
            j+=1
print(len(Q),'surfaces,',found,'pairs in one plane')
