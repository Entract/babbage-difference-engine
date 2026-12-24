"""Animate the traced cams driving the arm by contact, with the motion plotted against Babbage's table."""
import sys; sys.argv = sys.argv[:1]
from cam_test import *
import rack_measure as rk, io, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
from shapely.geometry import MultiPoint
R = os.path.join(H,'./'); T, a27, a28 = sweep(1.); mid = (a27+a28)/2; mid -= mid[0]
ratio = rk.pitch(rk.gear()[1],9.)[0]/(rk.pitch(rk.rack().astype(float),94)[0]/rk.S/25.4); pin = c['link_pin']-I
X = lambda d: I[0]+pin[0]*np.cos(np.radians(d))-pin[1]*np.sin(np.radians(d)); turn = np.array([abs(X(d)-X(mid.min()))/25.4*ratio for d in mid]); k = (T+DRAWN)%360; o = np.argsort(k)
lug = lambda a, ra, b, rb: MultiPoint([*Point(*a).buffer(ra).exterior.coords, *Point(*b).buffer(rb).exterior.coords]).convex_hull
arm = lug(I,13,c['roller27'],11).union(lug(I,13,c['link_pin'],10)).union(lug(c['roller28'],11,I+(c['link_pin']-I)*.62,10)).union(Point(*I).buffer(rad['pivot_hub'])).union(Point(*c['link_pin']).buffer(rad['link_eye']))
f = []; rot = affinity.rotate
for th in np.arange(-72,288,5):
    j = int(th%360); fig = plt.figure(figsize=(11,6.2), dpi=80); ax = fig.add_axes([0,.02,.56,.9]); q = lambda g, col, al, z: ax.fill(*g.exterior.xy, fc=col, ec='#333', lw=1, alpha=al, zorder=z); C_ = tuple(C)
    ax.fill(*lug((X(mid[j])-190, c['link_pin'][1]), 8, (X(mid[j]), c['link_pin'][1]), 8).exterior.xy, fc='#8d949c', ec='#333', zorder=1)
    for n, col, z in (('cam27','#c98a3b',2),('cam28','#2f7fb5',5)): q(rot(cam[n],-th,origin=C_), col, 1, z)
    r = lambda g: rot(g,mid[j],origin=tuple(I))
    for n, col, z in (('roller27','#7a4f17',3),('roller28','#17486a',6)): q(r(Point(*c[n]).buffer(rad[n])), col, 1, z)
    q(r(arm),'#b9bec4',.95,4); q(Point(*C).buffer(rad['shaft']),'#ddd',1,7); q(Point(*I).buffer(rad['pivot_pin']),'#ddd',1,7)
    ax.set_xlim(395,955); ax.set_ylim(530,75); ax.set_aspect('equal'); ax.axis('off')
    fig.text(.03,.93,'Babbage\'s cams, traced from his 1847 drawing, turning the sector shaft',fontsize=15,weight='bold')
    fig.text(.6,.83,f'Crank {int((th+72)%360)}°     Shaft turned {turn[j]:.0f}°',fontsize=14)
    b = fig.add_axes([.62,.2,.35,.55]); [b.axvspan(*w, color='#e3e6ea', lw=0) for w in ((7.2,72),(295.2,360))]; b.plot(k[o],turn[o],color='#2f7fb5',lw=2.2); b.plot([(th+72)%360],[turn[j]],'o',color='#b3261e',ms=10)
    b.set_xlim(0,360); b.set_ylim(-4,92); b.set_xticks(range(0,361,72)); b.set_xlabel('Crank, degrees',fontsize=12); b.set_title('Shaft angle, degrees',fontsize=12,loc='left'); [b.spines[s].set_visible(False) for s in ('top','right')]
    fig.text(.62,.05,'Grey: when Babbage\'s own timing table\nsays the shaft should move',fontsize=12); s = io.BytesIO(); fig.savefig(s); plt.close(fig); f.append(Image.open(s).convert('RGB').quantize(96,dither=0))
f[0].save(R+'cams-driving-sector-shaft.gif', save_all=True, append_images=f[1:], duration=90, loop=0, optimize=True); print(len(f), os.path.getsize(R+'cams-driving-sector-shaft.gif')//1024,'KB')
im = Image.new('RGB',(880,992)); [im.paste(f[i].convert('RGB'),(0,496*n)) for n, i in enumerate((6,66))]; im.save(R+'_check.png')
