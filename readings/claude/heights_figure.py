"""Side view, to scale in height only: carry parts with the warning axis raised and lowered."""
import json, os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); g = json.load(open(os.path.join(H,'heights.json')))['parts_px']; IN = 25.4*11.592
im = Image.new('RGB', (1400, 900), 'white'); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype('arial.ttf', s)
Y = lambda y: (y-1660)*1.45+130
def box(x, w, k, c, dy=0, s=None, col='white'):
    a, b = g[k]; d.rectangle((x, Y(a+dy), x+w, Y(b+dy)), fill=c, outline='#333', width=2)
    if s: d.text((x+8, (Y(a+dy)+Y(b+dy))/2-11), s, font=F(20), fill=col)
O, R, B, D, G = '#d98c1e', '#c83c3c', '#6fa8dc', '#1f4e96', '#9a9a9a'
for i, (t, dy) in enumerate((('RAISED: number being added', 0), ('LOWERED 0.34 in: carrying', .34*IN))):
    x = 30+i*700; d.text((x, 30), t, font=F(32), fill='black')
    box(x, 150, 'left teeth', G, s='upper wheel'); box(x, 100, 'lower wheel barrel top to its teeth', G); d.text((x+6, Y(2010)), 'lower\nwheel', font=F(20), fill='white')
    d.rectangle((x+225, Y(g['lever limb'][0]+dy), x+263, Y(g['claw'][1]+dy)), fill=O)
    box(x+112, 130, 'horn', O, dy, 'horn'); box(x+86, 150, 'claw', R, dy, 'claw'); box(x+225, 290, 'lever limb', O, dy, 'carry lever'); box(x+455, 60, 'lever pad', O, dy)
    box(x+500, 90, 'arm pad', D, 0, 'block'); box(x+530, 110, 'arm shank', B, 0, 'carry arm')
d.line((690, 20, 690, 800), fill='#bbb', width=2)
d.text((30, 815), 'Heights measured from Babbage\'s drawing. Sideways positions are only a sketch.', font=F(24), fill='black')
d.text((30, 850), 'Raised: horn and block clear. Lowered: horn reaches the upper wheel, block can push the lever.', font=F(24), fill='black')
im.save(os.path.join(H, 'heights-raised-lowered.png'))
