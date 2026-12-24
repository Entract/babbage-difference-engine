# One crank turns the adder (t-126)

`crank.py` takes one input, the crank angle. `timing.py` says where each shaft is at that angle. Everything else moves
only because another part touches it.

## Sources

- **Babbage's table, F/385/1:** 50 units to a cycle, 7.2 degrees each. Read twice, independently.
- **The museum's diagram, 337 X 21** (Swade p. 221): the same cycle in degrees. The engine uses these values.
- **Swade p. 42:** the carry shaft turns twice in each carry. pp. 163-165: it runs 74-178 and 254-358 degrees, then rests.

The two readings (`timing-reading.json`, `../codex/timing.json`) both list 60 movements, never more than one unit apart
when starts and ends are added up. The 15 museum rows and 8 lock movements used here are identical. Babbage's own times and
the museum's differ by 6 degrees at most, in the 13 movements compared.

## Checks (`crank_test.py`, `crank_cycle.py`)

| Check | Result |
|---|---|
| Number tables and single sums, my shapes | 42 of 42 turns right |
| Same, Codex's shapes | 42 of 42 turns right |
| Nine deliberate timing faults | All caught: six jam, three give wrong numbers |
| Two controls (true timing; one carry turn instead of two) | 200, as they should |
| Solids, 125 + 37 three times, every half degree (2,143 positions, 30 bodies) | 162, 199, 236; at most 0.26 mm3 shared |
| Solids, 199 + 1 (715 positions) | 200; at most 0.12 mm3 shared |

The carry arms' starting angle comes from the museum's diagram, which has levers and wheels starting to move at 81 degrees.
Setting the arms 36 degrees behind their drawn position gives exactly that (`carry_phase.py`). As drawn, with no delay, the
first carry begins while the lock is still in. The lock is out at 78, so the margin is 3 degrees. The diagram's end of
carrying, 168 degrees, has not been checked: that needs all 31 digits.

## Mistakes found on the way

- The first set of six faults mostly passed. Two were real gaps: sectors left engaged did not drag the receiving wheel back,
  and a wheel could be driven while its lock was in. The others were weak tests, because the second carry turn repairs a
  missed carry. Both gaps are closed and the tests are harder.
- When the giver's lock centred its wheel, the sector moved but did not nudge the receiver (4.85 mm3 overlap at 70 degrees). Fixed.
- The lock was seated 0.05 mm past first contact. It now stops on contact.
- A tooth could only be pushed one way. It now moves whichever way frees it soonest.

## Ours, not Babbage's or the museum's

- Steady speed within each movement. The real cams' shapes have not been read yet.
- Only half the engine's work: our pair is odd giving to even. The second half-cycle resets it.
- 0.12 mm sector tooth clearance. No friction, force or wear.

**Later correction:** the lock stroke here was 5.4 mm, a guess. It is now 6.2 mm, from A/160, and the late-lock and early-arm faults use 8 degrees. See `lock-stroke.md`.
