# Claude's reading of BAB/A/171 (t-123)

Sources: the raw A/171 scan and Swade's *Technical Description*. Pixel positions are full-scan coordinates.
I had read summaries of the earlier work before this, so it is a fresh measurement but not a fully blind one.
Codex's is the blind reading.

Scripts: `measure.py`, `measure2.py`, `figure.py`. Numbers: `measurements.json`. Picture: `carry-metal-map.png`.

## Metal or gap

| Part | Metal at | Gap at | Evidence | Confidence |
|---|---|---|---|---|
| Carry arm | (3066, 3975) | (2971, 3975) | The bar's two edges continue as dashed hidden lines under the end block, so the bar passes beneath it. Labels C1, C2, C3 and C15/C30 sit on the bars. Swade Fig. 7.18 shows narrow arms. | Certain |
| Carry lever | (3157, 4752) | between ring and right horn, (2837, 5301) | Swade Fig. 3.17 photographs the same outline as one bronze piece | Certain |
| Warning claw (part of the lever) | (2472, 5498) | - | Dashed where it passes under the horn bridge; the elevation draws it one level lower; Swade p.35 | Certain |
| Detent lever | (2105, 4993) | - | Separate steel part in Fig. 3.17 | Certain on identity; my outline is approximate |
| Figure wheel | (2367, 6207), web | between teeth | The lock wedge enters the gap at the left | Certain |
| Sector wheel | (3500, 6320), web | the cut-out at lower left | Teeth stop at the cut-out; the stop M stands in it | Certain |
| Lock, zero stop | (1960, 5975), (3420, 5770) | - | Labelled L1 and S1; Swade Fig. 3.4 | Certain |

## How the carry works, as drawn

1. A wheel passing 9 to 0 pushes the claw outward with an outer nib. The lever turns clockwise by one notch.
2. The warning axis lowers by 0.34 in, bringing the horns level with the wheel **above**.
3. The carry axis turns anticlockwise. The long tapered end of each arm's block leads. If the lever is
   warned, the block's outer face pushes the lever's end block aside, moving it one more notch.
4. The right-hand horn pushes the upper wheel on by one tooth.

## Measurements

| Quantity | Value | Check |
|---|---|---|
| Scale from the photographed ruler | 11.592 px/mm | See next row |
| Figure wheel to figure wheel | 177.24 mm = 6.978 in | Swade p.194: 6.98 in |
| Figure wheel to sector, left and right | 101.48, 101.58 mm | |
| Left wheel to warning axis; warning axis to carry axis | 88.90; 70.06 mm | |
| Figure wheel teeth | 40, both wheels (angular frequency at the tips and roots) | Swade p.24: 40 |
| Tooth root and tip radius | about 47.8 and 53.0 mm (darkest rings, +-0.3 mm) | |
| Carry arm bar width | 6.84, 6.41, 6.02, 5.62 mm at r 25.9, 29.3, 32.8, 36.2 (sd 0.11-0.14) | Tapers outward |
| End block | r 42.8 to 50.9 mm, traced by hand (about +-0.5 mm) | |
| Carry arm pitch as drawn | mean 22.3 deg; C15 to C1 gap 47.3 deg | Swade p.36: 22.5 and 45 deg |

One traced arm, turned to each measured angle, lands on the drawn ink of all 15 end blocks: outline darkness
125-141 on the arms against 185-213 half a pitch away.

## Findings

- **Build the arms at 22.5 deg with a 45 deg gap**, not at the drawn angles. The drawn pitch is slightly
  short and the error collects in the gap.
- **The detent support arm is keyed to the warning axis.** Swade p.34 says "carry axis", but p.44 has the
  warning axis turning the support arms "keyed to the axis", and A/171 draws the key there. Page 34 looks
  like a slip.
- **As drawn, the left-hand column does not work** in its stated direction (Swade pp.38, 47). The build must
  use the mirrored layout for alternate columns.

## Not yet settled

- Vertical thicknesses and heights: seen in the elevation, not measured.
- Exact outlines of the detent lever, claw and horns: hand-traced for identification, not for modelling.
- Whether the parts clear each other in motion: not tested.
