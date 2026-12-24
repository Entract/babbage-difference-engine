"""The parts register: every part named in Swade's published description (436), set against what is in our model.
Run parts_list.mjs first (artifacts/de2-clean/web), then: python -X utf8 parts_map.py PARTS_SWADE.json MODEL_PARTS.json
Writes plan/docs/de2-parts-register.md and artifacts/de2-clean/web/parts.json (the page parts.html).
S: modelled | s: modelled, but simplified (the note says how) | x: Babbage draws it and we do not have it | m: added by the museum, and taken over by us | l: added by the museum, left out on purpose | ?: the book does not say who drew it, and we do not have it
Each line: id status | our name for it | note"""
import json, sys, os, collections
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H,'../../../../..')
MAP = '''
1 S|Arm of the crank|
2 S|Cam 1A to Cam 28A|
3 S|Long shaft to the printer, 4C|
4 S|Receiving wheel|248 of them, one for each figure
5 ?||The pointer over each wheel. We read the wheels by their angle
6 S|Printer cam 2A2 to 2A16|
7 S|Bevel wheel under the cams; Bevel wheel of the long shaft|The number of teeth is ours
8 S|Tray for the large type|
9 S|Tray for the small type|
10 S|Carriage for the columns; Slides for the lines|Two carriages, as the museum built it
11 s|Weight that moves the columns|One weight, not ten separate ones
12 s|Weight that moves the lines|One weight, not ten separate ones
13 l||
14 S|Trough of the stop weight|
15 l||
16 S|Line pattern wheel; Spare pattern wheel|
17 S|Column pattern wheel|
18 S|Lever shaft|
19 S|Carry shaft|
20 S|Left drive arms|
21 S|Sector|
22 S|Shafts in the wheels’ collars|
23 S|Shafts in the sectors’ collars|
24 S|Guide post|Its height is ours
25 S|Zero stop|
26 x||
27 x||
28 ?||
29 S|Restoring arms|
30 S|Sector stop|Its height is ours
31 S|Left lock|Height and travel are ours
32 ?||The lock moves between its two drawn places. The guide itself is not modelled
33 S|Toothed segments on the shafts|
34 S|Carry lever|210 of them
35 S|Latch|210 of them
36 s|Latch|The spring is a rule in the program, not a solid
37 S|Latch support|
38 S|Reset stops|
39 S|Carry arm|210 of them
40 ?||
41 ?||
42 ?||
43 S|Table frame|
44 s|Leg of the table; Plinth|He shows them from the front only. Their depth is ours
45 S|Sideways rack|
46 S|Spindle|
47 S|Tall rack; Teeth of a tall rack|
48 S|Print wheel|
49 S|Stereotype rack, wide end; narrow end; Middle|
50 S|Small punch wheel|
51 S|Large punch wheel|
52 S|Results sector|
53 S|Spindle’s pinion|
54 S|Spindle’s pinion|
55 S|Bar of the first lock, 5L|
56 S|Stop of the results sectors|
57 S|Angle crank of the first lock; Upper crank|The upper crank is the museum’s
58 S|Pin of an angle crank|
59 S|Post of the first lock’s crank; Bracket of the upper crank|
60 S|Upright link of the first lock|
61 S|Printer cams 2A2 and 2A3|
62 S|Rocker of the first lock|
63 l||
64 l||
65 S|Cheek of the tall racks; Foot of the cheeks|
66 S|Guide bar of the tall racks|
67 S|Shaft of the print wheels|
68 S|Lock of the print wheels|
69 s|Spindle|Shorter than his long bosses
70 S|Claw of the large punches; Claw of the small punches|
71 l||
72 l||
73 l||
74 l||
75 S|Outer bearing of the spindles|
76 S|Bearing block of two spindles|
77 l||
78 S|Ink pot roller|
79 S|Drum of blank paper|
80 S|Roller bar of the paper|
81 s|Ink bath|The plate that wipes the roller is part of the bath
82 S|Cheek of the ink bath|After the museum
83 S|Cover of the ink bath|After the museum
84 S|Transfer roller|
85 S|Spreader roller|
86 S|Ink roller|
87 S|Arms of the ink roller|
88 S|Shaft of the ink arms|
89 S|Printer frame, side|
90 S|Crank of the ink arms|
91 S|Rod of the ink roller|
92 S|Pawl on the paper’s arm|
93 S|Fixed pawl of the paper|
94 S|Lever of the ink roller|
95 S|The printer’s cam shaft|
96 m|Eccentric for the ink pot|His sheets show no drive for these rollers
97 m|Rod of the ink pot|
98 m|Pawl of the ink pot|
99 m|Ratchet of the ink pot|Forty teeth, ours
100 l||
101 m|Lever of the ink pot|Without the sliding pivot
102 l||
103 l||
104 l||
105 l||
106 l||
107 l||
108 l||
109 l||
110 l||
111 l||
112 S|Arms of the paper; Shaft of the paper’s arms|
113 ?||
114 S|Printer cam 2A16|
115 s|Barrel of the ink spring; Plunger|The spring itself is out of sight and not modelled
116 l||
117 l||
118 l||
119 l||
120 S|Take-up drum|
121 S|Shaft of the paper’s arms|
122 S|Arms of the paper|
123 S|The heart cam, 2A4|
124 S|Roller on the heart cam; Bell crank of the paper|
125 S|Shaft of the paper’s bell crank|
126 s|Rod of the paper|He bent its lower end round a punch bar. Ours is straight
127 S|Lever of the paper’s arms|
128 S|Weight of the paper’s arms|
129 S|Stop of the paper’s arms|
130 S|Sleeve of the ratchet|
131 S|Ratchet of the paper|
132 S|Gear of the ratchet|
133 S|Gear of the paper’s drum|
134 x||The card says it is there, but the spring is not a solid
135 x||
136 S|Bracket of the fixed pawl|
137 x||
138 S|Release cam of the paper’s pawl|
139 x||
140 l||
141 l||
142 l||
143 l||
144 l||
145 l||
146 l||
147 l||
148 l||
149 l||
150 S|Lock of the tall racks|
151 S|Slide of the large claws; of the small claws|
152 S|Lever of the large claws; of the small claws|
153 S|Shaft of the small claws’ lever|
154 S|Printer cams 2A11 and 2A12|
155 S|Lever of the small claws|
156 S|Printer cams 2A13 and 2A14|
157 S|Lever of the large claws|
158 S|Printer cam 2A6|
159 S|Shoe of the tall racks’ lock|
160 l||
161 l||
162 S|Shaft of the tall racks’ lock|
163 l||
164 l||
165 S|Shaft of the small punches’ levers|
166 s|Stop of the tall racks’ lock|One stop, in our shape
167 S|Printer cam 2A5|
168 S|Printer cams 2A7 and 2A8|
169 S|Printer cams 2A9 and 2A10|
170 S|Gear of the printer’s cam shaft|Its fifty teeth are ours
171 S|Wheel between|
172 S|Lever of the print wheels’ lock|
173 S|Shaft of the print wheels’ lock|
174 S|Lever of the small punches|
175 S|Lever of the small punches; Second fork|
176 S|Carriage of the small punches|
177 S|Guide of the large punches’ carriage; of the small|
178 S|Lever of the large punches|
179 S|Lever of the large punches; Second fork|
180 S|Stud of the ink lever|
181 S|Frame of the stereotype racks|
182 s|Cross bars of the stereotype racks|
183 S|Base rail|
184 S|Stop weight|
185 S|Trough of the stop weight|
186 S|Wire to the crank|
187 S|Pulley of the wire|
188 l||
189 S|Table slides; Slides for the lines|
190 S|Rack of the large tray|
191 S|Wheel under the large tray|
192 S|Rack of the small tray|
193 S|Wheel under the small tray|
194 S|Shaft that moves the trays|
195 x||
196 x||The wheels slide along the shaft and turn with it, but no key is modelled
197 ?||
198 l||
199 l||
200 l||
201 S|Rack for the columns|
202 S|Wheel for the columns|
203 S|Column shaft|
204 S|Lower bar|
205 S|Upper bar|
206 x||
207 x||
208 S|Peg that lets a line go|
209 S|Lever of the bars|
210 S|Shaft of the lever|
211 S|Lever of the bars|
212 S|Cam that pushes the bars; Cam that brings them back|
213 S|Line rocker|
214 S|Catch for the lines|
215 s|Catch for the lines|One piece with the catch
216 x||
217 S|Shaft of the catches|
218 S|Shaft of the line pattern wheels|
219 S|Shaft of the column pattern wheels|
220 S|Cord of a weight|
221 S|Pulley of the weights|Raised, as the museum did
222 S|Pulley of the weights|Raised, as the museum did
223 S|Wheel on the line shaft|The number of teeth is ours
224 S|Wheel that moves the trays|The number of teeth is ours
225 S|Plate of the control|
226 S|Column rocker|
227 S|Stop for the rocker’s foot|
228 S|Catch for the columns|
229 x||
230 m|Second catch for the lines|Our own outline
231 l||
232 m|Peg that lets a line go|One peg does both
233 ?||
234 x||
235 s|Catch for the columns|One piece with the catch
236 m|Second catch for the columns|Our own outline
237 m|Peg that lets a column go|One peg does both
238 l||
239 S|Shaft of the catches|
240 S|Arm for the end of a page|
241 S|Winding clutch|
242 S|Bevel wheel of the column shaft; of the column pattern wheels|
243 S|Winding clutch|
244 S|Peg that lets a column go|
245 x||
246 S|Wheel of the winding clutch|The number of teeth is ours
247 S|Winding wheel|The number of teeth is ours
248 x||
249 x||
250 S|Shaft of the winding wheel|
251 S|Clutch lever|
252 S|Pin of the clutch lever|
253 S|Arm for the last column|
254 S|Upper bar|The wedge is part of the bar
255 l||
256 l||
257 l||
258 l||
259 S|Cord of the stop weight|
260 S|Stop pulley|
261 S|Lozenge|
262 ?||
263 S|Stop pulley|Its two arms
264 S|Line trip; Column trip|
265 S|Shaft of the trips|
266 l||
267 S|Column winding wheel|
268 l||
269 S|Drum of the weight|
270 l||
271 m|Pulley of the weights|In our own shape
272 m|Guide of the stop weight’s cord|In our own shape
273 l||
274 l||
275 l||
276 l||
277 l||
278 m|Arms for the weights|In our own shape
279 S|Shaft of the stop pulley|
280 l||
281 l||
282 l||
283 l||
284 l||
285 l||
286 l||
287 l||
288 l||
289 S|Bearing of the long shaft|
290 l||
291 l||
292 l||
293 x||
294 l||
295 l||
296 l||
297 l||
298 S|Crank and main bevel wheels|The number of teeth is ours
299 S|Crank and main bevel wheels|The number of teeth is ours
300 S|The cam shaft|
301 S|Cams 17A and 18A|We call them by the pair they work in
302 S|Cams 19A and 20A|
303 S|Cams 21A and 22A|
304 S|Cams 23A and 24A|
305 S|Cams 25A and 26A|
306 S|Cams 27A and 28A|
307 ?||
308 S|Crank bearing|
309 S|Ratchet wheel|
310 S|Case of the ratchet|
311 S|Bolt of the clutch|
312 S|Lever of the clutch|
313 l||
314 l||
315 S|Carry wheel, 7N|
316 S|Long shaft of the bevel wheels|
317 S|Shaft of the crank|The sleeve on it
318 S|Carry shafts’ bevel wheels|The number of teeth is ours
319 S|Carry wheel, 7N|The bar with two noses on it
320 S|The six sliding bars, 7G, 10C, 12A, 13A, 4D, 5D|
321 S|Rocker of the right wheels’ shaft; of the left|
322 S|The four uprights|
323 S|Arm of the crank|The wooden grip
324 ?||
325 S|Pawl|
326 S|Leaf spring of the pawl|
327 S|Arm of the crank|The rod in the grip
328 S|Cover of the ratchet|
329 S|Screw of the cover|
330 l||
331 l||
332 l||
333 l||
334 S|Arm of the crank|
335 S|Cam stack, upper plate|The hole in the plate
336 S|Thrust collar of the cam shaft|
337 S|Oil bath of the cam shaft|
338 S|Cam stack, upper plate|
339 S|Cam stack, lower plate|
340 S|Cam stack, lower plate; Foot of the cam shaft|
341 l||
342 S|Shaft of the crank|
343 S|Screws of the bolt|
344 S|Body of the clutch|
345 S|Key of the ratchet wheel|
346 l||
347 l||
348 S|Follower’s spindle|
349 S|Link to the drive arms, restoring arms and lever resets|
350 S|Racks of the drive arms, restoring arms and lever resets|
351 S|Racks of the drive arms, restoring arms and lever resets|
352 S|Carry pinion, 2F|
353 S|Register disc, 2D|Found missing on 24 December and added
354 S|Rack guides|
355 S|Followers of cams 17A to 28A|
356 S|Followers of cams 17A to 28A|
357 S|Followers of cams 17A to 28A|
358 S|Followers of cams 17A to 28A; Roller’s pin|
359 x||His drawing has them. The seventh difference never receives a carry, so they would do nothing. The museum left them out too
360 S|Carry pinion, 2F|The nose on it
361 S|Detent roller, 6J|Found missing on 24 December and added
362 s|Spring case of the detent, 3S|Found missing on 24 December and added. The spring inside is not modelled
363 S|Detent arm, 4G|Found missing on 24 December and added
364 x||
365 l||
366 x||
367 x||
368 S|Bar of the sectors, 23E; Bar of the third column’s sectors, 24E|
369 S|Cams 1A and 2A|Cut by us to his follower and his times; one short piece is his
370 S|Cams 3A and 4A|
371 S|Cams 5A and 6A|Cut by us to his follower and his times; one short piece is his
372 S|Cams 7A and 8A|Eased by us: as drawn the longest carry fails
373 S|Cams 9A and 10A|Relieved by us: as drawn both push at once
374 S|Cams 11A and 12A|His 9A and 10A, turned half way round
375 S|Cams 13A and 14A|
376 S|Cams 15A and 16A|
377 S|Cam stack, middle plate|
378 S|Follower of cams 1A and 2A|
379 S|Follower of cams 3A and 4A|
380 S|Followers of cams 5A to 8A|
381 S|Follower of cams 9A and 10A|
382 S|Follower of cams 11A and 12A|
383 S|Follower of cams 13A and 14A|
384 S|Follower of cams 15A and 16A|
385 S|Follower’s spindle|
386 S|Arms of cams 1A to 16A|
387 S|Followers of cams 9A to 12A; Roller’s pin|
388 S|The sliding bars|
389 S|Rocker of the sectors; of the third column’s sectors|
390 S|Rocker of the carry levers’ shaft; of the third column’s|Its lower end is hidden on his sheet; the length is ours
391 S|Bell crank of the left locks; of the right locks|
392 S|Collars of the sectors, the wheels’ shafts and the levers’ shafts|
393 ?||
394 S|Rocker axle|
395 S|Foot plate|
396 s|Pins of the locks’ bell cranks|
397 S|Link of the left locks, 4X; of the right locks|
398 S|Lifting handles 5E5 and 5E6|
399 S|Rocker axle|
400 l||
401 S|Release lever|
402 S|Lower tray|
403 S|Release lever|
404 S|Spring of the release lever, 3W|
405 S|Bracket of the release lever, 2G|
406 S|Followers of cams 9A to 12A|
407 S|Bar bracket; Bar support|
408 l||
409 l||
410 S|Spring of the first difference’s column|He draws one. The museum fitted one to every column
411 l||
412 l||
413 l||
414 l||
415 l||
416 l||
417 l||
418 l||
419 ?||
420 l||
421 S|Upper tray|
422 S|Upper tray; Lower tray|
423 S|Upper tray; Lower tray|
424 S|Stand of the long shaft; Bearing of the long shaft|
425 S|Cam stack pillar|
426 S|Upper bearing plate; Lower bearing plate|
427 l||
428 l||
429 l||
430 l||
431 s|Bracket of the pulley|
432 ?||
433 x||
434 l||
435 l||
436 l||
'''
WORD = {'S':'modelled','s':'simplified','x':'missing','m':'museum’s, taken over','l':'museum’s, left out','?':'not modelled, origin unclear'}
# How each group was read and what has tried it. True for the group as a whole; the notes say where a part is ours
TWICE = 'Traced twice, by two readers who did not see each other’s work (Claude Opus 5.6, and Astra 6.3 in Codex)'; ONCE = 'Traced once'
GROUPS = {
 'adding': ('The adding wheels',TWICE,'Run by contact. A second program that only knows solids agrees, on up to four columns of three wheels. Collision test'),
 'sectors': ('The sectors',TWICE,'Run by contact. Second program. Collision test'),
 'carrying': ('The carry',TWICE,'Run by contact. Second program. Collision test'),
 'locks': ('The locks','The wheels’ locks were traced twice, the printer’s once','Run by contact. Collision test'),
 'cams and followers': ('Cams and followers','Most were traced twice. Where he drew only one of a pair, or a fragment, the card on the part says what we did','Swings found by contact, then sums run on them. Collision test'),
 'links, bars and cranks': ('Links, bars and cranks','Traced once. The joints were read a second time by a reader who had not seen the first','Rigid lengths. Every joint is tested through a whole turn. Collision test'),
 'racks and gears': ('Racks and gears',ONCE+'. Most tooth counts are ours, because he draws no teeth','Joint test. Collision test'),
 'crank and clutch': ('Crank and clutch',ONCE,'Clutch and ratchet run by contact. Seven broken versions must fail'),
 'setting up': ('Setting the wheels',ONCE,'Lever and handles tested, with three broken versions that must fail'),
 'framing and supports': ('Frame',ONCE,'Collision test against every moving part. Every part must touch a neighbour'),
 'results to printer': ('From the wheels to the type',ONCE,'Run on rolling ratios and the play in the teeth, with broken versions that must fail'),
 'printing and inking': ('Type and ink',ONCE,'Movements found by contact beforehand. Collision test'),
 'paper': ('Paper',ONCE,'Movements found by contact beforehand. Collision test'),
 'punches': ('Punches',ONCE,'Movements found by contact beforehand. Collision test'),
 'plaster trays': ('Plaster trays',ONCE,'Steps run partly by contact. Four broken versions must fail'),
 'stop mechanism': ('The automatic stop',ONCE,'Run with the trays and the clutch'),
}
SHORT = {'Babbage':'Babbage','Babbage, changed':'Babbage, changed by the museum','museum':'added by the museum','unclear':'the book does not say'}
def main(book, model):
    B = json.load(open(book,encoding='utf8')); B = B if isinstance(B,list) else B['parts']; M = json.load(open(model,encoding='utf8')); rows = {}
    for line in MAP.strip().splitlines():
        head, name, note = line.split('|',2); i, st = head.split(); rows[int(i)] = (st,name,note)
    assert sorted(rows) == [b['id'] for b in B], set(b['id'] for b in B)^set(rows)
    out = [dict(id=b['id'],group=b['group'],book=b['name'],marks=[m for m in b.get('marks') or []][:4],sheets=b.get('sheets') or [],origin=b['origin'],pages=b.get('pages'),does=b.get('does') or '',status=rows[b['id']][0],ours=rows[b['id']][1],note=rows[b['id']][2]) for b in B]
    C = collections.Counter(o['status'] for o in out); by = collections.Counter((o['origin'],o['status']) for o in out)
    return out, M, C, by
