# Parked jobs, root cause: the arc and the puddle's light through the lens (step 9, 19 Dec, night)

Five parked jobs: light from heat (6, Shad 6 to 7.5), a real lens and eye (3), the arc and the pool as a mirror (M2 and M5, 5), the engine's root through the lens (C1, 6), and the bead cooling behind the arc (M8 job 1, 3). No code was changed and nothing was rendered for these notes. I looked at the pairs and the real frames and read `play/weldfx.js` and `lab/weld.html`. I also measured the existing stills with a small image probe (`probe.py` in this session's scratchpad; how it measures is under "How the numbers were taken" at the end).

Words used below:
- **Lune**: the crescent shape you get when one disc is partly covered by another disc set a little off it.
- **Clip**: a camera pixel can't go brighter than full white. Everything over that reads as the same flat white.
- **HDR**: the picture before the final pass, in real brightness, with no top limit.
- **Soft edge**: the width of the grey band between the clipped white and the dark, as a share of the crescent's thickness.

The real frames, measured (4fuSXbIuuiU at 115, 120, 155 and 160 s; i7lxXL1ydFA at 95 s; SgLNm3KNdJI at 70 s):
- The clipped white is one lune. Its thickness over its length is 0.21 to 0.52 (typically about 0.35).
- Its soft edge is 0.09 to 0.27 of its thickness. That's crisp.
- The glow round it covers 1.3 to 6 times the white's area. It's orange to pink, red over green 0.9 to 1.4.
- 72 to 84% of the frame is near black.
- By eye, the lune is about 1 to 1.2 rod widths long. Its tips taper to points, and it wraps about 120 to 150 degrees of the rod's end.

## 1. Light from heat (Shad's step 1; parked at 6, Shad 6 to 7.5)

### The 8 (traits)
Against 4fuSXbIuuiU at 115 s:
- one clipped lune at the rod's far edge, about 0.3 rod widths thick and about 1 rod width long, with tapered tips;
- a crisp edge (soft edge 0.2 or less);
- a faint blue-white fringe on the lune;
- orange glow along the joint line only, smooth, no rim, a few tiny glints;
- the frame near black;
- in motion, the white flickers and the glints slide. That motion is Shad's "liquidness".

### The gaps (biggest named)
Try 4 (`light1_after4.jpg`):
- The lune is the right thickness, but it is long. Thickness over length is 0.19. It runs on as tails along the rod's underside, about 1.6 rod widths in all.
- **Biggest gap: the white's shape and edge.** The soft edge is 0.49, about 3 times the real one. The inside of the white is streaky.
- The glow is about right in amount and colour (5.3 times the white's area; red over green 1.35). But it's a round fan round the tip, with a lumpy rim.
- There's grey haze on the groove walls beside the rod.
- There are no glints.

### Why
- Why is the white long and streaky? It is three things added together:
  - the arc's column, drawn as a Gaussian that flares at the work to a radius of 2.3 to 2.6 mm at 90 A (1.4 times the heat's spread). That's at or past the rod's own 2.25 mm radius, so it wraps round the rod;
  - the arc mirrored in the pool, whose surface normals come from the engine's 0.25 mm grid;
  - glare.
- Why is the edge soft?
  - A Gaussian has a long tail, so its clipped size grows with exposure, as sigma times the square root of (2 ln k), where k is how far the core is over white.
  - The final pass is a film curve (ACES) that reaches full white only at about 12 times the white. A camera clips at about 1 to 1.5 times.
