# The third column (23 December 2026)

**Changed since:** the angles 4.2 and 3.1 below are now 4 and 4, because the sector shafts have moved half a millimetre. See `columns.md`.

Columns five, six and seven, three digits each. First half-turn: seventh gives to sixth. Second half-turn: sixth gives to fifth. Code in `web/`: `second.js` (the second adder),
`train.js` (both adders on one crank, sharing the sixth column's wheels), `train_test.mjs`, `train_faults.mjs`, `second_phase.mjs`, `second_window.mjs`, page `table.html`.

## How it is made
- The second adder is the first one seen in a mirror (alternate columns are mirrored, Swade 3.6), with the giving wheel on the left instead of the right. Same traced outlines, same contact rules.
- It runs on the same cam tables half a turn later. Swade's chart (337 X 21, p. 221) shows every even movement 180 degrees from the odd one; so do our drawn cams 3A, 4A and 25A-28A.
- Teeth then meet at other places round the rims, so parts must be turned to mesh. The museum had to do this too, by 2 1/4 degrees (Swade p. 48).
  **Ours:** second sectors turned 4.2 degrees more than the first adder's (8.2 from the drawing as read), fifth column turned 3.1 degrees about its axis. Works for sectors 4.05 to at least 4.4 and column 2.9 to 3.2. The first adder uses 4 and 4.

## Results
| Check | Result |
|---|---|
| Eight tables on Babbage's cams through the links, 23 turns | 23 right (squares, 999+999+1, long carries) |
| Museum timing, six of those tables, 19 turns, with sectors at 4.0 or 4.2 | 19 right |
| Second cams 3 or 8 degrees late | jam at 81.5 and 81 |
| Both adders in the same half-turn | jam at 15.5 |
| Fifth column turned 6 degrees; second sectors left at 0 | jam |
| No nibs on fifth / sixth column | wrong tables: 007 / 097 for 107 |
| First adder again: 42 sums and nine metal changes | all as before |
| Third column's lock, as drawn on screen, in its teeth | 0.02 mm2, same as the seventh's |

A first try with the sectors at 4.0 jammed on Babbage's cams: his restoring arm pushes about 0.1 degree further than the museum's chart, against a closed lock.

## The metal between the cams and the third column
Bars 10C (cams 3/4), 24E (11/12), 5D (13/14), their rockers on H0 and H1, forks and collars; racks and links from 21/22, 25/26, 27/28; the third lock's linkage on bar 13A.
Made by `lift_links.py` and `turn_links.py` (`second` in `links.json`), timed by `linked2` in `links.js`.

- **Followers 6H (11/12) and 6T (13/14) are now Babbage's own**, from A/159, not our turned copies. 6H bows round shaft 5E. The 9.8 mm clash is gone. A/159's scrap of 11A fits our cam to 0.08 mm median.
- **Arms lie over the bars, only their tips go down.** A/159 dashes the bar edges under each arm's tip, and 5J2's edge under 6K2, so 6K2 lies highest. Over bars 12A and 13A his lines run unbroken; level bar tops decide it.
- **5J2 is drawn at rest on A/159** (10.0 degrees) and pushed over on A/168 (21.5). Our picture had mixed the two; the sums had not.
- **Ours:** the pin of the 25/26 arm set at 0.98 as on 19/20 (as drawn it jams at 185.75); toe and fork of the third column's lever rocker shortened to 0.90, because the column is turned 3.1 degrees; thicknesses.
- **Sector teeth:** double depth always faces the giving, right-hand wheel (Swade pp. 28, 56), so the mirrored sector's two runs swap depth. `blind.py` found this; `engine.js` can't, because its height rule is written in.

## Not done
- The gears that carry the drive from its carry wheel are as before. (Support combs added 23 December 2026; they touch nothing through a turn.)
- Cams 9A and 11A as drawn squeeze their followers at the step: cut back in the model (`relieve`), and explained by the roller (cams-opposite.md, t-129).
