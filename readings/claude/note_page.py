"""plan/docs/de2-field-note.md -> artifacts/de2-clean/web/making.html. Only the markdown that note uses: headings, paragraphs, lists, tables, bold, italics, links"""
import re, os, html
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H,'../../../../..'); s = open(os.path.join(ROOT,'plan/docs/de2-field-note.md'),encoding='utf8').read(); s = s.split('---',2)[2].strip()
def line(t): t = html.escape(t,quote=False); t = re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t); t = re.sub(r'\*(.+?)\*',r'<i>\1</i>',t); return re.sub(r'\[(.+?)\]\((.+?)\)',lambda m: f'<a href="{m[2]}">{m[1]}</a>',t)
GAPS = '<figure><img src="img/a171-gaps.webp" alt="Two copies of Babbage’s drawing of the carry arms. On the left, red shapes fill the gaps between the arms. On the right, blue shapes cover the arms themselves"><figcaption>Left, the shapes of 2 September. Right, the arms this engine uses. Only about a quarter of the red area lies where there is metal. Sheet A/171, © The Board of Trustees of the Science Museum, CC BY-NC-SA 4.0, with our outlines added.</figcaption></figure>'
out = []
for b in re.split(r'\n\s*\n',s):
    L = b.split('\n')
    if b.startswith('# '): out.append(f'<h1>{line(b[2:])}</h1>')
    elif b.startswith('## '): out.append(f'<h2>{line(b[3:])}</h2>')
    elif b.startswith('!['): out.append(GAPS)
    elif b.startswith('- '): out.append('<ul>'+''.join(f'<li>{line(x[2:])}</li>' for x in L)+'</ul>')
    elif b.startswith('|'):
        c = [[x.strip() for x in r.strip().strip('|').split('|')] for r in L]; head = '' if not any(c[0][:1]) and len(c[0]) == 2 else ''
        out.append('<div class="scroll"><table><thead><tr>'+''.join(f'<th scope="col">{line(x)}</th>' for x in c[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{line(x)}</td>' for x in r)+'</tr>' for r in c[2:])+'</tbody></table></div>')
    else: out.append('<p'+(' class="meta"' if b.startswith('**Models') else ' class="small"' if b.startswith(('Field note','Drawings by')) else '')+'>'+'<br>'.join(line(x) for x in L)+'</p>')
CSS = 'main{max-width:46rem;margin:0 auto;padding:3.5rem 5vw 6rem}h1{font-size:clamp(2.3rem,4.6vw,3.5rem);line-height:1.05;letter-spacing:-.022em;font-weight:600;margin:1.6rem 0 1rem;text-wrap:balance}h2{font-size:1.9rem;line-height:1.15;letter-spacing:-.012em;font-weight:600;margin:3.2rem 0 .8rem}p,li{max-width:40rem}p{margin:0 0 1rem}ul{padding-left:1.2rem}li{margin:0 0 .5rem}figure{margin:2rem 0}figure img{width:100%;display:block}figcaption,.small{font-size:.9rem;color:var(--soft);margin-top:.6rem}.meta{border-block:1px solid var(--line);padding:1rem 0;font-size:.97rem;line-height:1.55}.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;margin:1rem 0 1.4rem;font-size:.97rem;line-height:1.45}th,td{text-align:left;vertical-align:top;padding:.6rem 1.4rem .6rem 0;border-bottom:1px solid var(--line)}th{font-weight:600}'
page = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><link rel="icon" href="data:,"><title>Field note: Difference Engine No. 2</title><meta name="viewport" content="width=device-width,initial-scale=1">\n<link rel="stylesheet" href="theme.css"><style>{CSS}</style></head><body><main>\n<a href="index.html">Back to the story</a>\n'+'\n'.join(out)+'\n</main></body></html>\n'
assert not re.search(r'\{[A-Za-z0-9]+\}',s), re.findall(r'\{[A-Za-z0-9]+\}',s)
open(os.path.join(ROOT,'artifacts/de2-clean/web/making.html'),'w',encoding='utf8',newline='\n').write(page); print('making.html',len(page),'characters,',len(re.sub(r'<[^>]+>',' ',''.join(out)).split()),'words')
