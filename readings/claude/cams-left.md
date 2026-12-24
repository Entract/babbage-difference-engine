# A/170, left view: figure wheel and warning cams (t-127)

Claude's reading, finished before Codex's was opened. Code: `cam_left.py`, `cam_left_trace.py`, `cam_pairs.py`, `left_from_codex.py`, `rack_left.py`, `cam_shafts.py`, `arm_room.py`, `cam3_adder.py`.

Four closed cams overlap in this view, all solid from their edge to the shaft. They separate cleanly once the sheet is unrolled round the shaft.

| Cam | Follower | High from, to | Low from, to (clockwise from the top of the sheet) |
|---|---|---|---|
| 26A | roller 3F, pivot 1H | 339, 381.5 | 84, 275 |
| 25A | roller 9F, pivot 1H | 173.5, 2 | 62, 110.5 |
| 24A | roller 8F, pivot K | 297, 299.3 | 327.5, 269 |
| 23A | roller 7F, pivot K | 267.6, 207.5 | 235, 240.2 |

## Contact test (Babbage's 72 degree starting position)

| Pair | Swing | Strokes, crank degrees | Babbage's table |
|---|---|---|---|
| Figure wheels 25/26 | 18.7 deg | gives off 186.9 to 251.5, returns 293.4 to 358.9 | 187.2 to 252, 295.2 to 360 |
| Warning 23/24 | 12.4 deg | resets 294.9 to 322.9, returns 327.1 to 355.2 | 295.2 to 324, 324 to 352.8 |

Stroke ends come from a straight line through the middle of each stroke. Either cam turned 5 degrees squeezes the arm in every pair.
Codex's outlines give the same strokes. Edges differ by about 0.1 px in the middle case and 6.2 px at worst.

Gears on A/171: 28.7 deg of figure wheel shaft for each inch of rack, 28.9 for the warning shaft. So the drive arm turns about 83 deg and the warning shaft 18.8.

## In the adder

Cams 17 to 20 are not traced. The even ones stand in for them, half a turn round. 23 and 24 are used directly.

- **The drive arm has 1.5 degrees of room at rest** (-0.6 to 0.9). It needs about 81 degrees and gets about 83, so where it sits on its key matters. Ours rests at 0.8.
- **With the museum's locks it jams at 66.8 degrees**, the wheel 3.7 degrees short. Same kind of clash as at 174.8.
- **What works:** locks near 70 degrees 3 to 4 later than the museum's, and levers dropping 3 to 7 later. 5 later stops the lock clearing before the first carry. We use 3 and 5. These are our choices, not a drawing's.
- First try passed 199 + 1 and failed all 42 table turns. One sum proves nothing.
- A resting wobble of 0.6 degrees in the traced warning cams was read as the shaft turning, which lost carries (995 + 7 gave 992). Anything under 0.8 degrees now counts as rest.

Not done: solid collision check of the adder on three cam shafts; vertical-motion cams (A/168); locking cams (A/169); odd cams.
