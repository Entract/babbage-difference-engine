# Outlines and the paper test (t-124)

**Heights:** Codex's blind heights (`codex/heights.md`) differ from Claude's by at most 0.8 px (0.07 mm) over the 15
features compared. Codex's turn was stopped before it reported, but the file is complete.

**Outlines:** `outlines.py` fits each edge to the ink. Check: `outlines-check.png`. One reader only so far.

**The drawing's own clues agree.** Lever steps from the dotted positions: 4.8, 12.0, 11.3 deg. From the V-notches:
4.8, 12.3, 11.0 deg. Unwarned to carried is 16.8 deg, against Babbage's written 17 deg.

## Push test: each part moves only because another touches it

| Step | Result | Expected from the drawing |
|---|---|---|
| Nib pushes the claw as the wheel goes 9 to 0 | lever 4.80 deg | 4.79 |
| Arm block meets an unwarned lever | never touches | no contact |
| Arm block pushes a warned lever | lever 16.94 deg | 16.77 |
| Horn turns the upper wheel | 8.96 deg (9.12 in the 3D run) | 9.00 |

## Attempts to break it

| Change | Result |
|---|---|
| Wheel turned backwards | Blocks on the claw, as Swade p.38 says |
| Arm turned backwards | Blocks |
| The old mistake, gap modelled as arm | Carries even when no carry is due |
| Lever pivot moved 0.3 mm each way | Still carries, 8.6 to 9.5 deg; the lock must correct the rest |

The first version of the test passed a backwards wheel, because it assumed the lever's direction.
`push_force.py` now checks which way each contact pushes.

## 3D check

`cell.py` gives each outline its measured height and runs 119 frames. Every pair of the eight bodies is
checked in every frame. Largest shared volume: 0.285 mm3, at touching faces.

## Limits

- The digit-9 position only just touches the claw: there is almost no spare clearance.
- Not included: detent lever and spring, figure wheel lock, sector, zero stop, drive arms, supports.
- The lever is held at its notch by the script, not by a detent. Friction and force are not modelled.
- Corners are sharp; fillets are not drawn.
