# Three digits: 199 + 1 = 200 (t-125, task-119)

| Check | Result |
|---|---|
| 199 + 1 | 190 after giving off, then 200 after two carries. Right column restored to 001 |
| 36 three-digit sums (9 chosen, 27 random) | 36 right on both readers' outlines |
| 100 single-digit sums, every shape Codex's | 100 right at 0.06, 0.09, 0.12 and 0.15 mm tooth clearance |
| Sabotage: carry arms spiral the wrong way | 199 + 1 = 100 |
| Sabotage: tens lever removed / units lever removed | 100 / 190 |
| 30 bodies, 147 closed solids, every pair, 222 frames | overlap at most 0.31 mm3, at touching faces |

Sums past 999 drop the thousand, because there is no fourth wheel (999 + 1 = 000).

## Codex's second blind reading (`../codex/outlines-sector.md`)

- Outlines match mine: median 0.8 px (0.07 mm) or less on all seven traces (`compare_sector.py`).
- Restoring arm meets its lug at 83.6 deg (mine 83.75). Drive arm meets the next nib at 81.6 deg (mine 82).
- **Teeth are drawn with no clearance**, found independently: -0.01 mm per flank, give or take 0.08.
- **I had missed a part of the drive arm.** It has two opposed blades. Added here.
- Codex's teeth sit about 0.1 mm off even spacing, so its mirrored parts need a slightly different turn (`PSI`, `PHI` in
  `pair.py`). With my setting its gears jammed below 0.25 mm clearance. This setting is our choice for both readings.

## Correction: carry arm spiral

A/171 labels the lowest arm C1, and it leads. Each arm above follows 22.5 deg behind, so carries run upwards. My two-digit
models had the spare lower arm on the wrong side. It had no lever, so no result changed. The scripts are fixed;
`carry-cell.blend`, `carry-cycle.blend` and `two-column-adder.blend` still show the old position.
Use `three-digit-adder.blend`.

## Our choices, not on the drawing

- Supports O, P and Q: outlines and finger heights are Codex's. Post height is ours. Only one elevation shows the
  finger heights, and O and P are taken to match it.
- The giving column's supports are mirrored without the 4 deg turn. Its own carry mechanism is left out.
- The receiving column's drive arms and zero stops are shown raised and do not move in this half-cycle.
- The crank's motions are scripted. There is no friction or force.
- Not yet built: plates, pillars, hand knobs, and the lifting gear.
