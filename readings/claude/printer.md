# From the results wheels to the print wheels (t-147)

Read from A/176 (plan), A/174 (heights, lanes), A/172 (end view). Scripts: `printer_read.py`, `printer_racks.py`, `printer_teeth.py` (measuring), `printer_parts.py` (writes `web/printer.json`). The page's `printer.js` works out the motion by tooth contact; `printer-draw.js` only draws it.

## Counted and measured on the ink

| | |
|---|---|
| Spindle's pinion / print wheel / large punch wheel | 16 / 122 / 37 teeth |
| Small tooth pitch | 4.949 mm; one figure is 7.989 mm of rack |
| Print wheel, one figure | 4.774° against 4.787° between his types |
| Tooth and gap | equal |
| Tall rack's front teeth, two readings | 39.52 and 39.53 mm |
| Spindles | rear ones for tens, front ones for units, 54.1 mm apart |
| Bearing blocks P | between one pair of rack plates and the next, two spindles in each |

## Ours, not his

- One pitch for the small teeth. In plan he draws those at the engine end 3% coarser (5.093 mm); built so, a 9 would stand 2 mm out of line.
- No zigzag in the racks (the museum dropped it too, at the top).
- .12 mm of clearance shared by each pair of teeth; .35 mm round the stop's finger.
- The lightening holes in the print wheels, the lettering, the block bearings.
- The slotted tab of the last sectors is a thin top layer, as in the other columns. The plan alone does not show its depth.

## Checks

| Test | Result |
|---|---|
| `printer_test.mjs late` | cam shaft 3° late (218): jams at crank 298 |
| `printer_test.mjs unlocked` | locks left out: right, but .57 mm off the line instead of .04 |
| `printer_clear.mjs 0/1 held`; `held=peg` | 294 printer parts, none loose; a displaced stop is caught. Touching is all it asks: no weight or strength |
| `printer_test.mjs` | 5 of 5 numbers reach the type and go back |
| `printer_test.mjs pinion` | pinions half a tooth out: jams |
| `printer_test.mjs spindle` | hundreds spindle left out: that figure prints 0 |
| `printer_all_test.mjs` | whole engine, 6 of 6 tables |
| `printer_clear.mjs i/8` | 294 printer parts against each other, the engine and the frame, 16 moments of the turn: nothing deeper than .3 mm |
| `printer_clear.mjs 0/8 break` | pinions half a tooth out: caught, 1.70 mm |

One allowance: the last sectors and the results wheel overlap by up to .36 mm as they slide together at crank 182. The engine's own sectors do the same there (.29 mm). It is the fineness of the engine's contact search, not a fault in a part.



## What the clash test found in our own drawing

1. The restoring arm of the last sectors stood 120° from its place (a wrong sign). The motion was right, only the picture was wrong.
2. The finger of the sectors' stop had been left out.
3. The slotted tab had been made full depth, and met the finger below.
4. Our made-up spindle bearings stood in the way of the racks. His own blocks, on A/176 and A/174, fit between them.

# Cam shaft, locks, frame (t-148)

`printer_cams.py` (about 30 s; run `printer_parts.py` first) writes `web/printer-cams.json`. Outlines from A/172 and A/175, positions along the shaft from A/173, first lock from A/174 and A/176, drive from A/163 and A/167.

How it works: each lever's angle is found by laying its outline against its cam at every quarter degree. How far a notched part can still move is found the same way, for each depth of the wedge. `printer.js` moves racks and wheels only within those limits, and stops with a jam if two limits exclude each other. The lever swings are worked out beforehand and then played, as in the engine.

| | |
|---|---|
| First lock (2A2, 2A3) | rocker .69 to -6.69°, bar 8.9 mm sideways |
| Print wheels (2A5) | home at 2.27° |
| Tall racks (2A6) | home at 2.34° |
| Cam shaft as drawn at crank | 215. 212 to 216 work, 217 jams: the first lock is still in while the engine restores. F/385/1 gives about 216, if its rows count through the second half-turn |

## Ours, not his

