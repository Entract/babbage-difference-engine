# Four to eight columns (23 December 2026)

Code in `web/`: `train.js` (any number of columns), `second.js` (the mirrored adder), `columns.js` (picture), `sums.js` (ordinary arithmetic: starting numbers and checks), `frames.js`, page `table.html?columns=8&figures=31`.

## Two kinds of column
Counting from the right-hand column (the seventh difference): odd columns are mirrored and give in the first half-turn; even ones are as drawn and give in the second. So there are two adders, A (odd gives to even) and B (even gives to odd), repeated every 355 mm.

## Why the sector shaft was moved
Going from one wheel to the next through a sector, the teeth shift by four times the angle between the line of wheels and the line to the sector shaft, less whole teeth. Let that angle be TH:

| TH | Shift per column | Effect |
|---|---|---|
| 29.01 (A/171, as read twice) | 0.96 degrees | odd columns differ by 1.92; the eighth stands 6.7 degrees round |
| 29.25 (13 teeth over 4) | 0 | all odd columns alike, all even ones alike |

**Ours:** shaft 0.488 mm further from the line of wheels (y 49.701, was 49.213); sectors +0.5 degrees, seventh column's wheels -1. Written by `web_export.py`; the drawn values stay in `pair.py`. Both readers put the shaft within 0.2 mm of 49.21, so this is not a reading error of the usual size.
Left over is a turn of four degrees between neighbouring columns.

## Two degrees each (t-142, 24 December 2026)
First the odd columns took all four degrees. Their carry shafts then stood 1.85 mm off the straight shaft that drives them all. Now each kind takes two, one way and the other, and every column is the exact mirror of its neighbour. The museum did the same with 2 1/4 (Swade p. 48).

| What | As drawn | Now |
|---|---|---|
| Carry shafts, from the wheels' axis | 31.8 along, 151.2 back | 26.5 along, 152.2 back, all on one line |
| Lever shafts | .3 along | 3.4 along; lifting forks 7% longer or shorter (the odd ones were 12% shorter) |
| Long shaft 2B | 151.2 back | 1.0 mm further back; carry gears swung .35 degree round the big wheel |
| Locks | | body and slide as drawn; only the wedge's point re-cut 2 degrees round |
| Sectors | | turned 2 more degrees, to stay in gear |

All of it is made in `web_export.py` (TURN_L); `second.js` needs no angles of its own any more.
Turning the whole locks made them graze the sectors (0.16 mm2, up to 0.57). The page's engine does not look at that pair; `blind.py` does, and jammed at 176.25.

## Against the elevation, A/163 (t-141)
Wheel columns on the sheet, middle in px (rows near the bottom, 1.783 px a mm): 3060, 3378, 3698, 4016, 4335, 4654, then 5061, 5385. Pitch 319 px (179 mm), but 407 px (228 mm) between the fifth and sixth differences. Swade p. 48: a drafting slip, also on A/164; the tracing BAB/B/002 has them even. Ours are even, 177.5 mm (A/171), so the result column stands 61 mm right of the ink.
The frame must be laid out for even columns, not copied from A/163's left half. Swade pp. 194 to 199 deals with the frame's length.

## Known and open
- **Carry shafts out of line:** solved, see above.
- **Lever rockers:** fork and toe 0.934 of the drawn length on the odd columns, 1.066 on the even ones.
- **Combs** of the odd columns are not turned with the column (turned, they foul the sectors on the left: `blind.py 0,90,0,0 comb=turned` jams at 26.5).
- **Result column's own drive** is not joined to anything yet; it will drive the printer.
- **Seventh difference's levers and carry shaft** left out, as in the museum's engine (Swade p. 162). It also needed an extra lock (p. 184); ours simply stays where it is put.
- **The long carry** now works, so the sine table uses all 31 wheels (digits.md, t-140).

## Checks
| Check | Result |
|---|---|
| `columns_test.mjs`: four to eight columns, 3 to 31 figures, 40 turns | 40 right |
| Sines from 30 degrees, a minute apart, eight columns, 30 figures | 3 turns right, all 29 decimals |
| The same with 31, after the locks were eased | right, all 30 decimals |
| `train_test`, `test cams links`, `digits_test`, `train_faults`, `metal_test` | all as before |
| `joints_test`: 73 joints; copies for further columns follow their originals to 0.01 mm | 0 wrong; control caught |
| `clear_test`, four columns | no clash at the new pair of columns |
| `blind.py`, second program | see blind.md |
