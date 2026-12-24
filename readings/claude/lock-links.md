# From the cams to the locks and rising shafts, in metal (t-131)

Code: `lock_links.py` writes `web/links.json`; `web/links.js` works out the movement; `web/drive.js` draws it. Checks: `web/links_test.mjs`, `web/links_faults.mjs`, `web/test.mjs cams links`.

Chain: cam 5A/6A or 7A/8A, follower's shaft, arm 4O or 7K, bar 12A or 13A, bell crank 9Y about G, link 4X, the lock's sloping foot, the lock.
The adder's lock times now come out of these lengths. No lock timetable goes in.

## Where the stack stands (`stand.py`)

| Distance | Reading | Check |
|---|---|---|
| Seventh column to cam shaft | 408.0 mm, A/163 | 408.6 mm, A/164 (by eye on a small copy) |
| Sixth to seventh column, A/163 | 177.6 mm | 177.5 mm, A/171 |
| Notch at the end of bar 12A | 188.6 mm from the cam shaft, A/163 | 186.9 mm, A/159 |
| Cam shaft behind the figure wheels' line | 35.8 mm, A/177 | about 38.6 mm, A/164 |
| Bar 12A in front of that line | 99.5 mm, A/177 | 98.4 mm, A/159 |
| Bar's depth | 22.3 mm, A/163 | 22.2 mm, A/160 |
| Units wheel's rim to bar tops | 764 mm, A/163 | none; about 2 mm uncertain |

Our left and right columns are therefore the sixth and seventh differences, the pair nearest the cams.

## Checks

- Movement against Codex's own calculation from the same lengths: bar and bell crank equal, lift within 0.2 px. This checks the code, not the reading.
- Sums with the locks driven through the links: 42 of 42.
- Left lock's cams 2 degrees late: works. 4 or 6 late: jams at 81. 4 early: jams at 66.25. 6 early: 65.5.
- Arms on the follower shafts a third shorter: jams at 66.75. Half as long: 66.25. No link: 64.75.
- Arm ends and bell crank toes stay clear of their bars to 0.5 mm2.
- Full lift from the lengths is 16.2 mm odd, 15.1 even (with a 7.15 degree swing). Babbage wrote .60 inch, 15.2.

## Ours, or not settled

- Outlines of these links were first read by Codex. **Second reading, 24 December 2026** (Claude, by eye from raw crops, before looking at the first; `links_second.py`):
  - All eight follower arms on A/159: lengths agree within 0.3%, shaft centres within 0.18 mm. Pins and bosses on A/160: within 0.22 mm. Corners of the outlines: within about 0.8 mm, mostly under 0.4. Forks on A/177: within 0.55 mm.
  - **One slip found:** the tip of arm 3Q (cams 1A/2A) had been put 0.9 mm to one side, and its edge ran into the pocket's wall. Corrected in `lift_links.py`. Overlap of that arm with its bar went from 1.76 to 0.04 mm2. The sums did not change.
- Thickness of bell cranks, links and arms, and the tube between the crank's arms.
- The lock's guide is not drawn clearly: we join its two drawn positions with a straight line.
- Both bars are cut short past the sixth column. No plates, bearings or guides.
- The lock's top end and its height at the wheels are still ours.
- Left: the turning motions (racks, pinions, bevels), and the three up-and-down linkages for columns we have not built.

## The shafts that rise and fall (`lift_links.py`, which also runs `lock_links.py`)

| Shaft | Cams | Bar | Drop from the lengths | Babbage's figure |
|---|---|---|---|---|
| Sectors | 9A/10A | 23E | 17.1 mm, half way about 8.2 | .68 and .34 in: 17.3, 8.6 |
| Right wheels | 1A/2A | 7G | 8.0 mm | .30 in: 7.6 |
| Carry levers | 15A/16A | 4D | 8.7 mm, **made to fit** | .34 in: 8.6 |

- **Ours:** the carry levers' lower crank end (7R2) is hidden on A/160. We lengthened the figure wheels' crank end until the drop matched.
  With the figure wheels' own length the drop would be 9.8 mm.
- **Cross-check:** the forks on A/160 and A/177 land on the adder's shafts from A/171 to within 0.7 mm. Bar 24E stands 238.6 mm above 12A on A/163, 236.9 on A/160.
- **Fork ends:** Babbage relieved two corners of each. Through the whole stroke they share at most 1.6 mm2 with the collars, so the relief is the right amount.
- **Sums:** 42 of 42 with locks and all three shafts driven through the links.
- **No link:** sectors 199/000, right wheels' shaft 199/001, carry levers 190/001 (should be 200/001).
- **Slack:** the sector arm a third longer jams at 81. A third shorter still adds 199 + 1, and so does a third either way for the other two. So this test does not prove those lengths to better than that.
- Not done: a check that the linkages clear each other and the shafts in every position.

## A fault in our overlap routine, found and fixed

The page's area routine lost edges lying exactly level with the edge of the area being checked, or exactly on each other, and gave wrong areas if two outlines
were traced in opposite directions. It showed up as a false 94 mm2 between a fork and its collar. Now it agrees with shapely on 4,000 random pairs to 0.000002 mm2
(`web/overlap_check.py`). The adder's results did not change: museum timing 42 of 42 and 11 of 11 faults, Babbage's cams 42 of 42, all eight metal changes and all cam checks the same.