- 2A2 a quarter to .4 of a degree wider at its ramps, so it never fights 2A3.
- Types and notches 4.763° apart, as the teeth turn the wheel (4.787 on the ink).
- Link 6H 163.0 mm between pins (165.6 by A/172 and A/175, 197.1 by A/174).
- Setting between the two levers on each lock shaft (-.76 and -.51°), so that the wedge just seats.
- Tooth counts 50, 108, 50; post and bracket of the first lock's cranks, stop peg, top beams.
- Second crank higher up: the museum's. Bar under the wheel between: the museum's.

## Ink and paper (`printer_paper.py` -> `web/printer-paper.json`, drawn by `web/printer-paper.js`)

| What | Found |
|---|---|
| Paper arms (2A4, H, 2J, 7C) | swing 91.46°; the type needs 90.58. Rod 2J 177.38 between pins (178.0 on the ink), ours |
| Ink arm (2A16, 4U, P, 1K) | needs 52.58°, his gives 52.60. Link P 281.25 (281.32), ours |
| Ink touches at cam 50 to 50.5 | crank 265 |
| Paper highest at cam 72.75 | crank 287.75 |
| Rollers nearest at cam 56.25 | 2.92 mm |
| Ratchet 2I 60 teeth, gears 54 and 54 | one tooth = 4.01 mm |
| Fixed pawl catches | 6.33° before rest; rest set .35° lower than drawn, ours. A rest 1° too high feeds nothing |

Swings are found by contact beforehand and then played. Ink: `press()` in `printer.js` notes how each wheel stood when the roller touched it, and prints it only if it still stands within 1 mm when the paper comes.
Tests: `printer_test.mjs dry` (blank), `printer_all_test.mjs i/n stuck` (lines on top of each other), `printer_clear.mjs i/12`, `i/n idle` (quick).
Ink pot drive (eccentric, rod, 40-tooth ratchet), roller brackets and bath cheeks: after the museum.

## Punches (`printer_punch.py` -> `web/printer-punch.json`, drawn by `web/printer-punch.js`)

| What | Found |
|---|---|
| Large punches (2A9, 2A10; 3B) | down from cam 52, deepest 67.25, up 81.25 (crank 267, 282, 296); lever 9.43°, 25.28 mm |
| Claws (2A13, 2A14; 1W) | start 50.25, home 55 to 79.25, open 82.75; lever 5.88°, slide 9.32 mm, claws 11.64° |
| Large punches clear of their racks | cam 53.75 to 78.75; the claws hold all that time, play .15° |
| 2A13 worked out from the levers | lower step at -46.25°; A/172 draws -46.5 |
| One figure | 7.989 mm of rack, 15.706° of punch wheel |
| Claw that finds a notch | right 0 to 5, left 4 to 9 |

Worked out, not drawn: 2A7, 2A8, 2A11, 2A12 (mirrored levers, same motion) and 2A13. 2A7 is held a degree longer, or its wide foot loses the point of the bump.
Ours: blade shifted 1.05 mm along and .24 down so that it seats; rack corners cut back (at figure 9 the outermost type passes there); cheek flange of the tall racks begins 2.5 mm later, clear of 2A14; claws of the large row repeated from the small one; a rack's middle bends along a fixed lane (Swade p. 101: the museum's are machined to their curve and rigid; difference not explained).
Shaft 4C of the large claws ends at P 265, before the first tall rack (A/173).
Tests: `printer_test.mjs noclaw` (types up to .32 mm off, all five wrong); `printer_all_test.mjs` compares both rows with arithmetic each turn. `printer_clear.mjs i/4 idle`: odd shares set mixed figures by hand and skip the spindles.

## Trays and their control (`table_ctl.py`, `printer_table.py` -> `web/printer-table.json`; `web/tray.js`, `tray-pose.js`, `printer-table.js`)

Sheets A/147, A/166 (half size), A/163. E coordinates: mm about cam shaft 2D, x to the front, y down.

| What | Found |
|---|---|
| Bars' stroke | 20.63 mm (13/16 in, Swade p. 111); his nose as read gives 23, taken down 1.58 mm. Out 0.25 to 12.25, back at 26.5; F/385/1 pencil: 2 units and 2 units |
| 4R1 worked out from the lever | dip 174.5 to 201.6; A/166 draws 173.7 to 200.8 |
| Catches free at | line 4.19° (peg gives 7.19°), column 5.19° (peg 9.1° at 41 mm) |
| Trips let go at | column 7.92°, line 9.82°. Ordinary line: 4.3° at most. Page end: both |
| Phase of the control | cams at rest position at crank 298.5: just after the punches leave (296). Swade: rewind clutch acts at 307, engages 323 |
| Clutch | takes the wheel back until cam 305, 4° past the first tooth |
| Type against plaster | punches reach 156.7 mm down; A/147's dashed plaster line is at 157. Ours stands at 155.8 |
| Shaft 4C | 9 mm higher than A/147 + A/166 want; 4W's axle moved, levers 5E3 and 5B shortened |

