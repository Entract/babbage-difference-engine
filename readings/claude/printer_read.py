"""Printer gears off the ink (A/172, A/176): each wheel is unrolled about its centre mark and its teeth, types and notches measured round the rim. printer_read.py [folder for pictures]"""
import numpy as np, os, sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'../../drawings/'); out=sys.argv[1] if len(sys.argv)>1 else None
def load(n,box):
    a=np.asarray(Image.open(D+n).convert('L').crop([int(v) for v in box]),float); return a
def samp(a,x,y):
    x=np.clip(x,0,a.shape[1]-2); y=np.clip(y,0,a.shape[0]-2); i=x.astype(int); j=y.astype(int); u=x-i; v=y-j; return a[j,i]*(1-u)*(1-v)+a[j,i+1]*u*(1-v)+a[j+1,i]*(1-u)*v+a[j+1,i+1]*u*v
def circle(a,c,r,win=6,n=720,arcs=((0,360),)):                # centre and radius of a drawn circle
    c=np.array(c,float)
    for _ in range(6):
        t=np.radians(np.concatenate([np.arange(p,q,.5) for p,q in arcs])); o=np.arange(-win,win+.01,.5); g=samp(a,c[0]+np.outer(np.cos(t),r+o),c[1]+np.outer(np.sin(t),r+o)); d=np.median(g,1)-g.min(1); k=d>np.median(d)*.6; e=o[g.argmin(1)]; A=np.c_[np.cos(t),np.sin(t),np.ones_like(t)]
        for _ in range(4): f=np.linalg.lstsq(A[k],e[k],rcond=None)[0]; k=k&(abs(A@f-e)<1.5)
        c+=f[:2]; r+=f[2]
    return c,r,k.mean()
def unroll(a,c,r0,r1,a0,a1,name):
    t=np.arange(a0,a1,.02); R=np.arange(r0,r1,1.); g=samp(a,c[0]+np.outer(R,np.cos(np.radians(t))),c[1]+np.outer(R,np.sin(np.radians(t))))
    if out: im=Image.fromarray(np.clip((g-g.min())*255/(g.max()-g.min()),0,255).astype('uint8')); im.resize((min(2000,im.size[0]),im.size[1]*2)).save(f'{out}/u_{name}.png')
    return t,R,g
def pitch(t,g,lo,hi,name,r):
    s=(np.median(g,1)[:,None]-g).clip(0,60).sum(0); s=np.convolve(s,np.ones(9)/9,'same'); s-=s.mean(); P=np.arange(lo,hi,.001); f=np.array([abs((s*np.exp(-2j*np.pi*t/p)).sum())+.7*abs((s*np.exp(-4j*np.pi*t/p)).sum()) for p in P]); p=P[f.argmax()]; print(f'{name}: every {p:.3f} degrees = {360/p:.2f} in a full turn (rim {r:.1f} px)'); return p
if __name__=='__main__':
    k=11602/1700; a=load('a172-end-view-inking-printing-stereotype.jpg',(0,0,11602,8148)); P=lambda z,x,y:{'z1':(925*k+x*320*k/1463,370*k+y*320*k/1463),'z2':(1010*k+x,740*k+y),'z3':(770*k+x,150*k+y)}[z]
    s=320*k/1463
    c,r,q=circle(a,P('z1',709,727),615*s,arcs=((-35,40),(150,200))); print('print wheel, inner rim circle: centre',c.round(1),'radius',round(r,1),'found',round(q,2)); cw=c
    t,R,g=unroll(a,c,735*s,775*s,92,135,'wheel_low'); pitch(t,g,2.6,3.3,'print wheel, teeth to the lower rack',755*s)
    t,R,g=unroll(a,c,735*s,775*s,180,230,'wheel_back'); pitch(t,g,2.6,3.3,'print wheel, teeth to the tall rack',755*s)
    t,R,g=unroll(a,c,620*s,672*s,-3,46,'types'); pitch(t,g,4.2,5.4,'print wheel, types',650*s)
    t,R,g=unroll(a,c,615*s,680*s,-68,-32,'notches'); pitch(t,g,4.2,5.4,'print wheel, lock notches',650*s)
    c,r,q=circle(a,P('z2',477,477),93); print('large punch wheel, bore: centre',c.round(1),'radius',round(r,1),'found',round(q,2)); cp=c
    t,R,g=unroll(a,c,305,358,110,300,'punch_teeth'); pitch(t,g,8.8,10.4,'punch wheel, teeth',340)
    t,R,g=unroll(a,c,375,475,-65,96,'punch_types'); pitch(t,g,14.5,17,'punch wheel, types',430)
    c,r,q=circle(a,P('z3',337,260),54); print('spindle pinion: centre',c.round(1),'found',round(q,2)); t,R,g=unroll(a,c,128,165,40,320,'pinion'); pitch(t,g,20,26,'spindle pinion, teeth',145)
    print('wheel to large punch, px',(cp-cw).round(1))