- Why didn't four tries fix it? Each try tuned the last stage: the white (300, 180), roughness (0.15), glare, and the column's width (times 0.7, "tuned against the frames").
- Category: wrong physics model (the column's light profile), plus a rendering model that isn't a camera, plus technique (the same knobs polished each try).

### The real thing
- A plasma's light collapses steeply below about 5,000 K. Iron vapour's emission rises sharply with temperature ([radiative properties of iron-bearing arcs](https://pmc.ncbi.nlm.nih.gov/articles/PMC9504148)).
- So a real column has a hard luminous edge. Its clipped size hardly depends on the exposure.
- The lune is parallax: a compact bright disc (the column, and the crater it digs) under the rod's end, seen past the rod at an angle.
  - Its thickness is about the depth of the light below the rod's end times the sine of the view angle. For 2 mm at 40 degrees that's 1.3 mm, which is 0.28 of a 4.5 mm rod. That matches what was measured.
  - Its tips taper only if the disc is no wider than the rod.
  - Fill passes show the same lune (i7lxXL1ydFA at 270 and 310 s), so it doesn't need a keyhole.
- A camera holds about 1,000 to 1 ([Xiris](https://blog.xiris.com/blog/bid/258666/why-weld-cameras-need-high-dynamic-range-imaging); [The Fabricator](https://www.thefabricator.com/thefabricator/article/arcwelding/weld-monitoring-with-cameras-then-and-now)). The arc sits 25 to 100 times over any exposure that shows the pool, so it clips flat with a hard boundary.
- Liquid steel is a true mirror. Weld-pool shape sensors depend on it ([Kovacevic and Zhang](https://scholars.uky.edu/en/publications/sensing-free-surface-of-arc-weld-pool-using-specular-reflection-p/)).
  - A smooth pool sends the arc to the eye only where it faces it.
  - Small convex bumps (slag islands, freezing ripples) each show a tiny point image of the arc. That's the glitter at the pool's tail in 4fuSXbIuuiU at 155 s.

### Are these the right questions?
Partly.
- "Is it thin?" was asked. "Is its edge hard, and does its size stay put when the exposure changes?" wasn't.
- Liquidness is motion, so a still can't grade it. Grade a 2 to 3 s clip beside the real 4fuSXbIuuiU 115 s clip, which we already have (73 frames).
- 4fuSXbIuuiU is a 6G test at 85 A on a 1/8 rod. That's most likely an uphill root with the rod pushed in. The game is a downhill drag root.
- So also grade against a downhill reference. i7lxXL1ydFA at 80 and 95 s is a 5/32 rod, downhill at 45 degrees.

### Smallest change and predicted score
Two physics changes, shared with jobs 2 to 4:
- An honest camera: a hard clip with a short knee, done per colour channel, metered on its own clipped picture (see "Shared causes", S1).
- The column's light from a temperature profile with a steep edge in place of a tuned Gaussian (S2).

Predicted: judge 7, Shad about 8. Liquidness to 8 needs S3's glints, graded as a clip.

### How to test it
- Use `obs=camera` with the camera about 350 to 400 mm from the arc and a narrow lens framing about 18 mm (not the lab's 35 mm, 30 degree view).
- Match the rod's angle on screen to the frame.
- Check the numbers first:
  - thickness over length 0.25 or more;
  - soft edge 0.2 or less;
  - the lune's thickness changes less than 20% when the white is doubled.
- Then the judge.

## 2. A real lens and eye (Shad's step 2, twin M3; parked at 3)

### The 8 (traits)
The same moment at shades 9, 10, 11 and 13:
- every brightness drops 2.68 times per shade before the eye adjusts;
- the arc stays white at every shade (still about 720 cd/m2 at 13);
- the arc-lit bevels and the joint ahead show at 9, are faint at 10, and are gone by 11 to 12;
- the pool is readable to about 12; at 13 only its core shows (Shad's doc, 1.6, table);
- glare is only a tight halo.

### The gaps (biggest named)
- Try 4: no pixel clips white at any shade (probe). The eye's white was raised to the arc, so shades 9 to 13 look alike.
- Tries 1 and 2 (the eye metering the puddle) had a white arc. The arc-lit bevels were gone by 11. At 13 a dim but whole pool was left, a little more than the table's "core only".
- **Biggest gap: the test itself.** The REAL panel is four frames of one video through one unknown lens, set beside shades 9, 10, 11 and 13 as if they were a shade sweep.
  - By chance they darken from 115 s (orange pool) to 160 s (a bare lune), because the camera's exposure changed between those moments.
  - So the judge read 160 s as "shade 13" and wanted our shade 13 to be a bare lune.

### Why
- Why 3, 3, 3, 3 whatever changed? The judge had no shade sweep to compare with. So it graded each panel's crescent and pool, which this job didn't touch. That's M2 and M5's work. Category: **the judge measuring the wrong thing** (wrong reference).
- Why did try 4 flatten the shades? It made the eye adapt fully to its view round the arc, read from the unclipped HDR picture.
  - The arc's huge value sets the white. Dimming everything by 2.68 and adapting again cancels out.
  - The doc's line "the pupil and retina settle to the bright arc" is a misunderstanding of the real process.
  - Pupil size follows luminance times the field's area ([Watson and Yellott 2012](https://humansystems.arc.nasa.gov/publications/watson_formula_pupilsize.pdf)). The arc is about 0.4 by 0.15 degrees.
  - The retina adapts spot by spot. So the arc saturates its own spot and stays white; it doesn't turn the rest down in proportion.
- A camera with auto exposure undoes the shade almost completely. Footage can't show this job's behaviour at all.

### The real thing
- Shade transmittance is 10^(-3(S-1)/7) (the standard).
- [AWS](https://www.aws.org/magazines-and-media/welding-digest/wd-nov-2025--complete-welding-lens-shade-chart--safety-guide-for-eye-protection/) gives shade 10 to 12 for stick welding at 60 to 160 A.
- I found no footage of one weld through several shades (searched 19 Dec).
- At these levels the eye is part way through its adjustment and adapts spot by spot (Ferwerda's cone curve, already in the code).

### Are these the right questions?
No. "Does it look like this camera frame?" can't test a lens. The right question is "does each shade show what the table says, with the arc white at every shade?", and in the end "is this what Shad sees at shade 10 and at 12?"

### Smallest change and predicted score
- Change the test first (no code): the judge gets the four shades and the doc's table of what each should show, not camera frames.
- Code: the eye's adjustment from its view after each spot saturates. The arc counts as at most "white" toward the adjustment, as a camera's clipped pixel does (S1).
  - That brings back tries 1 to 3's behaviour: a white arc, and the pool dimming with each shade.
  - The floor then needs checking against the table: at 13, only the core.
- Predicted: 7 from a judge with the table. 8 only from Shad's own memory of the hood; footage can't give it.

### How to test it
- Same run, same moment, shades 9, 10, 11, 12, 13.
- Numbers first (`node tests/check_lens.js` already covers 2.68 a shade and the table).
- Then the judge with the table, then Shad: "shade 10 and 12: which matches your hood?"

## 3. The arc and the pool as a mirror (twin M2 and M5; parked at 5)

### The 8 (traits)
4fuSXbIuuiU at 115 to 160 s:
- one crisp blue-white lune hugging the rod's far edge (thickness over length about 0.35, soft edge 0.2 or less, tips tapered);
- the pool beyond mostly dim: a pink to orange patch and tiny moving glints;
- no flat orange fan, no dotted rim;
- a faint halo allowed (camera footage has one).

### The gaps (biggest named)
Try 4 (`m25_after4.jpg`):
- thickness over length 0.19 to 0.23: a long C with tails, about 200 degrees round the rod;
- soft edge 0.28 to 0.29 (real 0.09 to 0.18);
- warm white, no blue fringe;
- a flat orange fan with a dotted rim;
- the glow's area is fine (2.0 to 2.4 times the white).

**Biggest gap: the C with tails** (the shape, not the thickness).

### Why
- Why a C and not a lune? The bright source is wider than the rod:
  - the column flares to 2 times the heat's spread times 0.7 (a radius of 2.3 to 2.6 mm at 90 A, against the rod's 2.25);
  - the column is a Gaussian, so its clipped size grows with exposure;
  - the arc mirrored in the pool's grid-scale facets adds streaks beside the rod.
- Why warm? The arc is drawn as a 6,500 K white body, under a film curve. A hard clip done per colour channel on a bluish arc leaves a cyan rim for free: red falls under the clip first.
- Why the dotted rim? Single 0.25 mm slag cells and stepped groove edges are drawn one vertex per column and catch the arc.
- Why the judges argued about the glow: the reference is a camera, and lens flare is the camera's own.
- Categories:
  - wrong physics model (the column's profile and width);
  - rendering limit (grid-scale normals and slag);
  - wrong observer (the eye at 40 cm graded against a camera).

### The real thing
- As in job 1: steep plasma edge, the lune as parallax, the pool as a true mirror.
- The arc's light is lines of iron (blue-green), hydrogen (486 and 434 nm blue, 656 nm red) and sodium (589 nm).
- Real lunes read white with a cyan rim.

### Are these the right questions?
Mostly. But "mirror" was taken as the pool sending the arc all over. Real pools show the arc mainly in the crater by the rod and as point glints elsewhere. The question should be "where does the pool face the arc and the camera at once?", which a render with the reflection alone answers.

### Smallest change and predicted score
- First, find which term draws the tails. Three renders with switches the lab already has: the column only (`mirror=0`, `lf0=0`), the reflection only (`bell=0`), and the arc's light on the steel only (`dbg=3`).
- Then S2: the column's light from a temperature profile, its radius from the current, no flare past the rod. Plus S1.
- Predicted: 6.5 to 7. With S3 (glints in place of the flat fan, slag drawn as a film): 8 possible.

### How to test it
- As in job 1: camera at 350 to 400 mm, `obs=camera`, the same four moments.
- Numbers: lune thickness over length, soft edge, how far round the rod it wraps (target 150 degrees or less), red over green at the rim.
- Then the judge.

## 4. The engine's root through the lens (Stage C1; parked at 6)

### The 8 (traits)
4fuSXbIuuiU at 155 s: a thin crisp lune; a bright red-orange pool with the keyhole showing inside the lune; a tight glow.

### The gaps (biggest named)
Try 4 (`c1_after4.jpg`):
- the white is small and very soft (soft edge 0.89 of its thickness);
- a pink-brown haze covers 10 times the white's area;
- no keyhole.

**Biggest gap: the softness.**

### Why
- Its four tries set knobs by eye: a plasma layer's share, the camera's near-infrared share, glare 0.06, roughness 0.35.
- Step 1 replaced every one of those knobs with physics. Shad himself said it would be graded again at step 2.
- So C1 is the same picture as jobs 1 and 3 (same code path, same reference frame).
- Its one extra trait, the keyhole inside the lune, needs the engine's keyhole, which is parked.
- Category: technique (hand-set knobs, since superseded), plus engine limit (no keyhole).

### The real thing
- On a pushed 6010 root the arc burns down in the keyhole: "a tiny keyhole behind the rod", and the arc and sparks "disappear into the pipe" ([weldingtipsandtricks, pipe rooting in 6010](https://www.weldingtipsandtricks.com/pipe-rooting-in-6010.html)).
- The engine's root opens no keyhole (`research/weldphys_design.md`, "M5's keyhole").

### Are these the right questions?
Not as its own job any more. Grading C1 separately double-counts jobs 1 and 3.

### Smallest change and predicted score
- Close C1 into job 3: one render graded against 4fuSXbIuuiU at 155 s counts for both.
- Predicted: whatever job 3 scores (6.5 to 7) without a keyhole. 8 needs the keyhole notch, the engine's work.

### How to test it
As job 3, with 4fuSXbIuuiU at 155 s as the real frame. The keyhole is checked only once the engine opens one.

## 5. The bead cooling behind the arc (twin M8 job 1; parked at 3)

### The 8 (traits)
i7lxXL1ydFA at 95 s:
- a small clipped white pool, about one rod across, with a yellow-orange middle;
- the rod's end just ahead of it, hiding little;
- behind it, a narrow dull cherry-red stripe in the groove, smooth with no visible ripples, fading out in 2 to 3 rod widths;
- the bevel faces dim grey and the plate's top black;
- a few white glints at the pool's tail.

### The gaps (biggest named)
Try 4 (`m8_bead_after4.jpg`):
- the rod's dark body sits on the pool. The white is about 0.4 of the real white's area at the same frame size, and very soft (soft edge 0.98).
- a bright grey strip of steel with hard straight edges (the lab draws only plus or minus `xhalf` of steel);
- grey ladder ripples (the bead's crests poking through the slag, lit by the arc);
- an orange to red spot by the rod.

**Biggest gap: the missing white puddle.**

### Why
- Why is the white missing?
  - The view: the camera is nearly overhead (el 80) and the rod has the lab's default 15 degree drag, so it points almost at the camera and covers the pool. In the reference the camera sits above the rod's line, so the tip shows just ahead of the pool and the bead runs away beyond it.
  - The exposure was metered on the unclipped HDR view round the arc, so what's left of the arc pulls the white up and nothing clips.
- Why the ladder? The slag film is drawn cell by cell. Where it's thin, metal crests show and catch the arc at grazing angles. Real molten slag is one glassy film over the hot bead.
- Why orange, not dull red? It depends on the exposure. At the fixed white of 25 cd/m2 (try 3), slag at 1,700 K reads orange. A camera exposing for a clipped pool would show it dull red.
- Categories: wrong view (main); camera model (S1); rendering limits (window edges, cell-by-cell slag).

### The real thing
- Steel at 1,200 K is about 1,000 times dimmer than the pool's 1,780 K edge. So through shade 10 the bead goes dark within a second or two (Shad's doc, 1.9).
- weldingtipsandtricks' page for this clip: a 5/32 rod at 125 to 130 A, downhill at 45 degrees, 1/16 gap and land.

### Are these the right questions?
- This job's subject, the trailing glow, can't be graded while the pool is hidden. The judges grade the missing puddle first, every time.
- Fix the view and the exposure, then ask about the trail.

### Smallest change and predicted score
- Match the view. Measure the rod's direction and foreshortening in the frame, then set the drag angle and `el`, `az` so the tip sits just ahead of the pool on screen.
- Widen `xhalf` past the frame, or let the steel fall dark by the arc's 1/d^2 before the window ends.
- Add S1's camera.
- Predicted: 5 to 6.
- Draw the hot slag as one smooth film over the bead (no crests through it while it's liquid): 7.
- 8 needs the pool's look (jobs 1 and 3).

### How to test it
- The same joint and settings as try 4, with the reference's view and `obs=camera` metered on the clipped picture.
- Numbers: white area within 30% of the real one at the same frame size; trail red over green over 1.5 and fading within 3 rod widths; soft edge 0.3 or less.
- Then the judge.

## Shared causes (fix once, regrade all five)

- **S1. The renders aren't a camera, and the references are.** Category: wrong reference (camera against eye) and rendering model. Fix first: it's cheap and touches all five.
  - (a) The meter reads the unclipped HDR picture, so the arc's 10,000 times drags the exposure down. A camera meters its own clipped sensor: the arc counts as at most white, so the exposure opens until the pool fills the middle greys. The retina does much the same, spot by spot.
  - (b) The final curve is a film curve reaching white only at about 12 times the white. A sensor clips hard, per colour channel, with a short knee.
  - (c) The lab's camera sits 35 mm from the arc with a 30 degree lens. A helmet camera is about 300 to 400 mm away with a narrow lens. The rod looks like a log, and the near groove walls loom large.
  - (d) Several tries graded the eye (40 cm glare, adjustment) against camera footage.
- **S2. The arc's column is a tuned Gaussian that flares past the rod.** Category: wrong physics model.
  - A real plasma has a steep luminous edge, so its clipped size barely moves with exposure.
  - With a Gaussian, every exposure change re-tunes the crescent.
  - That's why the "times 0.7" width kept needing retuning.
- **S3. The pool's fine surface.** Category: rendering and engine grid limit.
  - Grid-scale normals smear the arc into streaks; smoothing them makes the pool matte.
  - Single slag cells show as dots; crests through thin slag show as ladders.
  - Real liquidness is a smooth mirror plus tiny moving glints from small convex features (slag islands, freezing ripples). Each is a point image of the arc, and the engine already knows where they are (`S.sl`, the freezing front).
- **S4. No keyhole** (parked M5). Category: engine limit.
  - It matters for C1's keyhole notch and the buried look of a pushed root.
  - It's not needed for the lune itself, which fill passes show too.
- **S5. Grading.** Category: the judge measuring the wrong thing and wrong references.
  - No shade sweep for the lens job.
  - Liquidness judged from stills.
  - The main reference is most likely an uphill pushed 6G root at 85 A (weldingtipsandtricks' usual 1/8 uphill root setting), while the game is a downhill drag root.
  - M8's view doesn't match its reference.
- **S6. Technique.** Every try tuned the last stage (the white, roughness, glare, width) to one frame. Each later change undid the tuning.

Order:
1. S1 and S5's view and observer, then regrade all five.
2. The attribution renders (job 3), then S2.
3. S3 (glints and slag film), graded as a short clip.
4. S4 with the keyhole work, for C1's last point.

Honest limits:
- The lens job can only reach 8 by Shad's memory.
- C1 needs the engine's keyhole for 8.
- Liquidness needs a clip, not a still.

## How the numbers were taken
- The largest blob where every colour channel is 235 or more.
- Its thickness is twice its deepest point from its edge (a distance transform). Its length is the furthest two points apart.
- The soft edge is the count of pixels within 40 px outside it with brightness 128 to 234, over its perimeter, then over its thickness.
- The glow is non-white pixels with red over 70, within three thicknesses of the white.
- The real frames were measured at 1920 x 1080; ours at their saved size.

## Sources (searched 19 Dec, night)
- weldingtipsandtricks, pipe rooting in 6010 (the arc buried in a pushed root; a tiny keyhole behind the rod): https://www.weldingtipsandtricks.com/pipe-rooting-in-6010.html
- weldingtipsandtricks, a 6G 6010 1/8 uphill root at 85 A (from a search summary; the page wasn't opened): https://www.weldingtipsandtricks.com/stick-welding-carbon-steel-pipe-6g-6010-uphill-root-settings.html
- Xiris, why weld cameras need high dynamic range: https://blog.xiris.com/blog/bid/258666/why-weld-cameras-need-high-dynamic-range-imaging
- The Fabricator, weld monitoring with cameras: https://www.thefabricator.com/thefabricator/article/arcwelding/weld-monitoring-with-cameras-then-and-now
- Kovacevic and Zhang, sensing the weld pool's surface by its mirror reflection: https://scholars.uky.edu/en/publications/sensing-free-surface-of-arc-weld-pool-using-specular-reflection-p/
- Watson and Yellott 2012, pupil size from luminance and field area: https://humansystems.arc.nasa.gov/publications/watson_formula_pupilsize.pdf
- Radiative properties of iron-bearing arc plasmas (emission rising steeply with temperature): https://pmc.ncbi.nlm.nih.gov/articles/PMC9504148
- AWS lens shade chart: https://www.aws.org/magazines-and-media/welding-digest/wd-nov-2025--complete-welding-lens-shade-chart--safety-guide-for-eye-protection/
- The Fabricator, stick electrode basics (the coating's crater concentrates the arc's force): https://www.thefabricator.com/article/arcwelding/stick-electrode-and-welding-basics
- Not found: any footage of one weld through several shades, or high-speed footage of a 6010 arc's column.

## Step 9c: the camera model (20 Dec)

What was built (`play/weldfx.js`, `lab/weld.html`):
- (b) A camera's sensor in place of the film curve (`sensor()` in the final pass, `uKnee`; lab `cammodel=1`, the default with `obs=camera`; `cammodel=0` is the old one, kept for before pictures). Straight up to 0.85 of white, a short shoulder that meets white flat at 1.15, then a hard clip, each colour on its own.
- (a) A camera meter on its own clipped picture, centre-weighted (`C.meterCam`, lab `cammeter=cw`, sigma `cwsig=.15` picture heights). Checked on the real frames first: this meter reads 0.12 to 0.18 on 4fuSXbIuuiU at 120, 155 and 160 s, i7lxXL1ydFA at 95 s and SgLNm3KNdJI at 70 s (about the key, 0.18), where their plain frame mean is only 0.02 to 0.03. **But on our scene it opened the exposure 18 times (white 174 to 9.7 cd/m2) and clipped the pool to white (5 times over), because the rod fills the middle of our picture and our bright area is small.** In the real frames the orange glow sits near middle grey (4fuSXbIuuiU at 115 s: about 0.21 linear), and the old meter (the eye's, round the arc, unclipped) already puts our pool at 0.29 of white. So S1(a) was wrong for us: the old meter stays the default (`cammeter=view`), and the clipped meter is kept only as a switch. Probe: `node`-free, `python -I tests/lab_still.py <name> "--q=..." --evalfile=tests/cam_probe.js` prints the metered picture's levels with and without glare (the glare added almost nothing: the grey steel is lit by the arc itself).
- (c) The hood camera: 375 mm from the arc, a 3.4 degree lens (about 22 mm framed, the rod's end about as wide in the picture as in 4fuSXbIuuiU at 115 s), `obs=camera&fov=3.4&el=40&az=205&roll=180&dist=375`, smoke and spatter off (`smoke=0&spat=0`: their own parked jobs).

The numbers (`python -I tests/lune_probe.py`, a tile of the lab's sheet with `--tile=`):
- Old camera at that view: thickness over length 0.33, soft edge 0.28 (0.57 from a second view, B: `el=45&az=180&roll=200`).
- Sensor clip: thickness over length 0.32, **soft edge 0.15** (B 0.15). Passes (0.2 or less).
- The white doubled (lw 174.5 against 87.25, the light twice): the white's thickness +11% at view A (passes, under 20%), **+25% at view B (fails)**. That's S2, the arc's column as a Gaussian (9d).
- Still off against the real frame: the white is about 0.7 of the real one's size against the rod (len 204 against 305 px at 1080); the glow 2.7 times the white's area against 5.9; the frame 91% near black against 81%.

Light from heat, 9c try 1 (predicted 5, **judged 3**, "same" as before; pair `reports/before_after/pairs/light_from_heat_9c_try1.jpg`, ruler 4fuSXbIuuiU at 115 s): the sensor clip at the hood camera's view (before: the old film curve, same view). The judge: "a thin flat white band, a dull orange blob and a grey, evenly lit pipe, where REAL has a thick, bright, glaring white crescent, a hot orange glow bleeding along the joint, and dark steel". Zoomed side by side (ours against the real 115 s frame): our white is the arc's column seen side on above a flat-topped rod end, a band with a straight lower edge; the real one hugs a rounded rod end seen nearly end on and wraps its far side. Questions for try 2: is the ruler the right process (4fuSXbIuuiU is a 6G uphill root with the rod pushed in; the game is a downhill drag root: S5), and is the exposure right (the view meter reads whatever sits at the arc's root in the picture: from ahead with a 5/32 at 125 A it read 0.8 cd/m2 behind the rod, opened to white 7.4 and clipped the pool 3.5 times over)?

Light from heat, 9c try 2 (predicted 3, **judged 3**, "same"; pair `reports/before_after/pairs/light_from_heat_9c_try2.jpg`): two changes of approach. The ruler is now the downhill root (i7lxXL1ydFA at 95 s, a 5/32 on plate, S5), with the lab on a 5/32 at 125 A seen from behind the bead (`rod=6010-5/32&amps=125&fov=4.5&el=50&az=180&roll=180&dist=375`); and the camera's exposure set by the pool (`cammeter=pool`, the pool's mean at the key, 0.18), because the probe's glow round the white in the real frames measures 0.13 to 0.24 linear. The judge: "a flat, symmetrical, vertical grey tube with a clean white blob at the top", against "an irregular, tilted pool and bead with an orange-yellow glowing core, a ragged white arc flare, and a red-hot bead trailing behind it"; plus "hard rectangular edges and boxy panels" (the lab's steel window ends inside the picture).

What the white is made of (`c9_attrib`, the try 2 view): without the arc's column the white barely changes (1,415 to 1,401 px); without the arc mirrored in the pool it drops to 942; without both, 892. So most of it is the arc's light falling on the pool and the steel right under it, not the column (the column is hidden behind the rod's end from here).

The question that turned it round: is the real pool at middle grey? No. The probe's "glow" is the band round the white, not the pool. The real white covers 0.70 to 1.06% of the frame (4fuSXbIuuiU 115 and 155 s, i7lxXL1ydFA 80 and 95 s): the pool's hot core clips with the arc, and only its cooler edge and the bead behind show orange and red. Held at the key, our pool's white is 0.27% of the frame and the bead behind is far too dark to show (a bead at 1,500 K is about 1/80 of a 2,000 K pool). So S1(a) was right after all: the camera's own clipped meter (`cammeter=cw`) gives 1.3% white at this view (white 9.1 cd/m2 against the pool's 145), thickness over length 0.47 (real 0.52), soft edge 0.16 (real 0.27). That's try 3. Still off by eye: the rod and the walls lit grey all the way down (the fume's fill and the arc on albedo 0.1 steel, at 16 times the exposure), the bead behind dark with glints instead of red, the window's edges.

Light from heat, 9c try 3 (predicted 4, **judged 3**, "better than before: yes"; pair `reports/before_after/pairs/light_from_heat_9c_try3.jpg`; `cammeter=cw`, now the lab's default for the camera): the judge: "a symmetrical, clean vertical rod and pool, a flat orange halo and a bright mid-grey rectangular backdrop and pipe slab that real footage doesn't have ... the grey slab is the worst offender because it reads as a lit rectangle"; the glow too big and soft, no sharp white core, no pool and bead structure.

Next (try 4, the last before parking again): the biggest gap is now the grey slab. Questions to answer first, with renders, before any change: which light makes the rod and the walls grey at this exposure (`fume=0`; `dbg=3`, the arc's light only; the pool's glow), and is each real (the fume's fill is stated with no source; the steel under the arc is drawn albedo 0.1 matte, where a ground bevel is a metal and the arc in a root sits down in the gap and the coating's cup); and the lab's steel window ending inside the picture (`xhalf=`, the window's length) so no slab edges show. Predict before trying.

Light from heat, 9c try 4 (predicted 4, **judged 3**, "better than before: yes, the flat-lit grey slab behind the joint is gone and the surroundings are now dark like the real footage"; pair `reports/before_after/pairs/light_from_heat_9c_try4.jpg`; the same view and ruler as try 3, plus `xhalf=40&ahead=25` so the lab's steel window ends outside the picture).
- Questions asked first, each answered with a render (`concepts/site/out/lab/c9_slab_attrib.jpg`, six views from one run at a fixed white of 9.1 cd/m2; new lab switches `fume=`, `poolgl=` per view): which light paints the slab? Without the fume's fill the rod and the plate go black (rod 12 to 19 of 255, the frame's black 13 to 15); without the pool's glow nothing changes; the arc's direct light lights only the groove's walls near it (187 falling to 30 over 12 mm, as the real bevel's 55 to 132 near its pool). So the slab was the fill alone. Is the fill real? Measured on the real frame (i7lxXL1ydFA 95 s): its rod sits 5 to 8 levels over its black (25 to 30 against 19 to 22), its plate at the black; ours 26 to 49 over. In linear light ours was about 9 times the real.
- Root cause: the fill (`o.fume` .02, stated with no source) took all of the arc's light as reaching the fume, and the fume as aged. Two things the scene already knows say otherwise: the smoke's own rule (fresh fume scatters a tenth of aged fume's, growing as 1 - 0.9 exp(-t / 0.1 s)) puts the fume within the fill's 20 mm reach at 0.04 s old on the plume's 0.5 m/s, so 0.40 of it; and in a root the arc sits down in the vee, so only the share that gets past the groove's two top edges reaches the plume (from the column's middle, half angle atan(xtop / (t - zc)), a share beta / pi: 0.31 here; a flat plate 0.5).
- What changed (`play/weldfx.js`, the fill): times young (0.40) times the groove's share (0.31) = 0.12 of the old fill (`fx.fillShare`; lab `fumeyoung=0` and `fumeesc=0` give the old one). Lab: `ahead=` (the engine's window ahead of the arc), `poolgl=`.
- After: the camera meters its own picture, so it opened from a white of 9.1 to 3.8 cd/m2 and gave some of it back; the rod now sits 10 to 20 levels over the black (about 2.5 times the real in linear light, from 9), the plate at the black. `node tests/check_lens.js` all pass.
- The judge: "a wide, perfectly even white band with a smooth orange halo ringed around a flat-lit grey rod, a glowing collar on a cylinder", where the real is "a small, lopsided, hard white flare off to one side of the pool, with a faint orange pool and bead trailing it, and a rod that has almost disappeared into the dark".

**Light from heat PARKED again at 3 (20 Dec; 9c tries 3, 3, 3, 3; tries 1 to 3 81c15b0, d3940da, fa928dc; try 4 in the commit "light from heat try 4").** What blocks it, in order of size:
1. The flare's shape: an even symmetric band round the rod's end. The real one is small, lopsided and hard, off to one side of the pool: the arc leans and roots to one side (the rod's side angle, the arc wandering), and its column is a hard-edged core, not a Gaussian (S2, 9d). Needs 9d's column and a welder's hand with a side lean and wander in the lab (step 8's `play/pipewelder.js` hand, not the lab's dead-straight rod).
2. The halo: a smooth orange ring all round the white (the pool's edge glow plus the camera's glare). The real pool reads yellow-orange INSIDE the white flare (the arc's light round it, the pool's core showing through), then a red bead trailing behind. That's the M2 and M5 mirror question, and the bead behind too cold to show (the real one glows red for 15 mm or more; ours is dark with glints past about 5 mm: the slag's emissivity on top of it and the engine's cooling, M8 job 1).
3. The view: dead symmetric (the rod straight on, no roll); the ruler's joint runs at about 20 degrees with the rod coming in from one side. Matching the ruler's roll and the rod's side angle is a view change, not physics.
4. The rod: still 2.5 times the real's brightness over black (the camera opens to make up for the darker frame).

## Step 9c: the arc and pool regrade (M2 and M5, with C1; 20 Dec)

The view: the lab's own camera on the rod's line at the hood camera's distance, `obs=camera&fov=3.4&dist=375&up=64&side=43&smoke=0&spat=0&xhalf=40&ahead=25` (about 12 degrees off the rod's axis), 1/8 rod at 90 A; the ruler 4fuSXbIuuiU at 155 s (C1's and this job's).

Attribution first (`concepts/site/out/lab/m25_9c_attrib.jpg`; new per-view lab switch `mirror=`): the column only and no column at all look the same as everything on; the arc's light on the steel only (`dbg=3`) draws the white sliver at the rod's end and the groove's walls lit grey; the old camera (film curve, the eye's meter) about the same.

**Try 1 (the new camera, predicted 4, judged 3, "not better: nearly identical")**; pair `reports/before_after/pairs/arc_pool_9c_try1.jpg` (before: the old camera at the same spot). The judge: the real is "a sharp, clipped blue-white crescent wrapped tightly round the rod's end, with almost nothing else lit"; ours "a soft orange-yellow fuzzy blob above the rod, only a thin white sliver at the tip, and a hard-edged, evenly lit grey groove strip", the rod side on as a black capsule. The numbers (`tests/lune_probe.py`): our white 0.13% of the frame against the real 1.06% (8 times too small), thickness 17.9 px at 22 px a mm (0.8 mm; real 96 px at 60 px a mm, 1.6 mm, a third of the rod), soft edge 1.23 of its thickness (real 0.18), glow 7.2 times the white (real 3.2).

Questions and what the renders said (not graded):
- Is the arc rooted to one side, as the real flares are? No: it roots exactly on the rod's line (tip x 0, root x 0, the root 0.47 mm back along the joint = straight down the axis at 15 degrees' drag). The engine's own switch for a DCEP cathode spot that wanders (`rootJump`, M5's, now lab `rootjump=`) moved this frame's root only 0.33 mm across; the white got no bigger (584 px). Not graded.
- Is the column too narrow (`bellr=` .7, 1, 1.4; `concepts/site/out/lab/m25_9c_width.jpg`)? No effect at all (693, 691, 689 px). **Why: on this drag root the coating's cup rim sits only 0.6 mm above the pool (core tip 1.2 mm up inside the cup, arc 1.8 mm), so the whole column burns inside the cup and the groove;** nothing of it shows from the rod's line. Our white is only the steel just under the rim lit through that 0.6 mm slot.
- The arc's plasma spread over the surface (`plasma=.25`, a stated share, off by default): the white grows 3 times (2,136 px) to the real length (5.2 mm against 4.6) but stays thin (0.8 mm against 1.6; thickness over length 0.15) and soft (0.81).
- A camera 20 degrees off the rod (`up=110&side=75`): little change (840 px).
- Close up, the real crescent (4fuSXbIuuiU 155 s) is the bright space between the rod's dark rounded end and the groove's far wall, blue-white at its top edge, the pink-red pool below it: light filling the groove just past the rim, not a column seen beside the rod.

Root cause, as far as it goes: what a camera sees of a drag root's arc is the plasma leaving the cup, not the column. A 6010's coating makes a strong gas jet (the engine's `gas` .30 of the coating, the cup's exit speed); the plasma leaves under the rim as a wall jet along the steel and the bevels and glows until it cools below about 8,000 K, where its light falls off steeply (radiance rising as about T^10 there): a hard edge at the rim plus the jet's speed times its cooling time. That's S2 (9d) done as physics: the luminous edge from the gas, not a Gaussian or a share.

**Try 2 (20 Dec): the arc's plasma leaving the cup, from sourced numbers (predicted 4, judged 3, "better, slightly")**; pair `reports/before_after/pairs/arc_pool_9c_try2.jpg` (before: try 1's code, re-rendered, 685 white px against try 1's 687). Lab switch `jet=1` (the default; `jet=0` none).
- The model (`play/weldfx.js`, `PJ`, `jetTable`, `jetSet`; the shader's `uJet`): the coating's gas (the engine's own rate, `R.gasM / R.arcOn`, 0.012 g/s at 90 A) leaves the arc's column edge (the bright core, 0.6 mm), spreads out under the cup in a layer as thick as the arc is long, and leaves under the rim through the slot at one speed all round; each part of the layer cools into the steel and the air on its two faces (the slowest conduction mode, pi^2 alpha / h^2), so the distance to fall from T0 to T is (mdot / (pi^2 A)) h^2 times the integral of (cp / k) dT / (T - Tw): no density needed. Radial thinning (R / r) included. Its glow is the gas's emission coefficient at T over the column's, through the layer's thickness, over the core's width.
- Sourced (found by a research helper, readings off published graphs, about +-10% linear, x1.3 log): cp and k of hydrogen at 1 atm (Chen and Wang 2011, IEPC-2011-152, cp from Murphy; used as the slow-cooling bound, since the coating's CO-rich mix has less heat per kg and no tables were found); the emission coefficient of an arc gas with 10% iron vapour through 1 mm (Wang, Cressault et al. 2022, Materials 15:6415: 5 kK 2e7, 7 kK 5e8, 10 kK 2.4e9, 15 kK 1.7e10 W/(m3 sr)), the 10% from the engine's fume against its gas (about half the gas's mass); the column's temperature from Glickstein 1976 (a 100 A, 2 mm TIG arc: 11,000 K at its narrow end, 8,000 K at the other; 10,000 K taken). Stated: the steel under it 2,000 K, iron's emission under 5 kK by its excited levels (4.9 eV fitted). Not found anywhere: a measured stick-arc temperature, a measured stick plasma jet speed, the coating's gas per gram.
- What it gave (`--eval` of `LAB.FX.jet`): the gas reaches the rim at about 5,550 K, with 2% of the column's radiance (still about 20 times the camera's white); **the rim touches both bevel walls** (the slot is 0 over 26 of its 36 points), open only along the groove, 0.8 mm ahead and 0.64 mm behind (slot area 3.2 mm2); so the white reaches about 0.2 to 0.6 mm past the rim, ahead and behind. Measured (`tests/lune_probe.py`): white 685 to 1,064 px (predicted 1,000 to 1,400), thickness 17.9 to 22.1 px (0.8 to 1.0 mm; real 1.6), soft edge 1.24 to 0.86 of the thickness (real 0.18), glow 7.3 to 10.5 times the white (real 3.2).
- The judge: "a faint white rim at the rod's tip, a small step"; still "a diffuse orange plume up the groove" where the real has almost no warm halo, and "the groove faces below the rod lit a flat bright grey" where the real is near black.
- Learned: on a drag root the coating rides both bevels, so the plasma can only leave along the groove, and even on hydrogen's slow-cooling bound it glows white for well under a millimetre. **The plasma leaving the cup is not what makes the real crescent.** Kept on (it's real and sourced), but the crescent has another cause.

**Try 3 (20 Dec): the reference's own weld (predicted 5, judged 4, "better")**; pair `reports/before_after/pairs/arc_pool_9c_try3.jpg`.
- Attribution first (`concepts/site/out/lab/m25_9c_try3_attrib.jpg`, six views from one run at a fixed white, `lw=11.15`): the warm plume up the groove is the metal's own glow (`dbg=4`); the grey walls are the arc's light along the groove (`dbg=3`); the fume's fill adds nothing to speak of; no column and the old sixteen-glint mirror give more white (1,377 px), not less.
- Levels (the whole frame, `concepts/site/out/lab/m25_9c_try2_after.jpg` against the real 115, 155 and 160 s): mean the same (26 against 24 to 26, the camera's meter holds it), white 0.43% against 0.81 to 1.26%, bright but not white (over 120) 3.6% against 1.9 to 2.9%. So the plume and the walls are not separate faults: with a small white, the meter opens up and lifts everything else.
- The question: is ours even the same weld? The reference's description and the welder's own article (weldingtipsandtricks, "6g Root with 6010", https://www.weldingtipsandtricks.com/6g-root.html, and the 6G uphill root settings page): 85 A DCEP, 1/8 6010, gap and land 3/32 in (2.4 mm), 6 in schedule 80 (10.9 mm wall), "rod angle - aim for center of pipe", "a slight whip and pause": the tip held deep in the root opening, moved forward to melt the land, then back into the puddle. No arc length given; taken as the textbook rule, an arc about the core's diameter (3.2 mm), the whip's forward moment.
- The change (the lab only): `amps=85&wall=10.9&gap=2.4&land=2.4&drag=0&g=0,-1,0&v=2&arc=3.2`, the camera framed as tight as the real (18 mm tall at 375 mm: `fov=2.75`) and 6 degrees off the rod's axis from the same bearing as before (`dist=439&el=84&az=24`; the before's `up=64&side=43` at 15 degrees' drag is 6 degrees off the rod, bearing 24). Before: the drag root (90 A, 15 degrees, arc 1.6) at the same framing (`dist=375&up=64&side=43&fov=2.75`). Two lab fixes it needed: the hand's strike lands on the root face for any gap (at 1.2 mm it struck on thin air in a 2.4 mm gap and never lit), and the camera's side for a rod straight up and down (it fell on the rod's axis and looked down the open tube).
- What it gave: the arc at 3.08 mm, 79 A; the rim 0.3 to 2.8 mm over the steel all round (the plasma leaves at about 7,000 K, try 2's model); white 1,231 to 6,200 px (1.2% of the frame; real 1.06%), 1.0 mm thick (real 1.6), 5.9 mm long (real 4.6), soft edge 0.98 to 0.46 (real 0.18), glow 10.5 to 6.9 times the white (real 3.2), the camera's white 11 to 183 cd/m2.
- The judge: "a white-hot rim round the rod's tip with an orange edge, much closer to the real white crescent", but "a thin, even halo traced round the rod's outline", "the orange pool a flat, blotchy sticker", "the groove walls lit evenly mid-grey, where the real is near black"; biggest: the real is "a thick, blown-out, slightly blue-white crescent bulging out on one side of the rod's end".
- Learned: matching the weld (the welder's hand and the fit-up) did more than any drawing change: the crescent comes from the arc's light and plasma escaping a rim lifted off the steel, as on the whip's forward moment. Kept: the lab fixes. The drag root's tighter look is right for the game's downhill drag root, which needs its own ruler (try 4 below, or later).

**Try 4 (20 Dec): the groove walls as bare ground steel (predicted 5, judged 3, "worse")**; pair `reports/before_after/pairs/arc_pool_9c_try4.jpg` (before: try 3's after, `bare=0`, the same 6,200 px).
- The change (`play/weldfx.js`, `uBare`; lab `bare=`): in the arc-lit material the bevel faces and the frozen weld metal drawn as the hood-up view already draws them: a rough metal mirror (iron's reflectance through the engine's oxide film, Airy's sum at 550 nm, about 0.5 bare; roughness .42) with next to no diffuse (.03). The reasoning: from near the rod's axis a vee's wall mirrors the arc toward the camera only near the root, so the walls should fall dark away from the arc.
- What it gave: the crescent as thick as the real (30 to 46 px, 1.0 to 1.5 mm; real 1.6), its edge nearly as crisp (soft edge 0.46 to 0.25; real 0.18), white 6,200 to 5,767 px. But the walls stayed grey: the camera's meter opened up 2.7 times (its white 183 to 67 cd/m2) and lifted them back; the frame's levels moved toward the real (60 to 90 grey 6.5 to 4.6%, real 1.5 to 2.2%; 25 to 40 dark grey 5.5 to 9.1%, real 8.7 to 13.9%; mean 31.7 to 29.7, real 24 to 26) but not enough. New: mirror bands on the walls both sides of the rod, and a bright line where the bevel meets the weld metal (the switch between the two materials).
- The judge: "a soft, even glow onto both sides of the rod and a thin drawn-looking bright ring across the groove walls", worse than try 3's "tighter one-sided rim". Taken back out: `bare=0` is the default; `bare=1` keeps it for later.

**The arc and pool (M2 and M5, with C1): PARKED again at 4 (20 Dec; 9c tries 3, 3, 4, 3; best try 3, 8b3367e; `Desktop\Before-After\Welders-Helper\2026-12-20_PARKED_arc_pool_9c.jpg`; sent to Shad).** What blocks it, and what it would take:
- **One-sided, not a ring.** The real crescent is thick on one side of the rod's end and gone on the other; ours (try 3) is an even halo, because the lab's rod stands straight in and the rim lifts evenly all round. On the real whip the rod moves forward and back and the arc leans with it (and with the cathode spot wandering on DCEP): the slot opens on one side. It needs the whip itself in the hand (the tip moving forward to melt the land and back into the pool, the rod's angle changing with it), graded at the whip's forward moment, not a still hand.
- **The walls too light.** The camera's meter holds the frame's mean, so darkening the walls only opens the exposure. The real has more of the frame in the 25 to 40 dark greys and less in the 60 to 120 greys: its walls are darker against its crescent. Either its walls get less of the arc's light (the arc deep in the root opening, the cup's rim and the pool shading them) or its camera meters differently (a spot or highlight-weighted meter). Untested.
- **The pool a flat sprite.** Its glow is the engine's grid columns drawn one vertex each (S3: the pool's fine surface).
- **The game's own root is a downhill drag root**, tight and dark (try 1 and 2's look): its ruler is the downhill root (i7lxXL1ydFA 95 s), whose view was tried for light from heat; this uphill whip look is for the 6G test, not the game's root.

## Step 9c: the lens against the shade table (job 2, 20 Dec)

**The 8, the gap, the cause** (from job 2 above): the 8 is the shade table's behaviour (the arc white at every shade, everything else 2.68 times dimmer a shade, the joint gone by 11 to 12, the pool's core alone at 13), and the old test couldn't show it (four camera frames set beside four shades). Try 4 of the old job made the eye adapt to the drawn picture round the arc, unclipped, so the arc's huge value could set the white.

**Questions asked:** does an eye let a saturated spot set its whole adjustment? (No: the retina adapts spot by spot, so the arc saturates its own spot.) How big is the field the eye adapts over while it watches the pool? (About 1 degree across: Ward Larson, Rushmeier and Piatko 1997, "A visibility matching tone reproduction operator", foveal adaptation over 1 degree; the lab's old `fovea=1` was a Gaussian's sigma, a field 2.35 degrees across, 16 mm at 40 cm, mostly dark steel.) Is the test the right one? Now the judge gets one run's shades 9 to 13 and the table, not camera frames.

**What changed:**
- `WELDFX.lens.eyeWhite(ob, rgb, wt, cap)`: the eye's white is the self-consistent one, w = whiteFor(La(w)), with each colour of each spot held at cap times w (cap 1: a spot brighter than white adds no more than a white one). One crossing (whiteFor(La(w)) / w only falls), found by halving in log w.
- `C.meterEye` in the composer reads the one-pixel-a-cell float picture (the camera meter's) as cd/m2 and solves it over the fovea's Gaussian.
- The lab: `eyemeter=sat` (the default) with `fovea=` the field's width (FWHM, default 1 degree); `eyemeter=view` is the old way (unclipped, `fovea=` as sigma), kept for before pictures; `eyecap=`.
- `node tests/check_lens.js` gains nine view checks on a drawn view from 40 cm (the arc a 0.6 mm disc, the pool 6 by 9 mm from 2,500 K to 1,780 K, the steel lit only by the arc), all pass: the arc over 5 times white at every shade; every shade dimmer; the core at 13 0.15 of 9's; the pool's mean 0.17 of white at 10 (the doc's "middle of the range"), its core's blue under white (keeps its colour); the joint seen at 9, gone by 11; the edge seen through 11, going at 12; the core seen at 13. And the old meter over the same 1 degree field puts the core at 0.177 of white at 9, 10 and 11 alike: that is the flattening the judges saw.
- New tool: `tests/shade_strip.py` (a lab sheet of five shades into one row; `--table` draws the shade table, `research/ref/shade_table.png`).

**Try 1** (predicted 7 by this note, 6 on seeing the strips before the judge): `python -I tests/lab_still.py lens_9c_try1_after "--q=amps=90&secs=6&obs=eye&eyed=400&dist=400&fov=2.5&el=60&az=120&xhalf=40&ahead=25&smoke=0&spat=0" --vp=960x540 "--views=shade=9|shade=10|shade=11|shade=12|shade=13" "--labels=Shade 9|Shade 10|Shade 11|Shade 12|Shade 13"` (before: `&eyemeter=view`). The white went 116, 75, 51, 37, 29 cd/m2 over shades 9 to 13 (the old meter's 83 to 24). From this view the rod hides most of the arc, so the old meter wasn't arc-led here and the before already dimmed: the strips look alike. Pair `reports/before_after/pairs/lens_9c_try1.jpg`.
Judged **4** (predicted 6): the row behaves about as the table says (the arc a white tick at every shade, the dim things fading first, glare tight), but no shade shows a readable puddle, lit bevels, a dark keyhole or the joint ahead: "the same orange crescent smear, shrinking", dimming far less than 2.7 times a shade. Two causes: the view (the rod hid the pool) and the table's own note, which said "cuts everything about 2.7 times" without the doc's "before the eye adjusts" (the eye opens up part of the way, so the step it shows is smaller: the judge measured the wrong thing).

**Try 2** (predicted 5): the view looks down on the groove from the side (`el=75&az=90&fov=3`), so the pool behind the rod and the lit walls of the joint ahead are both in the frame; the table's note now says "before the eye adjusts; the eye then opens up part of the way". FOUND on the way: from this high view the coating's flame (parked at 2: the bright pillar) rises straight at the camera and shows as a big orange disc; it is the smoke job's, so it is off for the lens pictures (`na=0`), as smoke and spatter are.
Judged **4** (predicted 5): "dims in the right order (the arc a white sliver at every shade, the joint ahead mostly gone by 12 and 13), but no shade shows a readable puddle": a soft orange blur, no edge, no wet shine, no dark keyhole; the steps 9 to 12 look almost alike. Asked "is the blur the eye's glare?": no. Shade 10 drawn with the glare off (`bloom=0`) looks the same; the softness is the pool's own drawing (the engine's grid columns glowing one vertex each, S3) and the lab's window cut straight across the bead 25 mm behind the arc (`behind=25`).

**Try 3** (predicted 5): the pool on the High grid (`detail=high`, finer cells: the ripples and the pool's front edge show) and the window 45 mm behind (`behind=45`): no code change, the same lens. Every other setting as try 2.
Judged **3** (predicted 5, worse): the arc a clipped spot at every shade, glare tight, the dim streak fading first, "but no single shade shows what the table lists": "the same orange crescent around a black rod silhouette, just dimmer", "almost the same as BEFORE". Why the same as before: from this side view the rod hides most of the arc, so the old meter wasn't led by it either; the change shows only where the arc fills the eye's field.

**Try 4** (predicted 4): the welder's own view of a drag root, from behind over the bead (`el=55&az=170&roll=180`, as the downhill ruler i7lxXL1ydFA 95 s is framed), so the pool lies between the eye and the rod's tip and the arc is in view; High grid, `behind=45`, flame, smoke and spatter off. Here the old meter adapts to 34 cd/m2 at shade 9 (the arc in its field) against the new 30, and the new white falls 211, 130, 86, 60, 44 over shades 9 to 13.
Judged **4** (predicted 4): the arc white at every shade, the glare a tight halo, the joint ahead gone by 11 to 12, "which matches the notes", but no readable puddle, lit bevels, smoke glow or dark keyhole: "mostly the black rod end with a white crescent and an orange rim", the after much like the before.

**The lens (job 2, twin M3): PARKED again at 4 (20 Dec; 9c tries 4, 4, 3, 4; 3e24443, 69e4850, ab08a64 and the commit after; pairs `reports/before_after/pairs/lens_9c_try1.jpg` to `try4.jpg`, `Desktop\Before-After\Welders-Helper\2026-12-20_PARKED_lens_9c.jpg`; sent to Shad).** What it got: the lens's own behaviour, by the numbers (`node tests/check_lens.js`, nine view checks) and by all four judges (the arc white at every shade, everything else dimming, the dim things gone first, glare tight). What blocks it, and what it would take:
- **No readable pool at any shade, from any of four views.** It isn't the lens: with the eye's glare off the pool looks the same. The pool is drawn as the engine's grid glowing vertex by vertex with no edge and no shine away from the arc's own mirror image (S3; the arc and pool, M2 and M5, parked at 4), and the engine opens no keyhole (S4, M5's keyhole). The lens can only be judged once the pool reads as a pool.
- **The rod's end covers the pool's front from every welder's view tried** (side, behind, above). A real welder sees the keyhole past the rod's tip; whether that's his angle, the rod's lean or the pool being longer than ours is open (the engine's pool is about 6 mm long at 90 A).
- **The 8 for a lens is Shad's memory** (this note's job 2): no footage shows one weld through several shades. His word on shade 10 and 12 decides it.
- **The change is invisible where the arc is hidden.** The old meter only went wrong where the arc filled the eye's field; in most of these views the rod hid it, so the before and after look alike.

## Step 9c: the bead cooling behind the arc (job 5, twin M8 job 1; 20 Dec)

**The view, worked out:** in the real frame (i7lxXL1ydFA 95 s) the rod runs down from the pool and the red bead runs up the groove, so the rod and the bead lie on opposite sides of the pool. From the hand's side (az 0) a rod with 15 degrees of drag projects the same way as the bead unless the camera is past the rod's line (el + drag over 90), where the rod turns into an end-on stub over the pool (M8 try 4's view, el 80). From the bead's side with the picture turned over (az 180, roll 180, as light from heat used) the rod shows long; off the joint's plane (az 140) the rod and the groove part ways, as the real faint line below the pool does (about 15 degrees off the groove). Previews: `concepts/site/out/lab/bead_9c_views*.jpg`.

**Try 1** (predicted 4, judged **3**): the real frame's view and framing, `rod=6010-5/32&amps=128&v=4.5&secs=10&gap=1.6&wall=9.5&g=0,.707,-.707&obs=camera&dist=375&fov=6.5&el=65&az=140&roll=165&xhalf=40&ahead=25&behind=45&smoke=0&spat=0&na=0`, with 9c's camera (its clipped, centre-weighted meter); before `&cammodel=0` (the old film curve and meter). The camera opened to a white of 2.8 cd/m2 (the old 15.8). Pair `reports/before_after/pairs/bead_cooling_9c_try1.jpg`. Judge: "a dim arc half-hidden behind a big black rod; the bead a row of sharp, dark, stamped crescents with glints, in a clean grey groove lit far too evenly"; the real is a blazing white-yellow pool leading a soft narrow orange trail into near-black.

**Try 2, the plan (backwards from the 8):** the 8 is a white-yellow pool about a rod across, the rod hiding little, then a smooth dull orange-red stripe fading out in 2 to 3 rod widths, the groove near-black beyond. Biggest gap: the crescents and the evenly grey groove. Candidate causes, to sort by measurement first (an attribution render with the arc's light off, `uDbg`, and one with the glow off): (1) the meter opening 5.7 times because the rod hides the hot pool (the real camera sees the whole pool, which holds its exposure down); (2) the arc's light reaching the walls and the bead unshaded (in a real root the arc burns down in the root opening under the cup; the arc and pool's "walls too light" blocker); (3) the slag's top following the metal's ripples. Smallest change: whichever the attribution names, likely the arc's light on the steel shaded by the cup's rim and the groove (the share of the column a point sees past the rim), predicted 4 to 5.

**Try 2** (predicted 4 to 5, judged **3**; 8fce503; pair `reports/before_after/pairs/bead_cooling_9c_try2.jpg`; on the review page; sent to Shad). The attribution (`concepts/site/out/lab/bead9c_t2_attr.jpg`, white fixed at 2.8: `dbg=3` the arc's light only, `dbg=4` the metal's own glow only) put the crescents and the grey groove wholly on the arc's light: the glow alone is already a smooth orange-red trail fading out. Why the arc lit the buried bead: the drawing's arc light was blocked only by the rod and its cup, never by the steel. A height probe (`prof.js` through `--evalfile`) shows the pool in a crater: the arc's root at z 2.96, the pool's surface 2.6 to 3.0, the bead behind 4.0 to 4.2 (metal 3.2 to 3.5 plus a slag film 0.6 to 0.9 mm) from a slag rim about 6 mm back, so the rim hides the column's lower part from the bead. The change (`play/weldfx.js` `steelClear`, `arcLitS`; lab `steelsh=1`, 0 the old way; `dbg=5` shows what the steel lets through): the top surface's heights (the slag's top) on an even grid, 0.1 mm across by the engine's rows, and each point's line to the column's tip, thirds and root marched over them in 40 steps. Judge: the crescents gone and the trail a smooth red fade like the real; still no readable pool (the fat rod over it) and the walls evenly grey with hard edges.

**Try 3, the plan (backwards from the 8):** biggest gap, the pool hidden under the rod. Why: the view. Looking again at the clip's frames (`research/ref/lens/cool/cool_sheet.jpg`; 1:35 brightened): at 1:35 the rod comes in from the LEFT, a dark band almost across the groove, its end at the pool's lower left, the pool open above it; the thin straight orange line below the pool, which try 1 took for the rod, is a spark's streak (the same as the streaks at 3:45 and 5:10). At 1:20 the rod also comes from the side. (2:45 and 2:50, with the rod from below over the pool, are the 7010 hot pass.) So try 1's view (az 140, the rod from below) was built on a misread reference: a wrong-reference cause, not the metal. The view worked out by renders (`bead9c_t3_views.jpg`, `bead9c_t3_el.jpg`): from the left, across the joint (az -90), the rod and the bead lie about 100 degrees apart in the picture, the bead turned the right way; the picture turned by roll -76 puts the bead up and a little right (the real's 76 degrees) and the rod in from the left; el 65 frames the pool within about 25 px of the real one's place with the groove about as wide; ahead 45, behind 50 so the drawn steel's cut ends leave the frame. Predicted 4 to 5 (the pool open above the rod's end; still the grey walls, the rod drawn grey where the real one is almost unseen, and the cup's rim as a lit ring).

**Try 3** (judged **3**; 14ab1d3; pair `bead_cooling_9c_try3.jpg`; review page; sent to Shad). Judge: still a big dark rod over the pool with a neat ring, the walls lit evenly grey far from the arc; "barely" better.

**Try 4, the plan, and what the measuring found** (backwards from the 8, at the same scale, 960 x 540):
- The 8 (1:35): a white pool about 77 x 116 px fully open above the rod's band; the rod barely seen (25 to 35 against a background of about 20); a narrow dull red stripe; the walls 35 to 50 a little above the pool, near-black further out.
- Ours (try 3): the white about as much of the frame (0.68% against 0.72%) but split round the rod's end; the rod 25 to 37 (as dark as the real one: it shows only because the walls behind it are lit); the walls and the trail 62 to 91, about twice the real in the picture (about three times in light). The trail-to-wall ratio matches the real, so it's the exposure, not the walls' material alone.
- Why the exposure: the camera is pinned at its limit (white 2.8 cd/m2 = L0 0.5 / key 0.18: it would open further if it could). Its centre-weighted mean (0.13 to 0.14 in linear light) sits where the real frames' do (0.17 at 1:35, 0.12 at 1:20), so the camera behaves like the real one; the scene differs: the real gets its mean from a big open pool, ours from lit steel.
- Why the pool is hidden: the engine's pool runs ahead of the arc. Headless, the lab's hand (`poolpos.js` in the session's scratchpad; drag 15, 25, 35 at 4.5 mm/s, drag 15 and 25 at 6 mm/s): the pool's front always 1.8 to 4.3 mm ahead of the rod's tip, its back 7.1 to 7.9 behind, 4.5 to 5 mm wide. No hand setting puts it behind the arc (M5's keyhole: the pool bridges the open gap ahead). A real root's arc sits at the pool's front, in the keyhole, with the pool trailing; so the real rod's end covers little of it.
- Found: the rod can't sit where the lab holds it. A 5/32 6010 is 5.6 mm across its coating; this V (30 degree bevels, 1/16 gap and land, the article's own fit-up) is 5 mm wide at the rod's end (z 4.5), so the drawn cup cuts about 1 mm into each wall. A real 5/32 rides the bevels on its coating (the V is 5.6 mm wide at z 5.1), which buries the arc under the rod's end in the root: the walls above see little of it. That's the lab's hand (and the engine's arc length), step 9f's settings.
- Try 4: the bevels as ground metal (`bare=1`: a rough metal mirror, next to no diffuse light), the one change left within this job (the pool's place is the engine's). Measured: the far wall 87 to 93 down to 69 (the real 35 to 50). Judged **3**, "not better": the bevels still lit like a flat grey wall, the rod hiding the pool. `bare` stays off.

**PARKED again at 3 (tries 3, 3, 3, 3; 336297e, 8fce503, 14ab1d3, and try 4's commit).** Kept: the steel shades the arc's light (`steelsh=1`, try 2: the crescents gone, the trail a smooth red fade, "better" by the judge), and the shot in the real frame's view (try 3). Blocked by (all for 9f): the engine's pool running 2 to 4 mm ahead of the arc under the rod (M5's keyhole); the rod's coating not riding the bevels (the lab's hand holds a 1.6 mm arc with the cup inside the walls); and, from those, the camera at its limit, so the walls and trail read about twice too bright. Regrade after 9f with try 3's shot.

## Step 9d: the arc's column with a hard edge (S2; 20 Dec)

First question, before any change: in which of the four parked jobs does the column we draw (the "bell") show at all? Each job's own shot rendered with the column on and off (`bell=0`), the camera's white fixed at the metered one, then at half of it (the light doubled), measured with `tests/lune_probe.py`:
- **Light from heat** (`concepts/site/out/lab/d9_lfh_attr.jpg`, try 4's shot): the column adds nothing. White 4,764 px with it, 4,747 without; doubled 7,316 against 7,315. The white is the pool's own core and the steel the arc lights. And its thickness already holds under the doubled light (58.9 to 61.6 px, +5%; the test is under 20%). So 9d can't move this job; its blockers stay the flare's place (a hand with a side lean), the halo and the view.
- **The arc and pool** (`d9_ap_attr.jpg`, try 3's shot, the whip with the rim lifted): the column is about half the white (6,215 px with it, 3,329 without; the metered white 38.2 cd/m2 against 28.2), and it is what makes the white grow with exposure: doubled, the thickness goes 29.7 to 44.7 px (+50%) with the column and 29.7 to 32.2 (+8%) without. Soft edge 0.47 of the thickness (real 0.18).
- **The lens** (`d9_lens_meter.jpg`, shade 10): the column shows (1,527 pixels change by more than 12 levels).
- **The bead cooling** (`d9_bead_meter.jpg`): a little (503 pixels).

Why a Gaussian column fails the exposure test even 240 times over white: the lune's thickness is the small difference between where the column's light clips and the rod's edge. At 79 A and a 3.1 mm arc the bell's sigma at the root is 0.85 mm; it clips at 3.31 sigma (2.8 mm), doubled at 3.51 sigma (3.0 mm). The rod's coating is 2.25 mm in radius, so the lune goes 0.55 to 0.73 mm, a third thicker for the same 0.18 mm.

**The change (`play/weldfx.js`, `COLM`, `colTable`, `colFor`; the bell's shader `uCm`, `uCt`; lab `colm=1`, the default, `colm=0` the old Gaussian):** the column drawn from its temperature. Elenbaas and Heller's channel model: the current runs in a channel where the plasma conducts, at the column's temperature (PJ.Tc, 10 kK), so Ohm's law over it, I = pi Rc^2 sigma E, sets its radius from the engine's own field (the rod's Ea, 3.5 V/mm for a 1/8) and current; outside it the column's heat (E I a metre) is conducted out, kappa(T) dT/dr = -E I / (2 pi r) (radiation and the coating's gas taken as carrying none: the steepest edge this model gives); then each line of sight gathers the plasma's emission (PJ.lgE, the 9c table) along it, kept as a 64-step log table. Sourced (a research helper, 20 Dec): sigma at 10 kK, hydrogen 2,224 S/m (Grier 1966, NASA TN D-3186, its printed 1 atm table), half CO2 and half H2 about 2,800 (Tanaka et al. 2006, IEEJ Trans. PE 126(1):80, fig. 15, off the graph), CO2 with 1% iron about 3,500 (Methong et al. 2017, QJJWS 35(2):103s): 2,500 taken; kappa of hydrogen, the gas that carries heat best (so the softest edge): Grier's table from 6 kK up (2.04, 2.39, 2.82, 3.90, 4.87, 5.65 at 6, 7, 8, 10, 12, 15 kK), Boulos's data off the graph under it (Mauer and Vassen 2025, Sci. Rep., fig. 4: 7, 16.6, 14, 3.3 at 3, 3.7, 4, 5 kK). Not found anywhere: a measured stick or hydrogen arc's temperature profile (the nearest, an argon arc at 100 A, Bachmann 2013's thesis: 13 to 14 kK on the axis, 10 kK at 3 mm, 8 kK at 4 mm, a much softer edge, as argon carries heat ten times worse at 8 kK and its field is a quarter of a 6010's), the CO / H2 mixture's tables.
- What it gives (computed the same way in Python first): at 79 A on a 1/8 the channel is 1.70 mm in radius and the light clips at 2.17, 2.22, 2.28 and 2.36 mm at 50, 100, 200 and 400 times over white (0.06 mm a doubling, where the old Gaussian moved 0.18 mm); at 125 A on a 5/32, 2.23 and 2.67 to 2.72 mm. So the luminous column is about the coated rod's own width (2.25 mm in radius for a 1/8), with a hard edge.
- At the 9c shot (`d9_ap_t1.jpg`, 6 degrees off the rod's axis): the column now hides behind the rod's end (white 3,993 px, as with no column at all, 3,335; the old 6,212) and the thickness holds under the doubled light (30.0 to 32.2 px, +7%; the old +50%). The S2 test passes, but from there the crescent is only the lit steel.

**The reference's view, measured (a question 9c didn't ask):** the real crescent at 155 s is one-sided and about a third of the rod thick. With a column no wider than the rod, a crescent that thick can only be parallax: the column under the rod's end (the whip's 3.2 mm arc) seen well off the rod's axis. From 6 degrees off (9c try 3's view, copied from try 1's bearing, never measured) it can only be a ring. In the real frame, its dark levels stretched (`4fuSXbIuuiU_0155`, levels 15 to 80 stretched to full), the rod comes in from the upper left with its body showing over more than its own width, its end rounded. Views tried (`d9_ap_views.jpg`, `d9_ap_views2.jpg`): along the groove, 40 to 65 degrees off the rod (el 25 to 50), the crescent's thickness over its length 0.22 to 0.43 (real 0.35); el 30, az 0, roll 300 puts the rod in from the upper left with the crescent bulging lower right as in the real (0.43, soft edge 0.29). There the old Gaussian bell is not exposure-sensitive either (+4%).

**Try 1 (predicted 4 to 5, judged 3, "better, slightly: the rod now comes in at an angle like the real one and the arc reads more like a crescent at the tip")**; pair `reports/before_after/pairs/arc_pool_9d_try1.jpg` (before: 9c try 3, the old column at its 6 degree view; after: the new column at the measured view, `el=30&az=0&roll=300`; the old column at that view for comparison: `concepts/site/out/lab/arc_pool_9d_try1_oldcol.jpg`). The judge: "the whole plate is lit bright grey with hard, clean edges, and it is seen from far back", where the real is "a tight close-up where the lens blacks out almost everything: only the arc crescent, a muted reddish pool with dark slag specks and a faint dark-brown rod outline"; "cartoonish orange flame shapes sit in the groove". Found while framing: 9c try 3 moved the camera to 439 mm and kept the 2.75 degree lens, so its frame was 21 mm tall, not the real's 18.

**Try 2 (predicted 3 to 4, judged 3, "barely better: framed a little closer, the arc a bit bigger")**; pair `arc_pool_9d_try2.jpg`. The real's framing (18 mm tall: `dist=375&fov=2.75`) and the engine's window long enough that its ends leave the picture (`ahead=45&behind=50`). Learned: the lab reads `fov` and `dist` from the page's own settings only; inside `--views` they are ignored (the first render came out at the 30 degree default). Numbers: the crescent's soft edge 0.16 (real 0.18), thickness over length 0.43 (real 0.35). The judge: "the groove walls and the pipe surface lit far too bright, a flat even pale grey; in the real the steel round the arc has dropped to near black".

Attribution at this view (`d9_ap_t2_attr.jpg` and `d9_ap_walls.jpg`, the white fixed): the walls are the arc's direct light alone (without the fume's fill, the pool's glow or the arc's mirror the frame is the same to the level: mean 31.7, 9.9% over 60). The metered light splits the same way as the real's (`cw` mean 0.19 against 0.16; white 0.63 of it against 0.63; other bright, over 60, 0.34 against 0.32), so the meter isn't the fault; the place is. Round the crescent (levels along eight rays from its centre, `arc_pool_9d_try2_after.jpg` against `4fuSXbIuuiU_0155`): the same 60 to 110 at 2 to 2.7 mm, but by 5.3 mm the real is down to 21 to 39 all round and ours still 41 to 76 along the walls. The real's surroundings fall about 50 times in linear light from 2.7 to 5.3 mm; ours about 5 times.

**Try 3 (predicted 3 to 4, judged 3, "no: nearly the same; a glow on the plate above the rod with nothing like it in the real")**; pair `arc_pool_9d_try3.jpg`. The bevels as ground metal (`bare=1`, 9c's try 4, never graded at this view): the walls darker away from the arc, but a specular smear of the arc on the far bevel and the meter's white 123 to 304.

**Probes, not graded:**
- The rod riding the bevels (the whip's pause, `arc=2.2`: the rim on the walls over 15 of its 36 points, `d9_ap_t4_arc2.2.jpg`): the walls brighter, not darker (less white, so the meter opens).
- The drawn arc rooted lower in the joint (`rootdz=`, a probe switch only: the light and column lowered, the engine untouched; `d9_ap_rootdz.jpg`): 2.4 mm down, as if rooting in a keyhole through the land, the crescent becomes a big crisp disc bulging from the rod's end and the metered frame darkens (white 123 to 253), much more like the real.

**Try 4 (predicted 3, judged 2, "no: the new cold blue cast over the whole groove is further from the real's dark, warm surroundings; only the arc's bluish-white rim a slight gain")**; pair `arc_pool_9d_try4.jpg`. The reference camera's own warm white balance (`wb=2800`, measured on this same video in 9a(2) try 4 from two separate things, the bead and the burning spatter). The crescent turns blue-white as the real's; and the walls, lit by the 6,500 K arc, turn blue-grey. The real's dim surroundings are red-brown under the same white balance: so in the real they are lit by the pool's red glow and the glare, not by the arc. Taken with the probes: the real arc is hidden from the walls; ours isn't, because the engine's arc roots on top of a pool that bridges the gap (no keyhole, S4 and M5), high in the vee where both walls see it. That is 9f's keyhole.

**The arc and pool (M2 and M5, with C1): PARKED again at 3 (20 Dec; 9d tries 3, 3, 3, 2; best try 2; pairs `reports/before_after/pairs/arc_pool_9d_try1.jpg` to `try4.jpg`, `Desktop\Before-After\Welders-Helper\2026-12-20_PARKED_arc_pool_9d.jpg`; sent to Shad).** Kept: the column from its temperature (`colm=1`, the default), and the job's shot is now the reference's measured view and framing (`amps=85&secs=6&wall=10.9&gap=2.4&land=2.4&drag=0&g=0,-1,0&v=2&arc=3.2&obs=camera&smoke=0&spat=0&xhalf=40&ahead=45&behind=50&el=30&az=0&roll=300&fov=2.75&dist=375`). `wb` stays 6500 and `bare` 0 by default. What blocks it: the groove's walls lit by the arc. The real arc is hidden from its walls (its surroundings fall 50 times from 2.7 to 5.3 mm and are red-brown under the camera's warm white, so lit by the pool, not the arc); ours roots on a pool bridging the gap, high in the vee. It needs 9f's keyhole (the arc rooting down in the root opening); the `rootdz` probe shows the look it would give. Regrade after 9f with this shot.

**The other three 9c jobs, 9d's regrade:**
- Light from heat: not regraded. Its shot doesn't show the column at all (`d9_lfh_attr.jpg`: the same picture with and without it), so 9d can't change it.
- The lens against the shade table: regraded once with the new column (same shot as 9c, `lens9d_c0_row.jpg` against `lens9d_c1_row.jpg`; pair `reports/before_after/pairs/lens_9d_try1.jpg`): **judged 3**, "barely better: at shades 12 and 13 the arc's white holds up slightly better and the halo is a little tighter". Still parked (9c's best 4): no readable puddle, bevels or keyhole at any shade (S3 and S4).
- The bead cooling: regraded once (9c try 3's shot, `bead9d_t1.jpg`; pair `bead_cooling_9d_try1.jpg`): **judged 3**, "almost identical". Still parked: the bevel walls the brightest thing in the frame and the rod over the pool. The walls are the same fault as the arc and pool's: lit by an arc that roots high on a pool running ahead of it (9f).

**9d done (20 Dec).** The column is now physics (sourced, a hard edge about the rod's width, steady under exposure), and it's kept. None of the four 9c jobs passes on it: in every one the biggest gap left is the groove's walls lit by the arc, the pool's own look, or the rod over the pool, all the engine's (9f: the keyhole, the hand riding the bevels, the pool's place). Regrade all four after 9f, the arc and pool at its new measured shot.

## After 9f (20 Dec): the keyhole on, checked before regrading

- **The arc and pool (9d's shot, the reference's own 6G weld: 85 A, uphill, gap 2.4, land 2.4, wall 10.9; lab `f9=1&ride=3.3`): not graded.** With the hand riding the bevels the 2.4 mm land never melts through at 85 A: the probe (`tests/root_section.js` with that joint in `--o`) gives a keyhole share of 0 and the root open behind the arc at a riding height of 3.3 or 4 mm, and the picture (`concepts/site/out/lab/ap_9f_try1.jpg`) shows the open gap's edges white-hot for 15 mm ahead instead of a pool. 9f's settings were found on the game's joint (land 1.6, gap 2); a 2.4 mm land at 85 A needs the rod pushed into the gap (the real one's whip buries the arc), which the riding hand can't do. Next: the hand on this joint (how deep the 6G welder pushes the rod in on the whip), then this regrade.
- **The lens (9d's shot, shades 9 to 13; `f9=1&ride=2.8`): judged 3** (pair `reports/before_after/pairs/lens_9f_try1.jpg`, ruler i7lxXL1ydFA 95 s): "only a small white crescent cap on a dark rod with an orange rim; no pool, keyhole, bead trail or walls readable at any shade"; the same as before, the faint walls at shades 9 to 11 gone.
- **The bead cooling (9d's shot, the 5/32 downhill at 128 A; `f9=1&ride=3.8`): judged 3** (pair `bead_cooling_9f_try1.jpg`, the same ruler): "no white-hot pool at the rod's tip, only a dim, broad amber glow; the bead trail a wide orange smear where the real is a narrow red-orange stripe"; the same as before.
- **What the three share:** with the arc burning down in the keyhole, the drawing loses the white-hot spot at the rod's tip that every real frame has. The arc's light now comes from inside the slot, where the rod's end and the walls hide it, and nothing draws what a real keyhole shows: its own walls white-hot round the column, the column seen through the slot, and the pool's mirror of it. Next for all three (and the hood's view in the game): draw the keyhole's walls glowing at the arc's temperature and the column through the open slot, then regrade, with the hand on the 6G joint pushing the rod in for the arc and pool.

