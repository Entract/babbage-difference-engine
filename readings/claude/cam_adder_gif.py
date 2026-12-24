"""3D adder beside the traced cams that move its restoring shaft, both at the same crank angle."""
import sys; sys.argv = sys.argv[:1]
import cam_drive as cd; from cam_test import *; from PIL import Image, ImageDraw, ImageFont; from shapely.geometry import MultiPoint
R = os.path.join(H,'./'); D = json.load(open(os.path.join(H,'cam-cycle.json'))); F = lambda s, b='': ImageFont.truetype(f'arial{b}.ttf', s)
T, hi, lo = sweep(1.); p = 0.; pos = []
for th in np.tile(np.arange(360),2): p = min(max(p,lo[th]),hi[th]); pos.append(p)
pos = pos[360:]; rot = affinity.rotate; Z = 2; px = lambda g, dx=0: [((x-395)*.86*Z+dx, (y-70)*.86*Z) for x, y in g.exterior.coords]
lug = lambda a, ra, b, rb: MultiPoint([*Point(*a).buffer(ra).exterior.coords, *Point(*b).buffer(rb).exterior.coords]).convex_hull
arm = lug(I,13,c['roller27'],11).union(lug(I,13,c['link_pin'],10)).union(lug(c['roller28'],11,I+(c['link_pin']-I)*.62,10)).union(Point(*I).buffer(rad['pivot_hub'])).union(Point(*c['link_pin']).buffer(rad['link_eye']))
def cams(a):
    th = (a-DRAWN-180)%360; s = pos[int(round(th))%360]; im = Image.new('RGB',(490*Z,400*Z),'white'); d = ImageDraw.Draw(im); q = lambda g, col: (d.polygon(px(g),fill=col), d.line(px(g),fill='#333',width=3)); r = lambda g: rot(g,s,origin=tuple(I)); e = r(Point(*c['link_pin']))
    q(lug((e.x-190,c['link_pin'][1]),8,(e.x,c['link_pin'][1]),8),'#8d949c'); q(rot(cam['cam27'],-th,origin=tuple(C)),'#c98a3b'); q(r(Point(*c['roller27']).buffer(rad['roller27'])),'#7a4f17'); q(r(arm),'#b9bec4'); q(rot(cam['cam28'],-th,origin=tuple(C)),'#2f7fb5'); q(r(Point(*c['roller28']).buffer(rad['roller28'])),'#17486a')
    q(Point(*C).buffer(rad['shaft']),'#ddd'); q(Point(*I).buffer(rad['pivot_pin']),'#ddd'); return im.resize((490,400), Image.LANCZOS)
out = []; dur = []
for i in range(0,181,2):
    a = D['crank'][i]; t, b = divmod(a+3,360); b -= 3; im = Image.new('RGB',(1260,730),'white'); im.paste(Image.open(f'{R}_r/hero_{i+1:03d}.png').convert('RGB'),(0,110)); im.paste(cams(a),(765,215)); d = ImageDraw.Draw(im)
    msg = 'The cams swing the yellow arms: the right column gets its number back' if 114 <= b <= 180 else 'The cams swing the yellow arms back out of the way' if 185 <= b <= 252 else 'The right column gives its number to the left' if b < 67 else 'Carrying the tens; the cams hold the yellow arms still' if b < 114 else 'The cams hold the yellow arms still'
    end = i == 180; d.text((20,14), 'Two turns of the crank: 125, 162, 199' if end else msg, font=F(25), fill='black'); L_, G_ = D['read'][i]
    d.text((20,60),'Left column',font=F(24),fill='#555'); d.text((160,48),L_,font=F(42,'bd'),fill='#a3590f'); d.text((300,60),'Right column',font=F(24),fill='#555'); d.text((455,48),G_,font=F(42,'bd'),fill='#75601a')
    d.text((780,122),"Babbage's cams, traced from A/170",font=F(24,'bd'),fill='black'); d.text((780,156),'They now move the yellow restoring arms',font=F(21),fill='#444'); d.text((780,640),f'Crank {0 if end else int(round(b))%360}°, turn {2 if end else int(t)+1} of 2',font=F(26),fill='#b3261e'); d.text((780,676),'Other shafts still follow the timing chart',font=F(20),fill='#444'); out.append(im); dur.append(110)
dur[0] = 1200; dur[-1] = 3000; q = [x.quantize(80,dither=0) for x in out]; f = R+'adder-on-real-cams.gif'; q[0].save(f,save_all=True,append_images=q[1:],duration=dur,loop=0,optimize=True); print(len(out), os.path.getsize(f)//1024,'KB')
s = Image.new('RGB',(1260,1460)); [s.paste(out[k],(0,730*n)) for n, k in enumerate((18,63))]; s.resize((945,1095)).save(R+'_r/check.png')
