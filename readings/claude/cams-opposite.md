# The seven opposite cam pairs (t-127)

The separate cam plans draw one pair of each kind. For the other seven the adder uses the drawn pair, turned half a turn. Is that right?

**Yes, as far as the papers can show. The exact start angles of these cams are not drawn anywhere we have read.**

1. **Babbage's own table, F/385/1.** It lists 60 movements, 30 even and 30 odd. In Claude's reading every even one has an odd partner exactly 25 units
   (half a turn) away, and so have the lock marks. In Codex's reading 26 are exact and none differs by
   more than a quarter of a unit (1.8 degrees). The table is written in whole units of 7.2 degrees, so it cannot settle single degrees.
2. **The pieces of cam on A/159.** Only the rising edge beside each follower is drawn (`cam_opp.py`, `../codex/outlines-cams-opposite.md`). For the 12 cams
   Codex could identify, the stroke lasts as long as its partner's within 0.6 degrees; 18A differs by 1.0. Claude checked the break points of
   5A, 6A, 1A, 2A, 14A, 11A and 16A on the unrolled sheet by eye: within about 0.2 degrees. A/159 draws each piece about to move its own follower, so the sheet has no single crank
   position and gives no start angles. 9A, 12A and 19A cannot be made out.
3. **The adder.** One borrowed shaft moved at a time, four sums (`cams_broken.mjs 0/1 borrowed`, whole degrees up to 5):

| Borrowed shaft | Works from | to |
|---|---|---|
| Left column's locks | 0 | 1 late |
| Drive arm | 2 early | 0 |
| Restoring arm | 3 early | 1 late |
| Figure wheel lift | 5 early or more | 5 late or more |

So a half turn works, and for three of the four little else does. That fits, but it is not a measurement of those cams.

**Later correction (t-130):** the half turn holds for the times of all seven pairs, but not for the shapes of 1A, 2A, 5A and 6A. See `cam-stack.md`.

## 9A against 10A

A/159 shows the same follower arm as A/168, within 2 px. The clash of about 5 degrees near crank 1 stays (Codex: 4.9 on A/168's arm, 5.1 on A/159's).
A/159 does not draw the two rims at that moment.

**Explained, 24 December 2026 (`roller_clash.py`).** Only the sectors' pairs, this one and its twin 11A/12A, have a roller; here it rides on 10A. Squeeze at each step, degrees of follower:

| | drop, crank 1 | half lift, 72 | full lift, 185 |
|---|---|---|---|
| As drawn, roller 15.1 mm | 4.9 | 0.0 | 0.1 |
| Foot of 4 mm radius | 1.7 | 0 | 0 |
| Foot of 1.5 mm radius | 1.0 | 0 | 0 |
| 9A turned 2 degrees back | 1.6 | 1.9 | 1.7 |
| 9A turned 4 degrees back | 0.2 | 3.8 | 3.2 |

Most likely his slip: the step was laid out as for a sliding foot. About one degree is left over.
