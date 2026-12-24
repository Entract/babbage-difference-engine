# The recheck of 24 December 2026

Claude Opus 5.6 at xhigh effort, after a build at medium. Numbers behind `plan/docs/de2-field-note.md`, and how to get them again. All commands run in `artifacts/de2-clean/web`.

## Two holes in `engine.js`, closed
1. **Jumping through.** A lever is moved until it is clear, whichever way frees it soonest. A carry arm that met it late could leave it on the wrong side. Now any part that has to move more than 2 degrees in a quarter-degree step (`HOP`) jams: "a part would have to pass through another". Found by a separate Claude session set to look for cheating.
2. **One tooth for all.** Locks and teeth were compared as if the wheel stood at nought. Now at the true angle, with the traced rims of both wheels (`rim_even`, `rim_odd`). An answer is used again at another tooth only after the outline has been laid on itself at all forty places. `exact` turns that saving off.

No sum changed. One tolerance did: carry levers late, +20 before, +1.25 now.

## Stress tests with the closed engine

| Command | Result |
|---|---|
| `stress_test.mjs pairs i/4` | 10,000 of 10,000 sums; 4,500 with a carry |
| `stress_test.mjs full i/4 30` | 120 of 120 turns, 29,760 figures |
| `stress_test.mjs full i/9 12 exact`, i = 5, 6 | 24 of 24 turns, 5,952 figures |
| `stress_test.mjs longest i/2` | Thirty-one nines plus one: carry shaft from 75 to 75.5 degrees works in both halves of the turn. Later than that, the first half gives a **wrong sum without a jam**: the top wheel keeps its nine |
| `stress_test.mjs drift i/3` | Below |
| `stress_test.mjs tracing i/8 DIR` | Below. DIR is made by `tracing_error.py` |

Drift, eight sums of three figures, two turns each, steps of a quarter degree. Every failure was a jam:

| Movement | Early | Late |
|---|---|---|
| Left lock | 0.5 | 0.25 |
| Right lock | 1.25 | 0.5 |
| Sectors up and down | 7.5 | 0.75 |
| Drive arms | 4.5 | 1.25 |
| Restoring arms | 6.25 | 1.25 |
| Carry levers up and down | 3 | 1.25 |
| Right wheels' shaft up and down | 8.25 | 7.25 |
| Carry shaft | 0.25 | 20, the most tried |
| Lever reset | 20, the most tried | 20, the most tried |

Tracing error, five sums each. Every outline grown or shrunk alike, mm: -0.50: jams, -0.40: jams, -0.30: right, -0.25: right, -0.20: right, -0.15: right, -0.10: right, -0.05: right, +0.00: right, +0.02: jams, +0.04: jams, +0.06: jams, +0.08: jams, +0.10: jams, +0.15: jams.

| Random error on each part, mm | Right | Jams | Wrong sum |
|---|---|---|---|
| 0.02 | 49 | 11 | 0 |
| 0.05 | 33 | 27 | 0 |
| 0.10 | 29 | 31 | 0 |
| 0.20 | 16 | 44 | 0 |

## All other tests, run again
64 test runs, some of them parts of one test: 38 must pass and do, 26 are broken on purpose and fail. `teeth_test.mjs wrong` showed the fault but ended as if all were well; it now ends with an error.
`clear_test.mjs`: nothing new touches, except parts of one shaft.

## Ink check (`ink_check.py`, `ink-check.json`)
740 outlines on 10 sheets, 694 of them traced rather than worked out. Share of the edge within a third of a millimetre of ink, then the same with the outline moved 1 mm: adding parts 96.0 and 43.3 %; cams he drew 95.4 and 40.7 %; all 85.7 and 36.3 %. It can't tell which side of a line is metal, and faint sheets score low (A/168: 72 %). The printer's outlines are not covered.
Found: rod 4X traced 3.6 mm too wide (179 px, 137 on the ink). Put right in `lock_links.py`.

## Parts (`parts_map.py`)
436 parts named in Swade's description, each set against the model. The first look found the carry shaft's sprung roller missing (6J, 4G, 3S, 2D on A/159, A/160, A/165). Built in `detent.js`; `detent_test.mjs [round|far]`.
Sizes put right from A/159 and A/165: carry wheel and pinion 17.8 mm thick (we had 12.7), long carry shaft 14.1 mm radius (12), carry wheel 12.6 mm further along.