A pattern wheel "falls" as far as contact lets it: catch, second catch, arm against rocker's foot, end pin. `tray.js` counts no lines. The wheel's teeth run all round (53), since the second catch meets them six teeth away.
Tests: `tray_test.mjs [runaway|peg|trip|clutch]`, `table_clear.mjs i/n [break]` (each plane by itself), `printer_clear.mjs i/4 idle` (trays at the four corners of the page), `printer_all_test.mjs` (figures and place in the plaster).

Dashpot, tray clamps and stop-weight reset lever are the museum's additions (Swade pp. 136 to 139), not Babbage's: left out on purpose. The printer's frame is meant to hang from the engine: Swade p. 101 has it bolted to the left-hand uprights. No stand is needed.

## The crank's clutch (t-154)

Sheet A/159 (clutch), A/163 (route of the wire). `clutch.py` writes `web/clutch.json`; `clutch.js` works the contact; `wire.js` draws the wire.

| What | Value |
|---|---|
| Bolt withdrawn in | 2.08 fiftieths of a turn; A/159's note says 2 units, F/385/1 says 2 |
| Lets go at | crank 360 (phase ours; Swade p. 207: at the end of a cycle) |
| Lever swing | 3.94 degrees as built, 3.34 as drawn (ours, to clear by .3 mm) |
| Stop weight falls | 39.1 mm, until its pulley's arm rests on the line trip |
| Wire pulled | 18.6 mm, from 1.2 mm of slack |
| Lane of the wire | y -90 at the upright run: the only straight way up between the racks |

Ours: phase, slack, brackets of both pulleys, ear under the lever's pin, 6 mm hole in the lower tray's end wall, lower base on the stand of the long shaft, the wire's 4-degree lean.
Tests: `clutch_test.mjs [none|half|short|thin]`, `printer_clear.mjs i/n clutch` (a whole turn, the release, a free turn of the handle).

**Corrected on 24 December.** The last 40 mm of the crank's shaft, inside the carry wheel 7N, had been drawn as part of the wheel. The wheel turns with the engine and the shaft with the handle, so once the clutch lets go the two would have shared 12 mm of metal. Babbage draws the shaft (circle 1A, A/159) through the wheel's boss. The end now belongs to the shaft and the wheel is bored for it. `printer_clear.mjs` found it: before this, its slices ended with one pair 12.08 mm deep.

## Results sector, turned with the columns (24 December 2026)
The sector turned 2 degrees with the columns. Its tab, lug, stop and finger first stayed behind: up to 1.76 mm into the restoring bar, .5 mm into the stop. The whole group now turns about the sector's shaft (`GO` in `printer_parts.py`). OURS.

## The crank's ratchet (t-155; `ratchet.py` -> `web/ratchet.json`; `web/ratchet.js`)

A/159 bottom right, end view and section, full size; arm from A/163. The end view looks from the engine towards the handle.

| What | Found |
|---|---|
| Wheel 1D | 28 teeth, radius 54.0, 3.7 mm high. Two teeth read, then repeated: 95% of the outline within .43 mm of the ink all round |
| Pawl 2E | pin 7.2 mm thick; swings out 4.8° to pass a tooth, has 9.0° before its back meets the case |
| Turned back | 28 clicks a turn, shaft stays still. Bites again within 8.4° (a tooth is 12.86°) |
| Direction of the push | passes 5.4 mm from the pin, on the side that holds the pawl in |

Rule in the contact code: a tooth face steeper than about ten to one holds the pawl, a flatter one tips it. No friction.
Ours: the straight leaf spring (its bending is not worked out), small clearances, screw lengths. The pawl's outline shares .06 mm² with the wheel at rest, from reading.
Tests: `ratchet_test.mjs [nospring|blunt|turned]`, all three must fail; `printer_clear.mjs i/n clutch`.
