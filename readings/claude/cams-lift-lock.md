# A/168 and A/169: lifting and locking cams (t-127)

Claude's reading, saved before Codex's was opened. Code: `cam_lock.py`, `cam_lock_trace.py`, `cam_vert.py`, `cam_vert_trace.py`, `cam_all.py`.

| Pair | Moves | Sheet | Source for our adder |
|---|---|---|---|
| 7A, 8A | odd locks | A/169 | direct |
| 15A, 16A | even carry lever shaft, up and down | A/169 | direct |
| 9A, 10A | odd sectors, three levels | A/168 | direct |
| 3A, 4A | even figure wheel axis | A/168 | borrowed, half a turn round |

The even locks (5A, 6A) are not drawn on either sheet. We use the odd ones half a turn round.
The sheets are read at 72 degrees, from Babbage's note. The arrow turns the same way as on A/170.

## Times by contact, degrees of crank

| Movement | Claude | Codex | Museum chart |
|---|---|---|---|
| Odd lock in (long hold) | 68 to 73 | 68.1 to 72.0 | 66 to 70 |
| Odd lock out | 113.5 to 118 | 113.4 to 117.1 | 110 to 114 |
| Odd lock in | 176 to 181 | 176.1 to 179.9 | 174 to 178 |
| Odd lock out | 185.5 to 190.5 | 185.3 to 189.3 | 183 to 187 |
| Carry levers drop | 72 to 80.5 | 71.7 to 79.5 | 67 to 75 |
| Carry levers lift | 180 to 189 | 180.3 to 187.4 | 177 to 185 |
| Odd sectors lift half way | 72 to 79.5 | 72.0 to 78.8 | 68 to 75 |
| Odd sectors lift fully | 180.5 to 187.5 | 180.3 to 186.5 | 176 to 183 |

The half-way level is 0.51 of the full drop; Babbage writes .34 and .68 inch.

## The two sector cams clash near 0 degrees

Dropping the sectors, 9A and 10A squeeze the follower by 4.88 degrees (Claude) and 4.90 (Codex, blind), near 1 degree of crank. The roller cannot come off
its corner as early as the sliding arm is pushed. Not resolved: it may be the drawing, or a part of the arm we both misread. In the adder
the sectors simply follow one of the two cams there.

## In the adder

Every shaft but the carry shaft follows a traced cam; for that one see `carry-drive.md`. Results are in `crank-test-sums-on-all-cams.json` and the Codex twin.

- **Locks exactly as read: 42 of 42 turns right on both readings** (`crank-test-sums-as-read.json` and the Codex twin). On six sums, half a degree early
  to 1.5 late works with Claude's times, 1 early to 2 late with Codex's (whole and half degrees tried).
- **Correction.** We first said the locks had to come 1 degree later. That was wrong. See `lock-stroke.md`.
- **Solids:** the full bodies ran 199 + 1 and two turns of 125 + 37 without a clash (`babbage-cycle.json`), sharing at most 0.71 mm3, at the lock as it presses home.
- **Arm strokes:** 81 and 84 degrees, as Swade gives (p. 161). Our gear and link readings give 83.2 and 85.7. With 83.2 the arm still leans on the wheel
  when the lock centres it, and it jams.
- The delays of 3 to 5 degrees we invented earlier are gone. Babbage's own cams had them.

Still ours or borrowed: the arm strokes from Swade, the half-turn borrowing, 0.12 mm off the sector teeth, resting unevenness under 5 percent
of a lifting stroke counted as rest.

## Setting one shaft wrong (`cams_broken.mjs`, browser engine)

- At 6 degrees early or late, 10 of 16 faults are caught on four sums. Both locks, the drive arm and the restoring arm are caught both ways.
- Not caught at 6 degrees: sector lift early, levers late, figure wheel lift either way, lever reset either way.
- Pushed further over two turns, these fail too: sector lift 12 early, figure wheel lift 12 either way, lever reset 30 late. So these have slack.
- Lever reset 30 early still passes. We do not know its limit.
- Levers dropping 20 late still pass, for a reason: the carry arms go round twice. On 199 + 1 the carry missed on the first
  pass is made on the second, at 137.75 degrees. Dropped at 150, after both passes, the carry is lost and the wheels read 190.
