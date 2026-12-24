"""Pitches of the straight racks between the results wheels and the print wheels, from the ink of A/176 (plan) and A/172 (end view)."""
import numpy as np
from printer_read import load, circle
def line(a,x0,x1,y0,y1,lo,hi,name,px):
    g=a[int(y0):int(y1),int(x0):int(x1)]; s=(np.median(g,0)[None]-g).clip(0,60).sum(1); s=np.convolve(s,np.ones(5)/5,'same'); s-=s.mean(); t=np.arange(len(s)); P=np.arange(lo,hi,.01); f=[abs((s*np.exp(-2j*np.pi*t/p)).sum())+.7*abs((s*np.exp(-4j*np.pi*t/p)).sum()) for p in P]; p=P[int(np.argmax(f))]; print(f'{name}: {p:.2f} px = {p/px:.3f} mm over {len(s)/p:.0f} pitches'); return p/px
k=11346/1700; a=load('a176-plan-calculating-part-conveying-numbers.jpg',(0,0,11346,7986)); ox,oy=285*k,590*k; f=1301/947; X=lambda x:ox+x*f; Y=lambda y:oy+y*f
# scale: sixth to seventh column is 177.4965 mm
c=[circle(a,(x*k,y*k),r,win=10)[0] for x,y,r in ((632.6,688.2,24.5*k),(1029.5,684.5,24.5*k),(1337.2,682.4,24.5*k))]; print('wheel axes',[v.round(1) for v in c]); px=np.hypot(*(c[2]-c[1]))/177.4965; print(f'A/176 scale {px:.3f} px a mm')
s=circle(a,(3205,5174),148,win=8); print('sector axis',s[0].round(1),round(s[1],1),round(s[2],2),'from the results wheel, mm',((s[0]-c[0])/px).round(2))
r=dict(small=line(a,X(190),X(258),Y(478),Y(1062),50,66,'small teeth, engine end',px),big=line(a,X(492),X(534),Y(330),Y(730),84,100,'teeth to the sector',px),v=line(a,X(135),X(174),Y(360),Y(1030),84,100,'lock notches, engine end',px))
b=load('a172-end-view-inking-printing-stereotype.jpg',(0,0,11602,8148)); q=11602/1700; bx,by=830*q,300*q; ps=11.574
t=dict(tall=line(b,bx+568,bx+598,by+545,by+1330,50,66,'tall rack, print wheel end',ps),v=line(b,bx+150,bx+188,by+690,by+1600,84,100,'tall rack, lock notches',ps),top=line(b,770*q+474,770*q+504,150*q-420,150*q+380,50,66,'tall rack, pinion end',ps))
print('one digit at the sector 7.989 mm; at the tall rack, by the small teeth:',round(7.989/r['small']*t['tall'],3),'his notches there:',round(t['v'],3))
