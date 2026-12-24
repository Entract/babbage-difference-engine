# From 3 figures to 31 (t-136, t-140)

## The two missing degrees, found (t-140, 23 December 2026)
**The locks let go too late.** Before a carry the lock drops in for a moment and lifts out again. On A/169 the top of cam 7A is about 1.5 degrees long, but the flat foot that rides it is about 3 degrees (9 mm) wide.
The foot holds the lock in for that much longer. From start to finish the lock takes about 13 degrees of crank. Swade (p. 189) reads 10 from the cam's shape (4 in, 2 hold, 4 out) and gives 11 for the museum's.

**Ours, one change (`EASE`, `TRIM` in `cam_stack.py`):** every lock lets go about 2.5 degrees sooner. One degree off the top of 7A, two degrees (about 5.5 mm) off the trailing corner of its foot, 8A's four pushes 2.5 degrees sooner.
5A and 6A, which Babbage never drew in full, are cut from the same movement, with the same corner off 6A's foot. When the locks go in is unchanged. The timing is still worked out by contact; no times are typed in.

| Lock, half way | As drawn | Ours |
|---|---|---|
| Left: in, out, in, out | 70.3, 79.3, 178.1, 187.6 | 70.4, 76.8, 178.2, 185.1 |
| Right: in, out | 250.4, 259.2 | 250.4, 256.7 |

**The carry arms now stand exactly as A/171 draws them** (we had set them 31.5 degrees back). The carry shaft starts at 75.25; the museum's chart says 74. All four 31-figure tests pass from 75 to 75.5 and fail at 74.75 and 75.75.
Turning the arms moves that band but does not widen it. So the longest carry has a quarter of a degree to spare each way. With the museum's whole chart in place of the cams, the longest carry works at its start of 74 with the arms as drawn.

| Check | Result |
|---|---|
| Thirty-one nines + 1, in both kinds of column | right |
| Sines, eight columns, all 31 wheels: from 30 degrees (2 turns), 40, 50 and 89 | right, all 30 decimals (40 and 50 before the foot's last trim) |
| His locks as drawn (`locks-drawn.json`), 31 figures: two controls | fail, as they should; 30 figures right |
| `columns_test` 44, `train_test` 23, `test cams links` 42, `digits_test` 15, `metal_test` 9 | all as expected |
| Pair 7/8 against each other | shares at most 5.2 mm2, as his own pair does (5.3) |
| `blind.py 199+1 arm=28` (the last two arms), two seeds | 200, right |
| `blind.py 199+1 locks=drawn` at the new start | jams at 77.00 |

Not proved: that Babbage meant this. It may be our reading of the foot, or something a fitter would have eased by hand. `blind.py` still tries the two ends of the long carry separately, never all 31 wheels.
**Everything below about start 73, 31.5 and the failing carry is the older setting, with his locks as drawn.**

`engine.js` and `train.js` take `size`. Every level is the same parts at the same pitch. `digits_test.mjs` is the test.

## The carry arms
Thirty arms, 22.5 degrees apart, 45 between the 15th and 16th (A/171; Swade pp. 36, 41). `HELIX` in `engine.js`. Without the double gap the 15th or 16th lever meets its arm while the lock is still shut (crank 76).

## Start and setting
The carry shaft turns 720 degrees in 104.2 of crank. Three figures never tested the end of that; 31 do. On Babbage's cams through the links:

| Shaft starts | Arms behind their drawn place | Nines + nines | Nines + 1 |
|---|---|---|---|
| 72 | 30 to 34 | first carry meets a shut lock | same |
| 72.6 to 73.2 | 31.5 to 34 (30 to 34 from 72.8) | right | only the top wheel fails |
| 73.4 | 30 to 32.5 | right | only the top wheel fails |
| 73.4 | 33 or more | 16th lever fouls | |
| 74 | 30, 36 and more | 16th lever fouls | |

**Ours:** start 73, arms 31.5 behind. The museum's chart starts at 74; A/165, if it shares the cam plans' pose, says 72.
All three-figure tests were repeated with it: 42 of 42, 23 of 23, faults still caught, `blind.py` 4 of 4.

## Results
| Check | Result |
|---|---|
| Three columns of 31, from e, 2 pi, pi squared, twelve turns | 12 of 12 |
| Squares from 10^15, three turns; thirty-one nines in all three columns, two turns | 5 of 5 |
| All nines + 1, columns of 4 to 30 (nine sizes tried) | right |
| A carry from figure 15 or lower to figure 31 | **fails** at crank 179.25 |
| A carry from figure 16 or higher to figure 31 | right |

Why: the last push starts 97.7 degrees of crank after the first and takes about 4 more. The first can't start until the lock is out, about 79.5.

## Is it our reading of the lock cams? (t-137)
No sign of it.
- 7A, 8A and both follower feet laid over the ink of A/169 again: they lie on the lines (`feet` check, 23 December 2026). The foot on 7A really is about 3.2 degrees wide. That is why the lock acts for about 14 degrees,
  though the raised part of the cam is 9.3 (Swade p. 189 gives about 10 for the cam). This was a check of the first reading, not a new blind one.
- Every start from 73 to 80 with arms set 0 to 32 back, on his cams: the longest carry never passes. With the museum chart's lock times, starts 71 to 77: never.
  At the jam the last wheel has moved 0.4 to 2.3 of its 9 degrees.
- Letting a carry push a wheel that the closing lock is pushing the same way (a gentler rule than ours) changes nothing.
- Left lock closing later after the carry, start 76, arms 10 back: 1.5 degrees still jams, 2 works.
- `blind.py 199+1 arm=28` (three wheels standing for the 29th to 31st, shaft's second round only):

| Setting | Result |
|---|---|
| Ordinary arms (control) | 200, right |
| Arms 28 and 29 (one lower), as we have it | 200, right |
| Last two arms, start 73, set 31.5 | last carry lost: 100 |
| Last two arms, start 76, set 10 | jams at 178.00, as in `engine.js` |
| The same, lock 2.5 degrees later | 200, right |

So on these drawings the 31st wheel is about 2 degrees of crank short. We have left it as it is.

## Speed
Repeated questions are remembered, with angles rounded to a millionth of a degree. Before the rounding, 11,520 steps were identical to the old engine's. Three columns of 31: about 12 to 18 s for each of the first two turns, then about 5 s (PC shared with other work). Three figures: 0.13 s a turn for two columns.

## Not done
`blind.py` has not run more than three wheels a column. The five other columns.

## On the page (t-138)
`table.html?figures=31`. `load(31)` in `stage.js` repeats the three-figure solids upward, one inch apart, and lengthens the shafts, combs and locks. The lowest three wheels stay where they were.
- 93 figure wheels, 929 draw calls, 52 to 60 frames a second on this PC in headless Edge. Not tried on a real phone.
- Above the old height, the nearest drive part (carry wheel 7N) is 68 mm from the columns, by bounding boxes at the starting position.
- Run in the page: squares two turns, twenty-nine nines plus one, three long numbers: right. Thirty-one nines plus one: wrong, as expected, and the page says so.
- Shafts, combs and locks simply grow upward. How they end at the top plate is not drawn yet.
