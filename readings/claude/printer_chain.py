"""One digit on the results wheel: how far does each type wheel turn, by Babbage's own drawing (A/172)? Tooth pitches from the ink by autocorrelation; type angles from the ink by correlating the ring with itself turned. Scale from his figure on A/147: small and large punch wheels 17 1/4 inches apart."""
import numpy as np, os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
im=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../drawings/a172-end-view-inking-printing-stereotype.jpg')).convert('L'); k=11602/1700
def ink(b): a=np.asarray(im.crop(tuple(int(v) for v in b)),float); from_=np.asarray(Image.fromarray(a.astype('uint8')).resize((max(1,a.shape[1]//40),max(1,a.shape[0]//40))).resize((a.shape[1],a.shape[0])),float); return np.clip(from_-a-8,0,60)
def period(s,lo,hi,step):
    s=s-s.mean(); L=np.arange(lo,hi,step); x=np.arange(len(s)); v=[np.corrcoef(s[:int(len(s)-l)-1],np.interp(x[:int(len(s)-l)-1]+l,x,s))[0,1] for l in L]; i=int(np.argmax(v)); return L[i],v[i]
O={'z1':(925*k,370*k,320*k/1463),'z2':(1010*k,740*k,1.),'z3':(770*k,150*k,1.)}; P=lambda z,x,y:(O[z][0]+x*O[z][2],O[z][1]+y*O[z][2])
def rack(name,z,b,ax):
    q=[*P(z,*b[:2]),*P(z,*b[2:])]; s=ink(q).sum(ax); m=[period(s,n*57-14*n/n-6,n*57+20,.1) for n in (1,)][0]; n=3; r=period(s,n*m[0]-8,n*m[0]+8,.1); print(f'{name}: pitch {r[0]/n:.2f} px (match {r[1]:.2f})'); return r[0]/n
r=[rack('rack under the print wheel','z1',(20,1472,440,1490),0),rack('rack over the large punch wheel','z2',(0,122,380,148),0),rack('tall rack at its pinion','z3',(476,0,500,380),1)]
def ring(name,z,c,r0,r1,a0,a1,lo,hi):                       # centre refined by nothing: read from the centre mark
    cx,cy=P(z,*c); s=O[z][2]; A=np.radians(np.arange(a0,a1,.02)); R=np.arange(r0*s,r1*s,1.); g=ink((cx-900,cy-1100,cx+1100,cy+1100)); X=(900+np.outer(R,np.cos(A))).astype(int); Y=(1100+np.outer(R,np.sin(A))).astype(int); v=g[Y,X].sum(0); v=np.convolve(v,np.ones(15)/15,'same'); q=period(v,lo/.02,hi/.02,.5); print(f'{name}: {q[0]*.02:.2f} degrees (match {q[1]:.2f})'); return q[0]*.02
tp=ring('print wheel, type to type','z1',(709,727),618,668,-3,45,4,5.6); sp=ring('large punch wheel, type to type','z2',(477,477),375,470,5,88,14,18)
px=(1080-337)*k; centres=5071.; pxmm=centres/438.15; digit=np.pi*np.hypot(88.7482746721877,49.7014218970735)/40
print(f'scale {pxmm:.3f} px a mm (other full-size sheets: 11.58 to 11.59)'); p=np.mean(r)/pxmm; print(f'rack tooth {p:.3f} mm; one digit at the sector {digit:.3f} mm = {digit/p:.3f} rack teeth')
for n,a,z,yr in (('print wheel',tp,'z1',1481-727),('large punch wheel',sp,'z2',477-137)): R=yr*O[z][2]/pxmm; print(f'{n}: pitch radius {R:.1f} mm; one digit turns it {np.degrees(digit/R):.2f} degrees; his types stand {a:.2f} apart; off by {np.degrees(digit/R)-a:+.2f}, {9*(np.degrees(digit/R)-a):+.1f} over nine digits')
