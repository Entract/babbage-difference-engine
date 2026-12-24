"""Two independent readings of the timing: mine (timing-reading.json, timing.py) against Codex's (../codex/timing.json)."""
import json, timing
C = json.load(open('../codex/timing.json',encoding='utf-8')); M = json.load(open('timing-reading.json'))['movements']
cols = ['sector axes','sectors','figure wheel axes','figure wheels','unwarning axes','carrying levers','carry axes']
mine = sorted((w.split()[0], cols.index(' '.join(w.split()[1:]))+1, 'lift' if k == 'lift' else 'turn', a, b, v, k) for w,k,a,b,v in M)
def num(m):
    f = m.get('F') or {}; return f.get('start_u'), f.get('end_u')
cod = [(m['parity'], (m['column']-1)%8+1, m, *num(m)) for m in C['motions']]
print('=== compare', len(mine), len(cod)); used = set(); bad = 0
for p,c,k,a,b,v,kind in mine:
    best = [(abs(x[3]-(a-1))+abs(x[4]-b), i) for i,x in enumerate(cod) if i not in used and x[0]==p and x[1]==c and x[3] is not None and x[4] is not None]
    if not best: print(' only mine:', p, cols[c-1], kind, a, b, v); bad += 1; continue
    d,i = min(best); used.add(i); x = cod[i]; am = x[2].get('amount')
    if d > .01: print(f' differs by {d:.2f} units: {p} {cols[c-1]} {kind} mine {a-1}-{b} codex {x[3]}-{x[4]} {x[2]["action"][:50]}'); bad += 1
    if k == 'lift' and len(v) > 1 and v.strip('+-.0') not in str(am): print(' amount', p, cols[c-1], v, am); bad += 1
for i,x in enumerate(cod):
    if i not in used: print(' only codex:', x[0], cols[x[1]-1], x[3], x[4], x[2]['action'][:70])
print(' disagreements:', bad)
print('--- museum degrees: codex, for the shafts my engine uses')
for m in C['motions']:
    q = m.get('M') or {}; c = (m['column']-1)%8+1
    if (m['parity'],c) in (('odd',1),('odd',3),('even',5),('even',7)): print(f"  {m['parity']:5}{cols[c-1]:18} {q.get('start_deg')}-{q.get('end_deg')} {str(m.get('amount'))[:22]:22} {m['action'][:60]}")
for m in C['locks']: print('  lock', m['id'], m['parity'], json.dumps({k:{a:b for a,b in v.items() if a in ('start_deg','end_deg')} if isinstance(v,dict) else v for k,v in (m.get('M') or {}).items() if k!='px'})[:330])
