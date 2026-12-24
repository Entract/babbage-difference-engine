"""A/168: cams that lift the sector and figure wheel axes. Claude's reading (t-127), before opening Codex's."""
import numpy as np, os, sys
import cam_unwrap as cu
from cam_unwrap import Image, ImageDraw, gaussian_filter, H
Image.MAX_IMAGE_PIXELS = None; K = 12018/1800; cu.X0, cu.Y0 = 400, 1700
g = np.asarray(Image.open(os.path.join(H,'../../drawings/a168-cams-vertical-motion-calculating-axes.jpg')).convert('L').crop((400,1700,6000,6500)), float); cu.g = g
cu.ink = np.clip(gaussian_filter(g,25)-gaussian_filter(g,1.2), 0, None)
C, R, m, n = cu.circle(np.array([504,631])*K, 33*K, 14, range(0,360,5))
if __name__ == '__main__':
    print('shaft', C.round(1), round(R,1), 'miss', round(m,2), n); r = np.arange(1480,2010,1.); A = np.arange(0,360,.05)
    U = np.stack([cu.ray(C,a,r) for a in A],1)[::-1]; im = Image.fromarray(np.uint8(255-np.clip(U*9,0,255))).convert('RGB'); d = ImageDraw.Draw(im)
    for a in range(0,360,5): d.line([(a*20,0),(a*20,14)],fill='red',width=4); d.text((a*20+6,0),str(a),fill='red',font_size=30)
    for q in range(1500,2010,50):
        for x in range(0,7200,1800): d.text((x+2,(2010-q)-15),str(q),fill='blue',font_size=26)
    for i in range(4): im.crop((i*1800,0,i*1800+1850,530)).save(f'{sys.argv[1]}/v{i}.png')
    w = Image.new('RGB',(1850,1070)); w.paste(Image.open(f'{sys.argv[1]}/v0.png'),(0,0)); w.paste(Image.open(f'{sys.argv[1]}/v1.png'),(0,540)); w.save(f'{sys.argv[1]}/va.png')
    w = Image.new('RGB',(1850,1070)); w.paste(Image.open(f'{sys.argv[1]}/v2.png'),(0,0)); w.paste(Image.open(f'{sys.argv[1]}/v3.png'),(0,540)); w.save(f'{sys.argv[1]}/vb.png')
