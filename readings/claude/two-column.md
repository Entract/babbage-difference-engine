# Two columns joined by sectors, and the second reading of the outlines (t-125, task-118)

## Codex's blind outlines against mine (`compare_outlines.py`)

- Working edges agree closely: median difference 0.9 px (0.08 mm) or less on all 15 parts. The large maxima sit
  where a part is hidden or was cut off differently (claw root, stem root, support slot, reset stop foot).
- The full carry cycle was re-run on Codex's shapes and axis centres. Carry 9.07 deg (mine 9.17); latch notches
  0, 4.6, 16.7, 28.1 deg, the same as mine within 0.1.
- **One real disagreement: the latch tail.** Codex ran it up to the spring case. Then it could rock back only
  0.1 deg, and the notches need 3.8. The ink shows the tail's edge continuing to the label, with a separate plunger
  between it and the case. My reading is kept. Codex had marked this place unclear.
- **Nib and claw at digit 9** are drawn touching: 0.07 mm apart on Codex's outlines, a sliver of overlap on mine.
  A built part needs clearance here.

## Correction: the lock

`cycle.md` first said the lock recovers a wheel up to 3.5 deg off. That test let the wheel jump up to 0.6 deg in one step.
With realistic steps it is about 3.3 deg on both readers' outlines, and 2.4 deg if the teeth had square corners.
Swade's 2.25 deg is half the nominal gap, which ignores the rounded corners.

## The layout

As drawn on A/171 the receiving wheel turns clockwise, meets its own claw and blocks after 2.2 deg. Swade 3.6 reports
the same fault. We use the museum's fix (Fig. 3.22): the giving column and its sector are mirror images, and the
receiving column stays as drawn. The mirrored parts are turned 4 deg so the teeth mesh. The museum shared out a
2.25 deg correction instead.

| Check | Result | Reference |
|---|---|---|
| Restoring arm turn needed | 83.75 deg | 84 in Fig. 3.22; 81 written on A/171 |
| Drive arm meets the zero-position nib | at 82 deg | travel written as 81 |
| All 100 single-digit additions | 100 right on both readers' outlines | 100 |
| Giver restored afterwards | within 0.4 deg, all ten digits | - |
| No clearance between teeth | all ten digits jam | should fail |
| Claw out of reach, or no outer nibs | 55 of 100 right (only the sums with no carry) | should fail |
| 27 + 15 in 3D | 42, and the right column still holds 15 | 42 |
| Overlap of any two of 21 bodies, 193 frames | at most 0.31 mm3, at touching faces | none |

Files: `outlines3.py`, `pair.py`, `phase_check.py`, `addition_test.py`, `addition_attack.py`, `sum_cycle.py`.

## Our choices, not on the drawing

- 0.12 mm taken off each sector tooth flank. The sheet draws the teeth with no clearance.
- The sector's deep teeth face the giving column. This follows from the mirrored layout and is not stated.
- Sector stop: its height is inferred, because Swade says the elevation leaves it out.
- Sector, drive arm, restoring arm and sector stop outlines have had one reader. The zero stop has had two (1.1 px).
- The crank's motions are scripted: shaft lifts and turns, lock slides. There is no friction or force.
- Only units to tens can carry in this model. The tens wheel has no lever above it yet.
