"""How thick are the teeth, as a share of the pitch? Ink crossings along lines at several depths. Tooth and gap are told apart by order."""
import numpy as np
from printer_read import load, samp
def cross(g,px):                                             # centres of the ink lines along one line
    d=np.convolve(np.median(g)-g,np.ones(3)/3,'same'); i=[k for k in range(2,len(d)-2) if d[k]>22 and d[k]==d[k-2:k+3].max()]; o=[]
    for k in i:
        if not o or k-o[-1]>px*.12: o.append(k)
    return np.array(o,float)
def duty(g,pitch,name):
    c=cross(g,pitch); w=np.diff(c); w=w[(w>.25*pitch)&(w<.75*pitch)]; a=np.median(w[w<np.median(w)]) if len(w)>3 else np.nan; b=np.median(w[w>=np.median(w)]) if len(w)>3 else np.nan; s=c[0]/pitch if len(c) else 0; print(f'  {name}: {len(w)} spans; two kinds {a/pitch:.3f} and {b/pitch:.3f} of the pitch',[round(v/pitch,2) for v in w[:10]])
a=load('a172-end-view-inking-printing-stereotype.jpg',(0,0,11602,8148)); b=load('a176-plan-calculating-part-conveying-numbers.jpg',(0,0,11346,7986)); k=11602/1700
def rim(im,c,r,a0,a1,N,name): t=np.radians(np.arange(a0,a1,np.degrees(.5/r))); duty(samp(im,c[0]+r*np.cos(t),c[1]+r*np.sin(t)),2*np.pi*r/N*2,f'{name} r {r}')
print('pinion, 128 to 162'); [rim(a,(5591.4,1283.),r,60,300,16,'') for r in (135,140,145,150)]
print('print wheel, rear, 1098 to 1135'); [rim(a,(7368.9,3608.9),r,196,231,122,'') for r in (1104,1110,1117,1124)]
print('tall rack, roots 563, tips 600'); [duty(samp(a,np.full(1560,830*k+x),300*k+np.arange(550,1330,.5)),57.28*2,f'x {x}') for x in (572,580,588)]
print('sector, 546 to 614'); [rim(b,(3203.5,5174.4),r,-25,60,40,'') for r in (560,575,588,600)]
print('sideways rack, teeth to the sector'); [duty(samp(b,np.full(1000,285*k*0+1902.05+x*1.3738),3937.7+1.3738*np.arange(195,700,.5)[:1000]),92.4/1.3738*2,f'x {x}') for x in (500,510,520)]
