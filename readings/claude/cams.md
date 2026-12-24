# First cam pair: even sector axes, 27A and 28A (t-127, read twice, and driving the adder)

Sheet A/170, right-hand view. Read before opening any Codex cam file. The published timing was not used for tracing.

- **Which side is metal:** cam 27A is high from about 337 round through 0 to 201 degrees (sheet angle, clockwise from up), cam 28A
  only from 179 to 185. Each label sits on its own cam's visible face.
- **Order:** cam 28 and its roller on top, arm in the middle, cam 27 and its roller below, from solid and dashed lines.
  Swade's list (p. 160) agrees.
- **Fit:** circles miss the ink by about half a pixel or less (median). Scale 11.573 px/mm, from the ruler in the photograph.
- **Drawn position:** crank 72 degrees. Babbage's note on F/385/1: the cams "are drawn in the position they would be in at
  the end of 10th unit in the separate plans of those cams".

| Check (`cam_test.py`, contact only) | Traced metal | Published |
|---|---|---|
| Restore stroke | 294.7 to 358.3 | 295.2 to 360 (Babbage) |
| Return stroke | 5.1 to 70.2 | 7.2 to 72 (Babbage) |
| Arm swing, cam 27 alone / cam 28 alone | 18.58 / 18.60 deg | should be equal |
| Play between the two rollers | -0.06 to 1.13 deg of arm | none given |
| Sector shaft turn, through the rack and gear on A/171 | 85.7 deg | 84 (Swade p. 161) |

Sabotage: cam 28 set 10 degrees wrong, cams swapped, and plain discs all fail.

## Two readings (`compare_cams.py`)

Codex traced the same pair separately. Circle centres agree within 0.3 px, cam edges within 0.1 px median and 0.3 px for 95% of
points; the worst is 5 px, at corners. My first trace jumped 13 px at one corner of cam 27; Codex's was right and mine is fixed.
Codex's outlines give the same strokes within half a degree. Codex set the drawn position at 66 degrees after Swade, so its
reported times are 6 degrees earlier. Babbage's note gives 72.

## In the adder (`cam_drive.py`, `cam_adder.py`)

The cams now move the restoring arms; every other shaft still follows the museum's chart.

- **With the museum's lock timing it jams.** The giver's lock starts in at 174 while Babbage's longer stroke still has the wheel
  3.5 degrees short. Swade (p. 163) says the museum shortened the strokes to ease the locking; this is that clash.
- With that lock 3 degrees later (177 to 181), 42 of 42 turns are right on both readings, and solids share at most 0.26 mm3 over
  125 + 37 three times (2,155 positions). Every setting tried from 3 to 6 degrees later worked; 2 jams.
- A cam set 15 degrees wrong either way is reported as a jam. At first one direction still gave right answers, because the drive
  code ignored both cams pushing at once; it now stops if they squeeze the arm by more than 0.3 degrees.
- The 3 degrees is ours. Babbage's own table only places this lock within unit 25 (172.8 to 180).

## Open

- Our adder's giving column is odd, but A/170 shows the even cams. Swade (p. 159) says odd and even differ only by a turn on the
  shaft; half a turn is from the timing charts. The odd cams themselves have not been traced.

- The shaft turns 1.7 degrees more than published. Cause not found: scale, paper shrinkage, play and tooth pitch are candidates.
  The arm measures 9.16 in from pivot to link pin; Swade gives 9.3125 in from A/159.
- The museum shortened these strokes to 60 degrees (Swade p. 163), so its cams (337 B 31) differ from Babbage's. The adder now runs
  on the museum's timing. Using these cams means using Babbage's timing for this shaft, and checking the locks still clear.
- The arm's outline in the animation is simplified; only its pivots, rollers and link pin are measured.
