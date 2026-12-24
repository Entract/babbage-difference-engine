# The lock's stroke, and a wrong claim put right (t-127)

We said the traced locks had to come 1 degree of crank later than read, or the adder jammed. **They do not.** Two causes, both ours:

1. **A guessed distance.** The model withdrew the lock 5.4 mm. A/160 draws the lock's lower pin in (solid) and out (dashed): 71.85 px apart
   sideways, 6.20 mm (Codex; Claude measured 71 px by eye after opening Codex's file, so that is a check and not a blind reading). The vertical move is .60 inch,
   the figure written on the lock in A/161. The tip crosses about 1.6 mm of clear air before it reaches the teeth.
2. **False jams in our program.**
   - A lock could turn a wheel at most 0.35 degrees in one step. Near the end of its stroke it needs about 0.5.
   - A drive pushing a wheel the same way as the lock was called a jam.
   - A push of 0.05 degrees, the smallest step the program takes, was called a jam.

The program fix alone is enough: with the old 5.4 mm, the locks also work as read. The drawn stroke is used because it is Babbage's.

## Did the fix just make the test easier?

- 11 of 11 original checks behaved as before with the old stroke. On Babbage's cams the same 10 of 16 faults are caught as before.
- Babbage's restoring cams with the museum's locks still jam.
- With the drawn stroke, two old faults no longer fail: lock 5 degrees late, and carry arms 5 degrees early. The lock's tip leaves the teeth before the
  lock stops moving. At 6 degrees the late lock jams. Both tests now use 8 degrees.
- A pushed wheel can lag by up to 0.05 degrees (0.04 mm) at a lock without a jam. It cannot build up.

The lock is taken to slide in proportion to its follower. Codex's lever calculation differs from that by about 0.01 mm.
