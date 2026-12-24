"""A/169: cams 7A/8A (locks of the odd figure wheels) and 15A/16A (lift of the even warning axes). Claude's reading (t-127), before opening Codex's."""
import numpy as np, os, sys
import cam_unwrap as cu
from cam_unwrap import Image, ImageDraw, gaussian_filter, H
Image.MAX_IMAGE_PIXELS = None; K = 11074/1800; cu.X0, cu.Y0 = 5400, 2000
g = np.asarray(Image.open(os.path.join(H,'../../drawings/a169-cams-locking-odd-figure-wheels.jpg')).convert('L').crop((5400,2000,10000,6800)), float); cu.g = g
cu.ink = np.clip(gaussian_filter(g,25)-gaussian_filter(g,1.2), 0, None)
C, R, m, n = cu.circle(np.array([1254.5,701.5])*K, 36*K, 14, range(0,360,5))
if __name__ == '__main__':
    print('shaft', C.round(1), round(R,1), 'miss', round(m,2), n); r = np.arange(1690,2010,.5); A = np.arange(0,360,.05)
    U = np.stack([cu.ray(C,a,r) for a in A],1)[::-1]; im = Image.fromarray(np.uint8(255-np.clip(U*9,0,255))).convert('RGB'); d = ImageDraw.Draw(im)
    for a in range(0,360,5): d.line([(a*20,0),(a*20,14)],fill='red',width=4); d.text((a*20+6,0),str(a),fill='red',font_size=30)
    for q in range(1700,2010,50):
        for x in range(0,7200,1800): d.text((x+2,(2010-q)*2-15),str(q),fill='blue',font_size=26)
    for i in range(4): im.crop((i*1800,0,i*1800+1850,640)).save(f'{sys.argv[1]}/k{i}.png')
    w = Image.new('RGB',(1850,1290)); w.paste(Image.open(f'{sys.argv[1]}/k0.png'),(0,0)); w.paste(Image.open(f'{sys.argv[1]}/k1.png'),(0,650)); w.save(f'{sys.argv[1]}/ka.png')
    w = Image.new('RGB',(1850,1290)); w.paste(Image.open(f'{sys.argv[1]}/k2.png'),(0,0)); w.paste(Image.open(f'{sys.argv[1]}/k3.png'),(0,650)); w.save(f'{sys.argv[1]}/kb.png')
