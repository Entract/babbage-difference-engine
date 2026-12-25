"""The pictures in the walk-around page: Babbage's sheets as the film shows them, his portrait, his photograph, two pages of his memoirs and the Science Museum's engine, each with its caption on the same card; and the panel about his life.
python -X utf8 hang.py ROOM.json WEB/vr [only portrait,babbage]      sizes come from room.mjs; writes hang-<name>.webp"""
import sys, os, json, glob; from PIL import Image, ImageDraw, ImageFont, ImageFilter; import numpy as np
Image.MAX_IMAGE_PIXELS = None; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, *['..']*7)); FILM = os.path.join(ROOT, 'artifacts/de2-clean/film'); WEB = os.path.join(ROOT, 'artifacts/de2-clean/web'); sys.path.insert(0, os.path.join(HERE, '..'))
MUSEUM = '© The Board of Trustees of the Science Museum, CC BY-NC-SA 4.0'
# in the gilt frame: the engraving of 1833, or with GILT=oil the oil painting of 1845. That painting is free, but the National Portrait Gallery claims rights in its photograph of it
OIL = os.environ.get('GILT') == 'oil'
# name: file, the part of it that is shown (left, top, right, bottom as shares), points for a metre, margin round it in metres, title, where it comes from
PICTURES = {
    'portrait': ('pictures/babbage-1860.jpg', (0, .04, 1, .90), 2200, .035, 'Charles Babbage, 1860', 'Photograph, public domain'),
    'woodcut': ('pictures/first-engine-woodcut.jpg', (0, .02, 1, .975), 2200, .035, 'The part that was finished', 'Difference Engine No. 1, woodcut of 1853. From his memoirs, 1864'),
    'refusal': ('pictures/passages-page-107.jpg', (.02, .05, .98, .95), 2600, .025, 'The answer of the government, 1852', 'From his memoirs, 1864, page 107'),
    'a163': ('ready/a163-elevation-*.jpg', (150, 150, 236, 4522, 7062, 4562, 7068, 240), 2400, 0, 'The whole engine from the front, drawn between 1846 and 1849', 'Sheet A/163. '+MUSEUM+'. Cleaned and straightened'),
    'a171': ('ready/a171-addition-carriage-driving-axes-9679663166.jpg', (.036, .085, .966, .958), 1500, 0, 'The parts that add and carry', 'Sheet A/171. '+MUSEUM+'. Cleaned, the lines made darker and thicker'),
    'a159': ('ready/a159-cams-*.jpg', (.0290, .0980, .9710, .9600), 1450, 0, 'The cams and the levers that they move, from above', 'Sheet A/159. '+MUSEUM+'. Cleaned, the lines made darker and thicker'),
    'a172': ('ready/a172-end-view-*.jpg', (.0205, .0790, .9755, .9620), 1450, 0, 'The printer, from the end of the engine', 'Sheet A/172. '+MUSEUM+'. Cleaned, the lines made darker and thicker'),
    'a176': ('ready/a176-plan-calculating-*.jpg', (.0165, .0755, .9815, .9660), 1450, 0, 'The columns of number wheels, from above', 'Sheet A/176. '+MUSEUM+'. Cleaned, the lines made darker and thicker'),
    'a178': ('ready/a178-general-notation-*.jpg', (.0215, .0800, .9735, .9685), 1450, 0, 'Which part moves which, in his own signs. August 1848', 'Sheet A/178. '+MUSEUM+'. Cleaned, the lines made darker and thicker'),
    'museum': ('pictures/museum-engine-2006.jpg', (0, 0, 1, 1), 2000, .035, 'The engine that the Science Museum built, London', 'Photograph by Marcin Wichary, 2006, CC BY 2.0'),
    'gilt-label': (None, None, 2600, 0, None, None),
    'bust-label': (None, None, 2600, 0, None, None),
    'gilt': (os.path.join(ROOT, 'plan/sources/babbage/laurence-1845.jpg') if OIL else 'pictures/babbage-1833.jpg', (0, 0, 1, 1) if OIL else (0, .135, 1, .995), 1700, 0, None, None),
    'gaps': (os.path.join(WEB, 'img/a171-gaps.webp'), (0, 0, 1, 1), 1800, .02, 'Red: the first attempt built the gaps. Blue: the arms of this model', 'On sheet A/171. '+MUSEUM+'. Shapes added') }
