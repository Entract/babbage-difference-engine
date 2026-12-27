# Babbage's Difference Engine No. 2, read from his drawings

![The whole engine, computer model](site/img/card.jpg)

Charles Babbage designed Difference Engine No. 2 between 1846 and 1849, to work out tables of numbers and print them. He never saw it built. This is a working simulation of it: the parts push each other, and that does the adding. Claude, an AI model, made it by measuring the parts on scans of Babbage's own drawings.

Building it is Guy Entract's personal benchmark for new AI models. It combines spatial understanding, because the drawings can't simply be traced and have to be interpreted, modelling fidelity and managing a long project. Claude Opus 5.6 is the first to make the engine add. It isn't a strict comparison: the earlier tries were shorter, and this one was warned about their mistakes.

**[Turn it in your browser](https://guyentract.com/babbage/)** · [Watch the film](https://youtu.be/dzcNkyfSFrs) · [Stand in front of it, on a screen or in VR](https://guyentract.com/babbage/vr.html) · [Try to break it](https://guyentract.com/babbage/workshop.html) · [How it was made and checked](https://guyentract.com/babbage/making.html)

The program isn't given the sum. It moves the crank a quarter of a degree at a time, finds where the adding parts touch and works out what they push. The answer is read from where the wheels stop. File off the nibs that start a carry, and 199 plus 1 gives 190.

The page that shows the engine at its real size plays back forty turns, worked out the same way beforehand. All 248 wheels take too long to work out while you watch in a headset. Round the engine stands a small museum: Babbage's portrait and a bust, his drawings, a small engine that works out 199 plus 1, and six parts to pick up.

## What it doesn't show

- **That a real one would run.** There is no friction, force or wear in the model. The Science Museum in London has built this engine for real.
- **That the drawings were enough.** The model leans heavily on the museum's published account of the engine. Some shapes were adjusted until they ran, and small errors in the parts can jam it.
- **Every part.** The museum's account names 323 parts that Babbage drew or may have drawn. Nine of them are missing here and 12 are simplified. The [parts list](https://guyentract.com/babbage/register.html) says which.

If you know this engine and see something wrong, please open an issue.

## What's here

| Folder | What it holds |
|---|---|
| `site/` | The web pages, the engine they run and its tests. There's nothing to build |
| `site/*.json` | The traced shapes, their heights and their timing |
| `readings/` | How two AI models measured the drawings: their notes, outlines and scripts, and a comparison. Astra 6.3 read the sheets without seeing Claude's readings. Claude had read notes on the earlier attempts first |
| `readings/claude/held/` | A test that asks of every solid part what holds it up |
| `readings/claude/render/walk/` | The scripts that make the data for the page at real size |
| [`model/difference-engine-no-2.glb`](model/difference-engine-no-2.glb) | The whole engine as one 3D file, 17 MB, in metres, with named parts. For Blender and other 3D programs. It doesn't move |
| [`model/babbage-bust.glb`](model/babbage-bust.glb) | The plaster bust of Babbage from the museum room, 0.6 MB. Claude modelled it for that room. The face follows a photograph of 1860; the profile, the back of the head and the shoulders are guessed |

The recorded narration isn't included. Without it, the story shows its words as captions, but the signs in the museum room do nothing, and the small engine there stands still. Pictures that show pieces of the museum's scans are left out too, so some links in the notes lead nowhere. The scripts that measure the drawings need the scans from the museum's [collection site](https://collection.sciencemuseumgroup.org.uk/).

## Run it on your computer

You need Python for the small web server, and Node 18 or later for the rest.

```
node get-pictures.mjs      # the museum's twelve pictures, from the live site; the museum room needs them
python site/serve.py       # then open http://127.0.0.1:8171/
```

## Tests

Each test runs on its own, and its first line says what it asks. Some take `i/n`, so a long one can be split across several processes.

```
cd site
node stress_test.mjs pairs 0/49    # about 200 of all 10,000 two-figure sums
node metal_test.mjs                # damaged engines must go wrong in the expected way
node columns_test.mjs 0/8          # up to eight columns of 31 figures, against ordinary arithmetic
```

`blind.py` is a second engine, written separately. It knows nothing of digits or carrying, only that two solids can't share a space. `blind.py`, `overlap_check.py` and `tracing_error.py` need `numpy` and `shapely`.

One more test looks for parts that hang in the air, empty holes and parts that run into each other. It also needs the .NET 9 SDK, and takes a few minutes.

```
cd readings/claude/render && npm install
cd ../held && node check.mjs
```

The notes and comments use the folder names of the original project: `artifacts/de2-clean/web` is `site/` here, and `plan/sources/de2/clean` is `readings/`. Other files they mention aren't included. The programs for the corner with the Analytical Engine (`next*.mjs` and `next*.py` in `readings/claude/render/walk/`) need some of those, so they can't be run from this repository.

## Who made it

Built with Claude Opus 5.6 at medium effort, in Claude Code, and checked with the same model at xhigh effort. Astra 6.3, in Codex, read the adding parts and most of the cams again without seeing the first readings, and corrected some of them. Guy Entract set the benchmark, directed the work and looked over the model as it grew. Alepou, planning software of Guy's own, kept track of the tasks.

## Licences

- **Code** (`.js`, `.mjs`, `.py`, `.html`, `.css`): [MIT](LICENSE).
- **The 3D models, the traced shapes (`site/*.json`, `site/vr/engine.pack` and `site/vr/show.pack`), the notes and outlines in `readings/`, and the picture above:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), like the scans they were measured from. You can share and change them if you give credit, don't sell them and keep the same licence. The full text is in [LICENSE-CC-BY-NC-SA-4.0.txt](LICENSE-CC-BY-NC-SA-4.0.txt).
- **Third-party files:** three.js in `site/vendor/` is MIT, and the Besley typeface in `site/fonts/` is under the SIL Open Font License. The boards and the plaster in `site/vr/` come from Poly Haven photographs, CC0. The white gloves in the headset (`site/vr/glove.*`) are made from a hand of the WebXR Input Profiles, © 2019 Amazon, [MIT](site/vr/glove-LICENSE.txt). The music, `site/vr/aria.mp4`, is the Aria of Bach's Goldberg Variations played by Kimiko Ishizaka (Open Goldberg Variations, 2012), CC0.

- **Pictures on the walls of the museum room (`site/vr/hang-*`):** the engraved portrait is by Roffe, 1833 (Wellcome Collection, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The museum's engine was photographed by Marcin Wichary, 2006 ([CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)). Both have a caption added. The photograph of 1860, the woodcut and the page of Babbage's memoirs are out of copyright.

- **The corner of the museum room where the Analytical Engine is being built (`site/vr/next*`):** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Its shapes were traced from the plates of *Babbage's Calculating Engines*, 1889, which are out of copyright. The chalk plan on the floor (`site/vr/next-plan.webp`) is made from [ArnoldReinhold's photograph](https://commons.wikimedia.org/wiki/File:Babbage_Analytical_Engine_Plan_1840_CHM.agr.jpg) of the plan of 1840 (Wikimedia Commons, CC BY 4.0), straightened and recoloured.

**Credit:** drawings by Charles Babbage, from the Science Museum Group's Babbage archive. Images © The Board of Trustees of the Science Museum, CC BY-NC-SA 4.0. History, timing and many explanations come from Doron Swade's *Technical Description* of the engine.