def write(out, M):
    n = lambda st, own=True: sum(o['status'] in st for o in out if (o['origin'] != 'museum') == own); own = [o for o in out if o['origin'] != 'museum']; mus = [o for o in out if o['origin'] == 'museum']; solids = sum(m['solids'] for m in M); tris = sum(m['tris']*1 for m in M)
    num = dict(book=len(out),own=len(own),museum=len(mus),modelled=n('S'),simple=n('s'),missing=n('x'),unclear=n('?'),taken=n('m',False),left=n('l',False),names=len(M),solids=solids)
    assert num['modelled']+num['simple']+num['missing']+num['unclear'] == num['own'] and num['taken']+num['left'] == num['museum'], num
    G = {k: dict(name=v[0],read=v[1],tested=v[2]) for k, v in GROUPS.items()}; assert set(o['group'] for o in out) == set(G), set(o['group'] for o in out)^set(G)
    rows = [dict(o,origin=SHORT.get(o['origin'],o['origin'])) for o in out]
    json.dump(dict(date='2026-12-24',numbers=num,groups=G,rows=[{k: v for k, v in o.items() if v not in ('',[],None)} for o in rows],model=[{k: m[k] for k in ('name','solids','source','ours') if m.get(k)} for m in M]),open(os.path.join(ROOT,'artifacts/de2-clean/web/register.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    sh = lambda o: ', '.join(o['sheets']) or ', '.join(o['marks']); L = ['---','category: feature','---','','# Difference Engine No. 2: parts register','',f"Written by `plan/sources/de2/clean/claude/parts_map.py` on 24 December 2026. The same list, with a search box, is the page `register.html`.",'',
     f"Doron Swade’s published *Technical Description* names or describes {num['book']} parts. This register sets each of them against our model. It isn’t a count of all 8,000 pieces: the museum’s own parts lists aren’t public, so we have nothing to check that number against.",'','| | Parts |','|---|---|',f"| Drawn by Babbage, or not said to be added | {num['own']} |",f"| … in our model | {num['modelled']} |",f"| … in our model, but simplified | {num['simple']} |",f"| … he draws it and we **don’t** have it | {num['missing']} |",f"| … not in our model, and the book doesn’t say who drew it | {num['unclear']} |",f"| Added by the museum | {num['museum']} |",f"| … taken over by us | {num['taken']} |",f"| … left out on purpose | {num['left']} |",'',
     f"Our model has {num['names']} named kinds of part and {num['solids']:,} solids.",'','Who drew a part is partly a judgement: we read it out of the book’s wording.','','## He draws it and we don’t have it','','None of these changes a figure in the model.','','| Part | Sheet | Note |','|---|---|---|']
    L += [f"| {o['book']} | {sh(o)} | {o['note']} |" for o in out if o['status'] == 'x']+['','## In the model, but simplified','','| Part | Our name | How |','|---|---|---|']+[f"| {o['book']} | {o['ours']} | {o['note']} |" for o in out if o['status'] == 's']+['','## How each group was read and tested','','| Group | Read | Tested |','|---|---|---|']+[f"| {g['name']} | {g['read']} | {g['tested']} |" for g in G.values()]+['','## Every part','']
    for k, g in G.items(): L += [f"### {g['name']}",'','| No. | Part in the book | Sheet or mark | Origin | In our model |','|---|---|---|---|---|']+[f"| {o['id']} | {o['book']} | {sh(o)} | {SHORT.get(o['origin'],o['origin'])} | {(o['ours']+' ('+WORD[o['status']]+')') if o['status'] == 's' and o['ours'] else o['ours'] or WORD[o['status']]} |" for o in out if o['group'] == k]+['']
    open(os.path.join(ROOT,'plan/docs/de2-parts-register.md'),'w',encoding='utf8',newline='\n').write('\n'.join(L)); print(num)
if __name__ == '__main__':
    out, M, C, by = main(*sys.argv[1:3]); write(out,M); print({WORD[k]: v for k, v in C.items()}); print(collections.Counter(o['group'] for o in out))
    for k in sorted(by): print(k,by[k])
    print('missing:'); [print('  ',o['id'],o['origin'],o['book'],o['sheets']) for o in out if o['status'] == 'x']
    print('odd: a museum part called modelled, or a Babbage part called left out'); [print('  ',o['id'],o['origin'],o['book'],WORD[o['status']]) for o in out if (o['origin'] == 'museum') != (o['status'] in 'ml') ]