CARD, INK, SOFT = (233, 228, 214), (29, 36, 51), (92, 92, 90)
def font(weight, px): f = ImageFont.truetype(os.path.join(WEB, 'fonts/Besley.ttf'), px); f.set_variation_by_axes([weight]); return f
# the panel about the man. Dates after Doron Swade's article on Babbage in the Oxford Dictionary of National Biography; the last line after the Science Museum
LIFE = ['Printed tables of numbers guided ships, builders and bankers, and they were full of mistakes. In 1821, checking star tables with his friend John Herschel, Babbage cried out: “I wish to God these calculations had been executed by steam.” For the rest of his life he drew machines that would do such work.',
        'He was also a professor at Cambridge, a founder of the Astronomical Society, a student of factories, and an enemy of street musicians.']
DATES = [('1822', 'He finishes a small trial machine and shows it making x²\u00a0+\u00a0x\u00a0+\u00a041. Its first forty numbers are all primes.'), ('1823', 'The government begins to pay for a large one, Difference Engine No. 1.'), ('1833', 'Work on it stops. About a seventh has been put together, and that part runs well.'), ('1834', 'He begins the Analytical Engine, a machine to be told what to do by punched cards.'), ('1843', 'Ada Lovelace publishes her notes about it.'),
         ('1846–49', 'He draws Difference Engine No. 2, the one in this room. In 1852 he offers it to the government, without success.'), ('1864', 'He publishes his memoirs, Passages from the Life of a Philosopher.'), ('1871', 'He dies at home in London. No full engine of his was ever built in his lifetime.'), ('1991', 'The Science Museum in London finishes the calculating half of No. 2, two hundred years after his birth. The printer follows in 2002.')]
def panel(w, h, per=2100):
    W, H = round(w*per), round(h*per); out = Image.new('RGB', (W, H), (27, 41, 37)); d = ImageDraw.Draw(out); m = round(.075*per); y = round(.105*per); cream, gold, soft = (240, 232, 214), (214, 170, 92), (190, 190, 176); mm = lambda v: round(v*per/1000)
    def flow(text, x, y, px, weight, fill, wide, lead=1.42):
        f, line, words = font(weight, px), '', text.split(' ')      # a space that must not break the line is written as \u00a0
        for word in words:
            t = (line+' '+word).strip()
            if f.getlength(t) > wide: d.text((x, y), line, font=f, fill=fill, anchor='ls'); y += round(px*lead); line = word
            else: line = t
        d.text((x, y), line, font=f, fill=fill, anchor='ls'); return y+round(px*lead)
    y += mm(24); d.text((m, y), 'Charles Babbage', font=font(560, mm(92)), fill=cream, anchor='ls'); y += mm(54); d.text((m, y), 'London, 26 December 1791 to 18 October 1871', font=font(400, mm(30)), fill=gold, anchor='ls'); y += mm(68)
    for t in LIFE: y = flow(t, m, y, mm(29), 400, cream, W-2*m)+mm(14)
    y += mm(6); d.rectangle((m, y-mm(26), W-m, y-mm(25)), fill=(92, 108, 98)); y += mm(24); x = m+mm(166)
    for year, t in DATES: d.text((m, y), year, font=font(520, mm(29)), fill=gold, anchor='ls'); y = flow(t, x, y, mm(27), 400, cream, W-m-x, 1.36)+mm(13)
    d.text((m, H-mm(44)), 'Dates after the Oxford Dictionary of National Biography and the Science Museum', font=font(400, mm(15)), fill=soft, anchor='ls'); print('the text ends', round(1000*(y/per)), 'mm down, the panel has', round(1000*h)); return out
