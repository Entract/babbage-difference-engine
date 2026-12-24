"""A/170 left view: figure wheel cams 25A/26A and warning cams 23A/24A, overlaid. Claude's reading (t-127), before opening Codex's."""
import numpy as np, os, sys
import cam_unwrap as cu
from cam_unwrap import Image, ImageDraw, gaussian_filter, K, H
cu.X0, cu.Y0 = 1000, 1300
g = np.asarray(Image.open(os.path.join(H,'../../drawings/a170-cams-circular-motion-even-axes.jpg')).convert('L').crop((1000,1300,5600,6700)), float); cu.g = g
cu.ink = np.clip(gaussian_filter(g,25)-gaussian_filter(g,1.2), 0, None)
C, R, m, n = cu.circle(np.array([534,621])*K, 34*K, 14, range(0,360,5))
if __name__ == '__main__':
    print('shaft', C.round(1), round(R,1), 'miss', round(m,2)); r = np.arange(1150,2150,1.); A = np.arange(0,360,.1)
    U = np.stack([cu.ray(C,a,r) for a in A],1)[::-1]; im = Image.fromarray(np.uint8(255-np.clip(U*7,0,255))).convert('RGB'); d = ImageDraw.Draw(im)
    for a in range(0,360,10): d.line([(a*10,0),(a*10,12)],fill='red',width=4); d.text((a*10+6,0),str(a),fill='red',font_size=30)
    for q in range(1200,2150,100): [d.text((x,2150-q-15),str(q),fill='blue',font_size=26) for x in (2,1802)]
    im.crop((0,0,1850,1000)).save(sys.argv[1]+'/ul1.png'); im.crop((1750,0,3600,1000)).save(sys.argv[1]+'/ul2.png')
