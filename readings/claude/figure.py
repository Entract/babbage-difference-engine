"""Tint metal over A/171; trace ONE carry arm, rotate to all 15 and test it against the drawn ink (t-123)."""
import json, os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
from measure import im, H
Image.MAX_IMAGE_PIXELS = None
m = json.load(open(os.path.join(H,'measurements.json'))); C = np.array(m['carry_collar'][0][:2]); S = m['px_per_mm']
k = 1300/1500; hx = lambda p: np.array(p, float)*k+[2450,3650]
bar = hx([(655,510),(627,115),(676,85),(683,135),(755,500),(741,543),(658,560)])
loz = hx([(498,241),(560,170),(622,115),(675,82),(717,80),(700,124),(683,136),(630,168),(596,206)])
def rot(P, a):
    a = np.radians(a); M = np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); return (P-C)@M.T+C
e = m['arm_edges']['380']; base = (256.9+267.12)/2
mids = [(a+b)/2 for a, b in zip(e, e[1:]) if 9.6 < b-a < 11.0]
print('arm mid angles', [round(x,1) for x in mids], 'pitches', np.round(np.diff(sorted(mids)),1))
mids = sorted(mids+[(30.43+41.42)/2])  # C15/C30: its edge pair has a label line between
off = [round(a-base,2) for a in mids]
m['arm_mid_angles_deg_clockwise_from_right'] = [round(a,2) for a in mids]; m['arm_pitches_deg'] = [round(float(x),2) for x in np.diff(mids)]
dark = lambda P: float(np.mean([im[int(y)-3:int(y)+4, int(x)-3:int(x)+4].min() for x, y in P]))
def edge(P, n=60): return np.concatenate([np.linspace(P[i], P[(i+1)%len(P)], n) for i in range(len(P))])
sc = {o: dark(edge(rot(loz, o))) for o in off}
bgd = {o: dark(edge(rot(loz, o+11.25))) for o in off}
print('lozenge outline darkness on-arm / half-pitch-off', {o: (round(sc[o]), round(bgd[o])) for o in off})
rad = lambda P: np.hypot(*(P-C).T)/S
print('lozenge r mm', rad(loz).min(), rad(loz).max())
w = {}
for r in ('300','340','380','420'):
    e = m['arm_edges'][r]; lo, hi = {'300':(14.0,16.0),'340':(11.5,13.4),'380':(9.6,11.1),'420':(8.2,9.6)}[r]
    v = [2*float(r)*np.sin(np.radians((b-a)/2))/S for a, b in zip(e, e[1:]) if lo < b-a < hi]; w[r] = (round(float(r)/S,1), len(v), round(np.mean(v),2), round(np.std(v),2))
print('bar width mm by radius (r_mm, n, mean, sd)', w)
L = 1850/1500; lx = lambda p: np.array(p, float)*L+[1850,4450]
W = lx([(705,470)])[0]
parts = {
 'lever': [[(835,350),(905,298),(1250,98),(1262,137),(868,405)], [(1242,50),(1272,85),(1262,137),(1245,190),(1188,228),(1212,180),(1228,120)],
   [(300,430),(535,430),(535,496),(300,478)], [(275,302),(326,322),(300,430),(300,478),(315,592),(268,607),(258,590),(268,565),(250,545),(245,490),(258,475),(243,455),(246,400),(268,380),(258,358),(276,340),(264,325)],
   [(678,642),(737,642),(733,790),(685,790)], [(572,720),(640,748),(710,754),(780,745),(852,712),(880,812),(858,822),(832,768),(780,785),(710,793),(622,780),(608,828),(562,815),(548,845),(530,825)]],
 'claw': [[(625,742),(570,755),(520,790),(490,840),(480,905),(492,940),(510,945),(517,935),(512,900),(520,840),(550,800),(590,783),(622,781)]],
 'detent': [[(225,330),(262,320),(276,340),(270,352),(246,362),(212,512),(168,612),(170,650),(240,752),(183,768),(130,650),(128,590),(150,530)]]}
m['arm_bar_width_mm'] = {str(v[0]): {'n': v[1], 'mean': round(float(v[2]),2), 'sd': round(float(v[3]),2)} for v in w.values()}; m['end_block_r_mm'] = [round(float(rad(loz).min()),1), round(float(rad(loz).max()),1)]
m['trace_test_darkness_on_vs_off'] = {str(o): [round(sc[o]), round(bgd[o])] for o in off}
json.dump(m, open('measurements.json','w'), indent=1)
x0,y0,x1,y1 = 1850,3650,3750,5700
bg = ImageOps.autocontrast(Image.fromarray(im[y0:y1,x0:x1].astype('uint8')), cutoff=(0.5,20)).convert('RGB')
ov = Image.new('RGBA', bg.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
pt = lambda P: [tuple(p) for p in (np.array(P)-[x0,y0])]
ST, DK, BR, CL, DT = (70,130,200,120),(20,70,150,150),(214,140,30,130),(200,50,50,150),(90,160,90,150)
for a in off: d.polygon(pt(rot(bar,a)), fill=ST); d.polygon(pt(rot(loz,a)), fill=DK)
def ring(c, a, b, f):
    t = np.radians(np.arange(0,361,2)); u = np.c_[np.cos(t),np.sin(t)]; d.polygon(pt(np.r_[c+b*u, c+a*u[::-1]]), fill=f)
ring(C,134,187.5,ST); ring(W,150*L,174*L,BR)
for P in parts['lever']: d.polygon(pt(lx(P)), fill=BR)
for P in parts['claw']: d.polygon(pt(lx(P)), fill=CL)
for P in parts['detent']: d.polygon(pt(lx(P)), fill=DT)
out = Image.alpha_composite(bg.convert('RGBA'), ov); d = ImageDraw.Draw(out); f = ImageFont.truetype('arial.ttf', 40)
def lab(p, s, c): b = d.textbbox(p, s, font=f); d.rectangle((b[0]-6,b[1]-4,b[2]+6,b[3]+4), fill='white'); d.text(p, s, font=f, fill=c)
lab((30,30),'Blue: carry arms (metal), dark = end block',(20,70,150)); lab((30,90),'Orange: carry lever, one piece',(170,100,0)); lab((30,150),'Red: its warning claw, one level lower',(180,30,30)); lab((30,210),'Green: sprung detent lever',(40,110,40)); lab((30,270),'Uncoloured between arms = EMPTY',(0,0,0))
out.convert('RGB').resize((1300,int(1300*out.height/out.width)), Image.LANCZOS).save('carry-metal-map.png')
