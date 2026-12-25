# What holds it up?

Four questions about every solid of the engine, asked of the shapes that the web page itself draws. The programs don't know what a part is for. They only see 4,588 solids and where each one stands.

1. **What holds it up?** Two pieces count as joined when their surfaces come within 1 mm of each other. Everything has to hang together with the base rails.
2. **Is there something in every hole?** 6,703 round holes are looked into.
3. **Does it run into anything?** Every pair of solids, at 49 moments of two turns, deeper than 0.3 mm.
4. **Is any shape inside out?**

```
node check.mjs
```

It needs Node and the .NET 9 SDK, and takes three to four minutes. It ends with `right` or `WRONG` and the reason.

`joints.tsv` lists the 244 pairs of names that share space on purpose, such as a shaft in its wheel or a screw in its thread. Each pair was looked at once. Only pairs that aren't in the list count as wrong. Fifteen holes are open on purpose; `check.mjs` names them.

Two engines are broken on purpose, and must be caught:

| Command | What it has to find |
|---|---|
| `LEAVE='^stop_rail$' node check.mjs` | without the rails, 210 reset stops hang in the air |
| `PUSH='^zero_bar$:0,3,0' ONLY='^zero_bar$' node check.mjs` | a bar moved by 3 mm runs into its guide |

## What it can't tell

- It looks at 49 moments, not at every step between. The page's own tests (`clear_test.mjs`, `printer_clear.mjs`) look more closely at the moving parts.
- "Joined" means touching. It doesn't say that a joint is strong enough, or that it could be put together.
- It knows nothing of force, friction or wear.

## What it found

On 25 December 2026 the first run named 220 groups of parts with nothing to hold them: all reset stops, the zero stops of all eight columns, a rack guide of the results column and the trough of the stop weight. Babbage draws what carries them. See `plan/docs/de2-whats-left.md`.

| File | |
|---|---|
| `dump.mjs` | writes down every solid and where it stands |
| `held.cs` | the first three questions; the head of the file says how to ask them one by one |
| `inside_out.mjs` | the fourth |
