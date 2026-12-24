# Latch, lock and reset: the full carry cycle (t-125)

Outlines: `outlines2.py`, check image `outlines2-check.png`. Tests: `latch_test.py`, `cycle.py`, `no_carry.py`.
Codex's blind second reading is compared in `two-column.md`.

| Test | Result | Expected |
|---|---|---|
| Notches the sprung latch settles into | -0.1, 4.6, 16.7, 28.1 deg | drawn: 0, 4.8, 16.8, 28.1 |
| Lock on a misplaced wheel | centres it to 0.03-0.12 deg from errors up to about 3.3 deg (corrected; see two-column.md) | Swade: jams beyond 2.25 deg |
| Lock on a wheel further out than that | jams | jams |
| Reset: shaft turns Babbage's 17 deg against the reset stop | lever returns to its first notch | same |
| Full cycle, 9 to 0 below | upper wheel carried 9.17 deg, lock centres it at 8.97 | 9 |
| Control: 3 to 4 below, no carry due | upper wheel does not move | same |
| Overlap of any two bodies, 159 frames | at most 0.28 mm3, at touching faces | none |

The first lock test failed at every angle because its rule did not let the wedge rest on both teeth. The rule
now accepts the lock only when opposite faces stop it and the tip is inside a gap.

## Limits

- The lock is more forgiving than Swade's 2.25 deg because the tooth corners are drawn rounded (see `two-column.md`).
- Friction holds a lever part-way between notches in real metal; here only the notches count.
- Inferred, not drawn: the lock's height and its 5.35 mm withdrawal, the spring's strength, the height split between
  the spring case and latch.
- The crank's motions are scripted: lower wheel, lock, shaft lift and turn, carry shaft.
- Simplified: the spring is not modelled, the case's lower ledge is left out, and the reset stop's mounting is cut off.
