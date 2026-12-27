"""Babbage's General Plan of 6 August 1840 as a drawing in chalk, for the floor of the walk-around page, at the size that the engine was to have.
Source: the lithograph Plan 25 in the Computer History Museum, photographed by ArnoldReinhold (Wikimedia Commons, CC BY 4.0). The photograph is straightened by the corners of the paper and scaled by the plan's own scale of three feet.
Its black lines become white chalk and its red lines red chalk. Nothing is drawn by hand; what is too faint to tell from the paper is left out.
python -X utf8 next_plan.py PHOTO.jpg OUT.webp OUT.json [PREVIEW.png]"""
import os, sys, json, numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
CORNERS = np.array([(77, 23), (2918, 88), (2960, 1919), (60, 1993)], float)      # of the paper in the photograph, from the upper left round to the lower left
TICKS = np.array([(1149, 1582), (1388, 1576), (1624, 1572), (1858, 1567)], float)      # the plan's own scale: 0, 1, 2 and 3 feet
WIDE = 2304                                                    # points across the finished picture
def homography(src, dst):
    A = []
    for (x, y), (u, v) in zip(src, dst): A += [[x, y, 1, 0, 0, 0, -u*x, -u*y, -u], [0, 0, 0, x, y, 1, -v*x, -v*y, -v]]
    return np.linalg.svd(np.array(A))[2][-1].reshape(3, 3)
def through(H, p): q = np.c_[p, np.ones(len(p))] @ H.T; return q[:, :2]/q[:, 2:]
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)/255
side = np.linalg.norm(np.roll(CORNERS, -1, 0)-CORNERS, axis=1); aspect = (side[1]+side[3])/(side[0]+side[2])
UNIT = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], float); there = homography(CORNERS, UNIT); t = through(there, TICKS); wide = 3*.3048/((t[-1, 0]-t[0, 0])); high = wide*aspect
print(f'the sheet would be {wide:.3f} x {high:.3f} m; its feet measure', (np.diff(t[:, 0])*wide/.3048).round(3))
# ---- the picture is taken in steps of half a point and made smaller afterwards
back = homography(UNIT, CORNERS); S = WIDE*2; T = round(S*aspect); X, Y = np.meshgrid((np.arange(S)+.5)/S, (np.arange(T)+.5)/T); p = through(back, np.c_[X.ravel(), Y.ravel()])
flat = np.stack([nd.map_coordinates(im[..., c], [p[:, 1]-.5, p[:, 0]-.5], order=1, mode='nearest').reshape(T, S) for c in range(3)], -1)
paper = np.stack([nd.zoom(nd.percentile_filter(flat[::16, ::16, c], 82, 15), 16, order=1)[:T, :S] for c in range(3)], -1); paper = np.stack([np.pad(paper[..., c], ((0, T-paper.shape[0]), (0, S-paper.shape[1])), 'edge') for c in range(3)], -1)
r = np.clip(flat/np.maximum(paper, .05), 0, 1.2); L = r @ np.array([.3, .5, .2]); red = r[..., 0]-(r[..., 1]+r[..., 2])/2
# ---- ink: what is darker than the paper round it, on lines no wider than 14 mm, and up to 36 mm where it is really dark
S0 = lambda a, k: a-nd.grey_opening(a, size=(k, k)); D = nd.gaussian_filter(1-np.clip(L, 0, 1), .8); ink = np.maximum(S0(D, 17), np.where(D > .42, S0(D, 45), 0)); warm = S0(nd.gaussian_filter(red, 1.), 17)
lab, n = nd.label(ink > .085, structure=np.ones((3, 3))); ids = np.arange(n+1); most = nd.maximum(ink, lab, ids); size = np.array([0]+[max(o[0].stop-o[0].start, o[1].stop-o[1].start) for o in nd.find_objects(lab)]); area = np.bincount(lab.ravel(), minlength=n+1); hue = nd.mean(warm, lab, ids)/np.maximum(nd.mean(ink, lab, ids), 1e-3)
long = (most > .16) & (size >= 26) & (area >= 60); dash = (most > .10) & (size >= 6) & (size < 40) & (area >= 14) & (hue > .115); long[0] = dash[0] = False      # lines and letters; and the short strokes of the dotted outlines, which are red
cy, cx = np.r_[[(0, 0)], np.array(nd.center_of_mass(np.ones_like(lab), lab, ids[1:]))].T; dots = np.c_[cx, cy][dash]
row = cKDTree(dots).query(dots, k=3)[0][:, 2] if len(dots) > 2 else np.zeros(0); good = np.zeros(n+1, bool); good[np.flatnonzero(dash)[row < 58]] = True      # a dash has at least two others close by
keep = long | good; mask = nd.binary_dilation(keep[lab], iterations=1); print(n, 'spots of ink,', long.sum(), 'lines and letters and', good.sum(), 'dashes kept')
w = nd.gaussian_filter(warm*mask, 4)/np.maximum(nd.gaussian_filter(ink*mask, 4), 1e-3); isred = np.clip((w-.105)/.05, 0, 1)
a = np.clip((ink-.17)/.20, 0, 1)*(1-isred)+np.clip((ink-.06)/.10, 0, 1)*isred; a = np.maximum(a*mask, .8*isred*nd.grey_dilation(a*mask, footprint=nd.generate_binary_structure(2, 1)))      # black ink ends where it is half as dark as in its middle; the red circles are finer and get one point more
# ---- cut to what is drawn, half as many points, white chalk above and red chalk below in one grey picture
X0, X1, Y0, Y1 = [float(v) for v in (.140, 1.0, .078, .918)]; x0, x1, y0, y1 = (int(round(v)) for v in (X0*S, X1*S, Y0*T, Y1*T)); w2, h2 = WIDE, round(WIDE*(y1-y0)/(x1-x0))
half = [np.asarray(Image.fromarray(np.uint8(np.clip(q[y0:y1, x0:x1], 0, 1)*255)).resize((w2, h2), Image.LANCZOS)) for q in (a*(1-isred), a*isred)]; Image.fromarray(np.vstack(half)).save(sys.argv[2], quality=82, method=6)
info = {'wide': round(float(wide), 4), 'high': round(float(high), 4), 'cut': [round(float(v), 4) for v in (X0*wide, Y0*high, (X1-X0)*wide, (Y1-Y0)*high)], 'size': [w2, h2]}; json.dump(info, open(sys.argv[3], 'w')); print(info, os.path.getsize(sys.argv[2])//1000, 'kB')
if len(sys.argv) > 4: Image.fromarray(np.uint8(np.clip(np.array([.20, .115, .06])+half[0][..., None]/255*np.array([.66, .70, .70])+half[1][..., None]/255*np.array([.56, .20, .13]), 0, 1)*255)).save(sys.argv[4])