# his lines are thin and pale. From where one stands in a room they would hardly be seen: they get up to one point wider on each side, and what is darker than the paper round it gets darker still. The paper stays as it is
def ink(a, power=2.6, wider=.5):
    a = Image.blend(a, a.filter(ImageFilter.MinFilter(3)), wider); small = a.resize((max(1, a.width//6), max(1, a.height//6)), Image.BOX).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(7)); paper = np.asarray(small.resize(a.size, Image.BICUBIC), np.float32)+1; v = np.asarray(a, np.float32)+1; k = np.clip(v/paper, 0, 1).min(2, keepdims=True); return Image.fromarray(np.clip(v*k**(power-1)-1, 0, 255).astype(np.uint8))
def make(id, w, h):
    if id == 'babbage': return panel(w, h)
    if id in ('gilt-label', 'bust-label'):
        per = PICTURES[id][2]; out = Image.new('RGB', (round(w*per), round(h*per)), CARD); d = ImageDraw.Draw(out); x = round(.013*per)
        for weight, px, text, y, colour in (((520, .0165, 'Bust of Charles Babbage, 2026', .026, INK), (400, .0119, 'Modelled for this room by Claude Opus 5.6. The face', .053, INK), (400, .0119, 'follows a photograph of 1860. The profile, the back', .072, INK), (400, .0119, 'of the head and the shoulders are guessed.', .091, INK)) if id == 'bust-label' else ((520, .0195, 'Charles Babbage, 1845', .030, INK), (400, .0142, 'Samuel Laurence (1812–1884), oil on canvas', .059, INK), (400, .0142, 'National Portrait Gallery, London', .081, SOFT)) if OIL else ((520, .0195, 'Charles Babbage, 1833', .030, INK), (400, .0142, 'Engraved by Roffe after a family painting', .059, INK), (400, .0142, 'Wellcome Collection, CC BY 4.0', .081, SOFT))): d.text((x, round(y*per)), text, font=font(weight, round(px*per)), fill=colour, anchor='lm')
        return out
    src, part, per, edge, title, credit = PICTURES[id]; f = src if os.path.isabs(src) else sorted(glob.glob(os.path.join(FILM, src)))[0]; a = Image.open(f).convert('RGB'); W, H = round(w*per), round(h*per); a = a.crop([round(v*s) for v, s in zip(part, (*a.size, *a.size))]) if len(part) == 4 else a.transform((6900, 4350), Image.QUAD, part, Image.BICUBIC)      # four corners: the sheet was photographed a little askew
    if id == 'gilt' and not OIL:      # a print has a broad edge of cream card round it
        k = min((W-2*round(.055*per))/a.width, (H-2*round(.055*per))/a.height); b = a.resize((round(a.width*k), round(a.height*k)), Image.LANCZOS); out = Image.new('RGB', (W, H), (226, 219, 203)); x, y = (W-b.width)//2, (H-b.height)//2; ImageDraw.Draw(out).rectangle((x-3, y-3, x+b.width+2, y+b.height+2), fill=(150, 142, 126)); out.paste(b, (x, y)); return out
    if not title: return a.resize((W, H), Image.LANCZOS)
    strip = round((.088 if id == 'a163' else .079)*per); e = round(edge*per); room = (W-2*e, H-strip-e); k = min(room[0]/a.width, room[1]/a.height) if edge else max(room[0]/a.width, room[1]/a.height); b = a.resize((round(a.width*k), round(a.height*k)), Image.LANCZOS); out = Image.new('RGB', (W, H), CARD)
    if id[0] == 'a' and id != 'a163': b = ink(b, 2.3, .2) if id == 'a159' else ink(b)      # the paper of A/159 has many stains, and they would grow too
    if not edge: x, y = (b.width-room[0])//2, (b.height-room[1])//2; b = b.crop((x, y, x+room[0], y+room[1]))
    x0 = (W-b.width)//2; y0 = e+(room[1]-b.height)//2 if edge else 0; out.paste(b, (x0, y0)); d = ImageDraw.Draw(out); left = max(round(.022*per), x0); big, low = round(.0215*per), round(.0135*per); room_w = W-left-round(.015*per)
    for weight, px, text, y, colour in ((520, big, title, .025, INK), (400, low, credit, .055, SOFT)):
        while font(weight, px).getlength(text) > room_w: px -= 1
        d.text((left, H-strip+round(y*per)+(round(.004*per) if not edge else 0)), text, font=font(weight, px), fill=colour, anchor='lm')
    return out
if __name__ == '__main__':
    room, out = json.load(open(sys.argv[1], encoding='utf8')), sys.argv[2]; only = sys.argv[3].split(',') if len(sys.argv) > 3 else None
    for q in room['pictures']:
        if only and q['id'] not in only: continue
        w, h = (sum(v*v for v in q[k])**.5 for k in 'uv'); a = make(q['id'], w, h); f = os.path.join(out, f"hang-{q['id']}.webp"); a.save(f, 'WEBP', quality=82, method=6); print(q['id'], a.size, os.path.getsize(f)//1000, 'kB')
