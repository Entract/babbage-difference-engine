# The last parts (t-157)

`frame.py` (guides, shelves, oil bath, screws) -> `web/frame.json`; `turns.js` (racks), `drive.js` (cam shaft's foot, the result column's drive), `columns.js` (spring).

## A mistake found
The column of results had shafts that turned and slid with **nothing driving them**. Its rocker arms, racks and segments (7P, 2B0, 2N0 on A/161 and A/163) were missing from the drawn scene. The sums were not affected: they never came from the drawing. Now built, as further copies of the even columns' parts.

## Guides of the racks
Section from A/160, lengths and feet from A/163, plan from A/161.

| Checked | One sheet | Another |
|---|---|---|
| Back of casting 4K/5K against the back uprights | 187.6 mm, A/160 | 188.2, uprights from A/176 |
| Wall of 2J | 78.9 to 88.2, A/160 | 77.7 to 87, A/161 |
| Its left foot | x -1254, A/163 | upright's inner face -1255.9 |
| Its right end | x 286.6, A/163 | upright's inner face 289.6 |
| Hole for the upright shaft in 2J | centre 87.8, A/160 | our shaft 88.8 |

- Our racks were wrong: 46 mm tall all through, with a gap behind the teeth. He draws a 46 mm flange that slides in a groove, and a 34 mm toothed part in front. Corrected.
- The top shelf of 2J is narrower than the others on A/160 (115 mm, not 126). It has to be: the big bevel wheels turn just behind it. We first drew it like the rest and it ran into them by 4.6 mm.

## Foot of the cam shaft
Bath and collar from A/160 (Swade fig. 7.5). The shaft is thinner here. Cams 1A and 2A now have an opening round the bath.

## Spring
A/163, on the first difference's column only. It shortens as the shaft goes down.

## Ours
- A shallow recess in the left front upright: without it the last sectors' rack runs 8 mm into the iron.
- One upright leg of 2J starts 10 mm further right than he drew it, to clear a mirrored column.
- Guide lips 60 mm long on 4K/5K, the join between those two, the ends of 1H, 1L, 4K and 5K, where most screws sit, the boss of cam 2A. Hub of the reset segments 4.5 mm shorter.

- The upper pulley's bracket was ours too. The sectors' guide (1L) turned out to pass where it stood, so it is now fixed to the front of that guide.

## Not drawn by him, so not built
Bolts joining the frame. The museum used recessed cheese-head screws (Swade p. 196). Carry parts of the seventh difference: he drew them, but they do nothing and the museum left them out.

## Checks
`clear_test.mjs i/n frame`: whole turn, no new contact. `frame=guide` (guides 1.5 mm too high) is caught. `held`: 1380 solids, none loose. `joints_test.mjs`: 73 of 73. `printer_clear.mjs`: 8 shares and 4 clutch shares, 0 too deep.
