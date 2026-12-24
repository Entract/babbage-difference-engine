"""The same carry arms on the same ink: the September model's wedges, taken from its own script, and the arms this engine uses (t-153)."""
import json, os, re, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H,'..','..','..','..','..')
m = json.load(open(os.path.join(H,'measurements.json'))); C = np.array(m['carry_collar'][0][:2]); S = m['px_per_mm']
src = open(os.path.join(R,'plan','blender','scripts','de2','carry_axis.py'),encoding='utf8').read()
c = {k: float(re.search(r'^%s\s*=\s*([\d.]+)' % k,src,re.M)[1]) for k in ('HUB_R','ARM_APEX_R','ARM_TIP_R','ARM_GROWTH','ARM_OFFSET')}
half = lambda r: c['ARM_GROWTH']*(r-c['ARM_APEX_R'])/2
old = []
for n in range(1,31):
    a = np.radians(n*22.5+(22.5 if n > 15 else 0)+c['ARM_OFFSET']); u = np.array([np.cos(a),np.sin(a)]); v = np.array([-u[1],u[0]])
    old.append([C+(r*u+s*half(q)*v)*25.4*S for r,q,s in ((c['HUB_R']-.03,.79,-1),(.79,.79,-1),(c['ARM_TIP_R'],c['ARM_TIP_R'],-1),(c['ARM_TIP_R'],c['ARM_TIP_R'],1),(.79,.79,1),(c['HUB_R']-.03,.79,1))])
arm = json.load(open(os.path.join(H,'cell.json')))['bodies']['arm']; piv = np.array(arm['pivot']); mids = m['arm_mid_angles_deg_clockwise_from_right']; base = (256.9+267.12)/2
def new(a):
    t = np.radians(a-base); out = []
    for p in arm['prisms'][:2]:
        q = (np.array(p['loops'][0][0])-piv)*[1,-1]; out.append(C+q@np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])*S)
    return out
W = 720; x0, y0 = (C-W).astype(int); im = Image.open(os.path.join(R,'plan','sources','de2','drawings','a171-addition-carriage-driving-axes.jpg')).convert('RGB').crop((x0,y0,x0+2*W,y0+2*W))
def paint(polys, fill, line):
    o = Image.new('RGBA',im.size,(0,0,0,0)); d = ImageDraw.Draw(o)
    for p in polys: q = [tuple(z) for z in np.array(p)-[x0,y0]]; d.polygon(q,fill=fill); d.line(q+q[:1],fill=line,width=4)
    return Image.alpha_composite(im.convert('RGBA'),o).convert('RGB').resize((1000,1000),Image.LANCZOS)
A = paint(old[:15],(205,45,35,120),(170,20,15,255)); B = paint([p for a in mids for p in new(a)],(35,95,185,130),(15,60,140,255))
from shapely.geometry import Polygon; from shapely.ops import unary_union
O = unary_union([Polygon(p) for p in old[:15]]); N = unary_union([Polygon(p).buffer(0) for a in mids for p in new(a)]); print('share of the old wedges lying on metal as read now %.2f; share of the arms they cover %.2f' % (O.intersection(N).area/O.area, O.intersection(N).area/N.area))
F = Image.new('RGB',(2040,1160),(246,244,238)); F.paste(A,(10,120)); F.paste(B,(1030,120)); d = ImageDraw.Draw(F); f = lambda s: ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',s)
for x,t,s,k in ((14,'2 September 2026: the gaps, built as metal','It was marked as passing its check against the drawing',(160,25,20)),(1034,'The arms this engine uses','Bars with slanted end blocks, on the lines Babbage drew',(20,65,145))): d.text((x,14),t,fill=k,font=f(42)); d.text((x,70),s,fill=(70,70,70),font=f(28))
d.text((1030,1124),'Drawing BAB/A/171: Science Museum Group, CC BY-NC-SA 4.0',fill=(90,90,90),font=f(20)); F.save(sys.argv[1])
