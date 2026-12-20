# Parked jobs, root cause: the finished 6010 root (hood up) and the keyhole behind it

19 Dec, night. Three parked jobs: M8 job 4 (the root's outside, parked at 3), M8 job 3 (the root's inside, parked at 4), and M5's keyhole (engine physics, parked after three rounds). No code changed. No pictures rendered.

**Measured today (short engine runs, 90 A, 1/8 6010, 12 o'clock, 15 degree drag, nothing in the engine changed):**
- **The root's cross-section 6 mm behind the arc, at 2.5 mm/s.** The face is concave: 2.92 mm up from the inside at the centre, 3.08 at 1 mm out, 3.76 at 2 mm out. The metal climbs the bevel to about 4.3 mm at 2.5 mm out. The inside bead is 0.21 mm.
  - At 4 mm/s the centre is 2.0 to 2.3 mm and the inside bead 0.13 mm.
- **The same, with the existing switches.**
  - Bridge rule on: centre 3.23 mm.
  - Wetting only melted steel (`Twet` 1760 K): centre 3.13 mm.
  - Both: 3.34 mm, concave by 0.5 mm.
  - Both at 2.0 mm/s: **the face is flat** (3.73 to 3.80 mm across 3 mm), but the inside bead is still only 0.20 to 0.35 mm.
- **A narrower arc** (the TIG width's current term times 0.4, patched in a scratch copy only): the inside bead went from 0.21 to 0.27 mm and the face was unchanged. So the arc's width is not what makes the face concave.
- **The keyhole probe** (2.5 mm/s, rod tip held deep at z 2.6 mm):
  - The gap's metal reaches 3.5 to 4.5 mm ahead of the tip, and some has frozen in the open gap 2 to 3 mm ahead. The share of the arc going through the root is 0.000.
  - With the bridge rule and the narrow arc: the metal front sits 0.75 to 1.25 mm ahead of the tip (at the melt line), the through share is 0.02 to 0.03, and the rod shorts.
- **Spatter, over 10 mm of weld:** 188 stuck. 69 are on the bevel walls, 3 on the root and 116 on the outside surface.
  - Every one landed still soft. None is a bounced loose ball.
  - The median radius is 0.245 mm.
  - About a quarter of the metal melted off the rod was thrown as spatter.
- **The deposit:** the engine lays 25 mm³ a second at 90 A. Hobart's Pipemaster Pro-60 (E6010) data sheet gives 0.7 kg/h at 110 A for a 1/8 rod, which is 24.8 mm³ a second. **So the root is not "20% light on metal"** (M5 finding 10). The probe's 4 mm/s is about twice a real 1/8 root's speed: Lincoln's Fleetweld 5P gives 110 A at 4.5 in/min (1.9 mm/s) for a first pass.

Scratch probes (not in the repo): `C:\Users\SHADHUNTER\AppData\Local\Temp\claude\s\568165816543\scratchpad\` (`fusion_opt.js`, `spat_probe.js`, `narrow.js`).

---

## 1. The root's outside after the weld (M8 job 4, parked at 3: tries 3, 3, 3, 3)

### The 8 (traits)
The real thing is a pipe root in an open V, hood up, with the slag on.
1. **Shape.** The root lies at the bottom of an open trench.
   - A 1/8 root is about 3.2 mm thick. On our 6.35 mm wall, its face sits about 3 mm below the outside, and the trench is about 7.5 mm wide at the top.
   - The face is flat to slightly crowned, with a dark slag line at each toe. These are "wagon tracks": slag caught in the grooves where a crowned root meets the walls.
2. **Slag.** Thin, black to dark grey, glassy and cracked. The silvery bead shows through where it has broken. It follows the ripples.
3. **Bevel walls.** Bright machined or ground steel with fine grinder lines. Heat tint lies in bands: blue-black low, then brown to straw toward the top edge.
4. **Outside surface.** Mill scale or paint: mottled, streaked, uneven.
5. **Spatter.** Few visible flecks, small and dull.
6. **Shine.** Hard glints on the glassy slag and the ground bevel. The scale is matte.

### The gaps (biggest named)
- **Depth.** Ours is right: the face is 2.6 to 3.5 mm below the outside. The judges' ruler (`7mFr-OKZcYs_0349`) is an open root on thin flat plate that sits flush. Every judge marked depth down against it. **That gap belongs to the ruler, not to us. Shad is right.**
- **Face shape.** Ours is a concave trough: the centre is 2.92 mm up, and the metal climbs the walls to about 4.3 mm. A real face is flat to crowned. The gap is about 1 to 1.5 mm.
- **Spatter.** We have 69 stuck balls on the walls per 10 mm of weld. Each is drawn as a shiny cap 1.4 times its radius tall. The real thing shows a few dull flecks. This is the judges' "ball bearings".
- **Bevel walls.** Ours are dull, even grey with a thin orange line. Real ones are bright, with broad tint bands.
- **Slag.** Ours is grey and crumbly with white flecks. Real slag is black and glassy.

**Biggest:** the ruler itself. Against a fair ruler, the biggest real gap is the spatter field, then the concave face.

### Why
- Why 3, four times running? Each judge said the bead sits sunk where the ruler's sits flush.
  - Why flush? The ruler is thin plate with no open V (its end shows in `_0207`): a different joint.
  - Why was it used? It was the only close, hood-up, slag-on root in hand.
  - **Cause: wrong reference, so the judge measured the wrong thing.**
- Why did four tries not move it? They changed slag, oxide bands, scuffs, sheen and spatter shading. Those are surfaces, while the complaint was shape against the wrong ruler. **Cause: technique (polishing the same thing).**
- Why "ball bearings"? The size is right. All 69 on the walls landed molten, because the walls are 1 to 4 mm from the tip. Every one is drawn as a tall shiny ball.
  - A molten drop on clean, hot steel wets it and freezes as a low splat. Only on cold scale does it freeze nearly round.
  - 6010 spatters heavily (Rosa et al. 2021: under 40% deposition efficiency), so the count may be fair. It's unmeasured.
  - **Cause: rendering (shape); the count is still open.**
- Why concave? Three reasons:
  - the pool runs forward along the open gap (see the keyhole);
  - the liquid wets bevel steel down to 1500 K, below steel's melting range (`Twet`);
  - the lab's speed is about twice a real root's.

  With the bridge rule, wetting only melted steel and 2.0 mm/s, the face comes out flat. **Cause: wrong physics settings, plus technique (speed).**

### The real thing
- A downhill pipe joint is a 60 degree V (FABTECH).
- After the root, the toes' slag lines are ground into a U before the hot pass, so the hot pass sits right (Weiler's guide; AWS forum).
- A 1/8 first pass runs about 1.9 mm/s at 110 A (Lincoln 5P).
- The 6010's slag is thin and glassy (`7mFr-OKZcYs_0349`, `BA_I2H5zUHg_0413`).
- 6010 has a "high spatter rate" (Rosa et al. 2021; TWI).

### Are these the right questions?
- "How deep should it sit?" was answered by geometry. The question that mattered first was "is the ruler the same joint, position and view?" It wasn't: thin plate, flush, flat.
- A welder with his hood up looks down into the groove at 40 to 60 degrees, not along it at a grazing angle. At his view, depth reads as a narrow dark line in a bright groove.
- Is the spatter count real? Count balls per cm on a real bevel after a 6010 root before touching the physics.

### Smallest change and predicted score
1. **No code.** Swap the ruler to a pipe root in an open V with slag on, and set the lab's camera and light to its view.
   - Use `BA_I2H5zUHg_0413` now.
   - Better: a close hood-up frame of the same 6 inch 6010 root as the inside's ruler (WeldTube `SgLNm3KNdJI`, 1:20 to 1:34), or `7Q3MDgSZWyc` after the root (`research/yt_story.py`).
   - **Predicted: 3 to 5.**
2. **Spatter by where it lands.** A molten drop on hot, clean steel freezes as a low, dull splat. Only on cold scale does it stay nearly round. **Predicted: 6.**
3. **An 8 needs three more jobs:**
   - the face flat or crowned with wagon tracks (the switches below, at a real speed);
   - the bevel walls as bright ground steel with broad tint bands;
   - glassy slag.

   It can't get there in one try.

### How to test it
- Use the same ruler and the same view: camera height and bearing (`lampaz=`, `lampel=` and the camera), with light as in the ruler.
- Run the engine as a real root: 90 A, 2 mm/s, `bridge` on, `Twet` at the solidus. Check with the cross-section probe that the centre is within 0.3 mm of where the face meets the walls.
- The judge gets only the three-way picture.

---

## 2. The root's inside after the weld (M8 job 3, parked at 4: tries 2, 3, 4, 4; step 9's regrade parked at 4 again: tries 3, 4, 4, 4)

### The 8 (traits)
From `SgLNm3KNdJI_0091` and `_0091_close`: a 6 inch pipe, 6010 root, seen from inside.
1. **Shape.** A narrow rounded rope of even width (3 to 4 mm), standing about 0.5 to 1.5 mm proud. Height over width is about 0.25.
2. **Crown.** One continuous silvery line of reflected light along its top, from the pipe's open end.
3. **Toe.** A dark crease at one toe, where the rope meets the wall at a sharp inside angle.
4. **Colour.** A dark blue-grey bead.
5. **Scorch.** A blue-black band either side, about the bead's width. Its edge is smooth and even, fading into tan rust.
6. **Wall.** Tan rust, dark pits, flakes, and tiny bright spatter balls (metal blown through the keyhole).

### The gaps (biggest named)
1. **Height.** Ours is 0.2 to 0.35 mm (0.28 in the lab) against about 1 mm real. Height over width is about 0.07 against 0.25. **This is the biggest gap.** With no height there is no crown line, so it reads as "a flat stripe", in the last judge's words.
2. **Crown line.** Ours is scattered glints. This follows from 1.
3. **Scorch edge.** Ours is jagged and blotchy; the real one is smooth. Medium.
4. **Toe.** We draw dark lines at both toes; the real one has a crease at one. Small.

### Why
- Why flat? The engine's inside bead is 0.28 mm proud.
- Why 0.28? `S.underside` hangs each row by the liquid's own weight and the arc's push at that row.
  - Behind the arc only the weight is left: about 230 Pa for a 3.3 mm root.
  - A free surface across an opening of half-width a sags by a² × P / (2 × surface tension). With a = 2 mm, that is 0.3 mm.
  - The engine does that sum right.
- Why does a real one stand 1 mm? Hanging 1 mm across a 4 mm opening takes about 600 Pa; across 3 mm, about 900 Pa. Weight gives 230.
  - The rest is the pool's own pressure. The top and the underside are two faces of one liquid, held by one shared pressure. Wu, Chen and Zhang solve both faces of a fully melted-through pool that way.
  - A crown of 0.5 mm over 3.5 mm adds about 450 Pa. The arc's push adds more while the arc is near.
- Why don't we get it? Two reasons.
  - (a) `S.underside` leaves out the top's pressure: surface tension times the top's curvature.
  - (b) Our top isn't crowned anyway: it's concave by 0.5 to 1.3 mm. Adding (a) to today's concave top would pull the underside *up* (about −350 Pa, suck-back at 12 o'clock). **The order matters.**
- Why concave? See job 4. With the switches on and a real speed the face goes flat, and the inside is still 0.20 to 0.35 mm. A flat top adds no pressure.
  - What crowns the trailing pool and pushes metal through is the arc's push at the keyhole, which is M5.

**Cause: wrong physics model** (the underside's pressure), resting on wrong settings and technique (wetting, speed) and the missing keyhole. It is not a rendering limit: the grid holds 1 mm easily.

### The real thing
- API 1104 (older revision): inside reinforcement up to 1/16 in (1.6 mm). Flush to 1/16 passes; a full 1/16 bends better (AWS forum).
- "Finished root should be completely penetrated ... and should be above flush" (weldingtipsandtricks, 6G root).
- Overhead, gravity pulls it in: suck-back.
- The arc's light and sparks show inside the pipe while the root is run (`SgLNm3KNdJI_0084`), so metal goes through the keyhole.

### Are these the right questions?
- Height is a stand-in. What the eye reads is the crown line, which needs steep toes (30 to 50 degrees). **Match height over width (about 0.25), not height.**
- "Is the metal short?" No. The deposit matches the data sheet; the probe ran too fast. Correct M5 finding 10.
- The ruler is a ring seen down the bore, lit from the far end. The lab's view must match it (`bore=77` exists).

### Smallest change and predicted score
- **Step 0 (settings, no new code).** A real root: about 2 mm/s at 90 A, bridge on, wetting only melted steel. The face goes flat; the inside stays at 0.2 to 0.35 mm. **Predicted: 4 to 5.**
- **Step 1 (one term).** `S.underside`'s pressure takes the top's pressure (the same surface tension times curvature `S.flow` already computes). It's right at every clock position: it also covers the 3 o'clock flat finding and the suck-back. With a flat top it changes nothing.
- **Step 2 (the big one: M5's keyhole).** The 6010 arc's real push. **Predicted: an inside bead of 0.6 to 1 mm and a picture at 6 to 7.** A smooth scorch edge then takes it to about 8.
- **Honest:** an 8 needs the keyhole work. No new picture before step 2.

### How to test it
- Numbers first, with the cross-section probe 6 mm behind the arc. Read the inside bead, its height over width, and the top's crown. Run at 12, 3 and 6 o'clock with `tests/full_root.js`.
- Targets:

  | Position | Inside bead |
  |---|---|
  | 12 o'clock | 0.8 to 1.5 mm |
  | 3 o'clock | 0.5 to 1 mm |
  | 6 o'clock | flush to slight suck-back |

  The face should be flat or crowned up to 0.5 mm.
- Then one picture: the bore view, lit as in the ruler.

---

### Step 9's regrade (20 Dec, after 9f's keyhole; the lab's `f9=1&ride=2.8`, the bore view, `_0091_close` the ruler)
- **Try 1, the keyhole physics on (predicted 4 to 5, judged 3).** The keyhole travels with the arc and the root fuses both lands, but the inside bead stays 0.2 to 0.4 mm: "a wide, flat, dull slate-blue strip with scattered glints"; the same as before.
  - Questions: does a smaller pool (Griff: a root puddle is about the rod's size; ours runs 6 mm of liquid underside behind the arc) freeze the bead in before it relaxes? Tried losing the arc's column heat through the open keyhole (`jetLoss`): the pool shortens and the bead gets *lower* (0.1 to 0.16): the engine's underside has no bulge near the keyhole to freeze in. Not the cause.
  - Root cause: the pressure on the underside. Hanging 1 mm across a 3.5 mm opening at gamma 1.2 takes about 600 Pa; behind the keyhole the engine has the root's weight, about 250 Pa, and the push down the hole only right at its back wall.
- **Try 2, the underside's own surface tension (predicted 4, judged 4).** The pipe's inside is scaled and rusty and the root's underside is in its air: Blecher et al. 2015 (Welding Journal, laser-arc roots in DH36) found the oxide scale on the root side cut the root's restraining surface-tension force to 40% and caused drop-through; iron with 0.06 to 0.1% oxygen has half its clean tension (their Ref. 21); Sahoo's formula at oxygen saturation gives 0.76 to 0.79 N/m near freezing. `gamB` 0.8: the bead 0.35 to 0.55 mm, lumpier, some small icicles. Judge: a bit better, still "a wide, flat ribbon of scattered glints".
- **Try 3, the look (predicted 5, judged 4).** The underside smoothed along the bead (`bsm` 0.5 mm: the engine's row-to-row noise, which surface tension flattens in about 2 ms), a satin skin (`brough` 0.35), and the scorch fading over the peak temperatures where the rust is part reduced (`bsoft` 250 K) instead of a ruled isotherm. Softer scorch, smoother sheen; still "wide, flat, glossy ribbon with patchy glints"; the real one's crown is "one bright, frosted silver line" with dark edges.
- **What's left:** the height. The engine's underside hangs on one pressure per row, peaked at the keyhole (where hotter settings drip: 100 A gives 0.6 to 0.8 mm but 28 to 40 mm3 of icicles in 6 s) and only the weight behind it. A real good root holds about 1 mm without icicles, so its pressure behind the keyhole is steadier and higher than ours: the likely missing piece is the metal driven down and back through the keyhole (the jet's shear and the downward thermocapillary flow on the hole's walls, which the columns can't carry), landing on the underside behind the hole.

- **Try 4, a hotter root (100 A at 2.5 mm/s, `gamb` 0.78; predicted 5, judged 4).** The bead hangs 0.6 to 0.8 mm, lumpy and silvery, with small icicles at its edge. Judge: better than before, but "a wide, glassy, wet chrome ribbon with big blown-out highlights", where the real one is "narrow, rounded, matte grey-silver with crusty whitish oxide, in a wide blue-black scorch band on both sides"; ours has "only a one-sided drop shadow" and a flat, cartoon-speckled pipe.
- **PARKED at 4 (tries 3, 4, 4, 4; 20 Dec).** Next time, in this order: (1) the metal driven through the keyhole onto the underside behind it (the engine's missing pressure; it would also stop the icicles at the hole's back); (2) the bead's skin: matte grey with a whitish oxide crust, not a wet mirror (the frozen underside oxidised in the pipe's air); (3) the scorch on both sides: our band is drawn by peak temperature, so its one-sidedness is the shop lamp's shadow, not the band: check it in the shadow pass; (4) the pipe's inside: grain and pits at the reference's scale instead of blotches.

## 3. M5's keyhole (engine physics, parked after three rounds)

### The 8 (traits)
What a real 6010 root's keyhole does:
1. **Where.** It sits at the puddle's front, under a tip held deep in the opening (weldingtipsandtricks).
2. **Size.** It's about the opening's width (FABTECH: "should roughly match root opening width"), 2 to 3 mm, with the land edges melted back.
3. **Through.** It's open right through: the arc's light and sparks show inside the pipe (`SgLNm3KNdJI_0084`).
4. **Behind.** It closes behind into the root and its inside bead.
5. **How it responds.**
   - More amps or slower travel make it bigger.
   - More drag or faster travel make it smaller.
   - Pushing forward opens it.
6. **It flickers.** Welders hold it with constant small corrections (whip and pause).

Engine targets: `S.through` 0.3 to 0.5 (0.45 is a hole the core's size), and the gap's metal front 0.5 to 2 mm *behind* the tip.

### The gaps (biggest named)
- The through share is 0.000 to 0.03.
- The metal front is 3.5 to 4.5 mm ahead of the tip by default, with metal frozen in the open gap ahead. With the bridge rule it's 0.75 to 1.25 mm ahead.

**Biggest: the pool's front sits 2 to 6 mm too far forward.**

### Why
- Why no hole? The gap under and ahead of the arc is full.
- Why full? Two reasons.
  - (a) Without the bridge rule, the empty gap acts like a trench with a floor:
    - `putTop` fills an empty column from the inside surface up;
    - the wetting rule (`HPIN`) lets liquid standing 0.35 mm over an empty column pour in.

    Real liquid crosses an open slot only as a bridge between two melted walls (the bridge rule), and only where it is thicker than the opening (Taylor and Michael; the sheet rule).
  - (b) With those rules, the front stops at the melt line, about 1 mm ahead of the tip.
- Why does nothing push the front back behind the arc? The engine's arc pushes about 100 to 300 Pa. It uses TIG formulas, stated "unverified for stick" in `weld_physics.md`.
  - The push is spread over 1.46 mm and centred on the pool just behind the tip. It drives liquid forward as much as back.
  - It acts only on top surfaces. The keyhole's back wall is a side face, and the engine stores metal as columns with a top and a bottom only, so it has no side faces to push on.
  - Liquid pushed down hard enough drips away instead of flowing back under the pool (round 1: ten times the push just drips).
  - Today, a 3.4 times stronger, narrower push alone still left the front at the melt line. **Where the push acts matters, not only how big it is.**
- What holds a real front back?
  - **Forward:** wetting the melted walls and the pool's pressure push the front forward, about 400 to 550 Pa for a 3.3 mm sheet across a 2.5 mm opening.
  - **Back:** the 6010's arc. Cellulose makes a hydrogen-rich "plasma jet of high power" (Rosa et al. 2021), and the coating's cup "concentrates and directs arc force" (The Fabricator).
    - Estimate: about 2 to 2.5 mN at 90 A, squeezed to about the core's radius (spread 0.6 to 0.8 mm).
    - That gives a peak of 0.6 to 1 kPa, which holds the front 0.5 to 1 mm behind the arc's centre: a hole of about 2 mm, the opening's width.
    - It's marginal, so it flickers, as real ones do.
- Why didn't three rounds find it? Each round changed where liquid may go (floor, bridge, sheet, root jump): the front's drive. None changed the push that holds it back. And the probe's welder is a steady hand at up to twice a real speed.

**Cause: wrong physics model** (the arc's force and where it acts; the underside), **an engine limit** (no side faces), **and technique.**

### The real thing
- "The tip is held deep in the root opening"; moving forward "melts away the root land and creates a small keyhole"; moving back "push[es] metal inside the pipe and fill[s] the keyhole" (weldingtipsandtricks, 6G root).
- A keyhole "should roughly match root opening width" (FABTECH, Introduction to Welding Pipe Downhill).
- If it gets too big: more drag, less amps, longer whips. If it's closing: push the rod forward (6G guide, SlideShare).
- The E6010's high voltage and power come from cellulose's hydrogen jet (Rosa et al. 2021).

### Are these the right questions?
- "Where does the keyhole sit?" (asked of Shad) sets the target. The question about the cause is "what holds the puddle's front back from the open gap?"
- Is a steady hand a fair test? No. Test holding (start with a hole open) apart from forming. Then test with a welder who reads the keyhole; `pipewelder.js` already reads the puddle.
- "Is the root short on metal?" No.
- "Is the TIG width the fault?" Not for the face. It matters for the push.

### Smallest change and predicted score
**One physics switch, off by default: the 6010 arc's push where it actually plays.**
- **Size:** the stated sum (about 2 to 2.5 mN at 90 A) over about the core's radius (spread 0.7 mm), in place of the TIG width.
- **Where:**
  - A liquid column beside an open gap column inside the arc's footprint gets that column's arc pressure, pushing it back into the pool.
  - Liquid pushed through the underside flows back under the pool, unless the drip rule (Tate's law) says it falls.
- **Run it with:** the bridge and sheet rules on, wetting only melted steel, at 2 mm/s.

**Predicted:**
- A keyhole that opens and shuts, 1.5 to 2.5 mm long, through share 0.15 to 0.4. About even odds of holding on a steady hand; steady once the welder reads it.
- An inside bead of 0.6 to 1 mm behind (job 3's step 2).

### How to test it
- **Holding first:** at 1 s, empty the gap from 0.5 mm ahead of the tip to 1.5 mm behind it, and watch for 3 s.
- **Then forming,** from a cold start:
  `node tests/keyhole_trace.js --amps=90 --v=2 --tipz=2.6 --secs=4 --melt --o={"bridge":true,"sheet":true,"Twet":1760,...}`
- **Pass:**
  - through share 0.25 to 0.5 in most samples after 1 s;
  - the metal front 0.5 to 2 mm behind the tip;
  - nothing frozen ahead of the melt line;
  - a few mm³ dripped (some through is real);
  - an inside bead of at least 0.5 mm.
- **Then how it responds:**
  - 110 A gives a bigger hole;
  - 75 A or 3 mm/s closes it;
  - a 30 degree lean makes it smaller.
- Engine and sound checks pass.

---

## Shared causes
1. **The 6010 arc is a TIG arc in the engine.** Its force and width come from TIG formulas that are unverified for stick. It's too weak and too wide to hold a keyhole or push metal through, and it pushes only on top surfaces. Effects: no keyhole, flat inside. One fix serves both.
2. **The underside isn't part of the pool.** It's held row by row by weight and the local arc only. Effects: flat at 3 o'clock, suck-back that pushing can't cure, and no way to carry a crowned top's pressure. One term fixes it, but only after 3 and 4.
3. **The open gap acts like a floored trench, and the pool wets unmelted hot walls** (`Twet` 1500 K). Effects: the pool runs ahead (no keyhole) and the face is concave (the outside's look). The switches exist (`bridge`, `Twet`) but are off.
4. **The probes and lab weld a 1/8 rod at 4 mm/s, about twice a real root.** The "20% light" finding was this, not the rod. And they use a steady hand where real welders steer by the keyhole.
5. **Grading.**
   - The outside's ruler was a different joint.
   - The tries polished surfaces while the judges' complaint was shape.
   - Before try 1, check the ruler is the same joint, position and view, and fix the judges' first complaint first.

**Order:** settings (3 and 4), then the underside term (2), then the arc's push (1), then pictures.

## Sources
- Hobart Pipemaster Pro-60 data sheet (opened): https://www.hobartbrothers.com/wp-content/uploads/hobart-catalog/datasheets/PipemasterPro60.pdf
- Rosa, Batista, Lemos, Silva, Dutra, *Experimental Analysis on the Performance of SMA Welding Electrodes*, COBEM 2021 (opened): https://labsolda.ufsc.br/publicacoes/artigos/2021_cobem_rosa.pdf
- weldingtipsandtricks, 6G root with 6010 (opened): https://weldingtipsandtricks.com/6g-root.html
- FABTECH, *Introduction to Welding Pipe Downhill* (search summary; the page refused fetching): https://www.fabtechexpo.com/?p=19023
- Lincoln Fleetweld 5P, 1/8 first pass at 110 A and 4.5 in/min (search summary; the page refused fetching): https://prodcd.lincolnelectric.com/en/products/fleetweld5p_smaw
- API 1104, inside reinforcement up to 1/16 in, older revision (AWS forum, search summary): https://app.aws.org/forum/topic_show.pl?pid=201310
- Wagon tracks ground into a U before the hot pass: Weiler guide https://resources.asme.org/hubfs/ME%20Mag/Assets/Weiler_5%20Step%20Guide%20for%20Weld%20Preparation%20WP.pdf ; AWS forum https://app.aws.org/forum/topic_show.pl?pid=64018
- Keyhole too big or closing, the four adjustments (6G guide): https://www.slideshare.net/slideshow/6-g-pipe-welding/239655104
- Both faces of a melted-through pool with one shared pressure: Wu, Chen and Zhang https://scholars.uky.edu/en/publications/numerical-analysis-of-both-front-and-back-side-deformation-of-ful/ ; Eagar's group https://eagar.mit.edu/publications/Eagar045.pdf
- The coating's cup concentrates arc force (The Fabricator, search summary): https://www.thefabricator.com/article/arcwelding/stick-electrode-and-welding-basics
- Cellulosic rods spatter more than rutile (TWI): https://www.twi-global.com/technical-knowledge/job-knowledge/comparison-of-the-use-of-rutile-and-cellulosic-electrodes-142
- Taylor and Michael 1973, *On making holes in a sheet of fluid* (already in `weldphys_design.md`).

---

## Step 9a retries: the root's outside (M8 job 4), 20 Dec

**Try 1: the ruler and the view (no code). Predicted 3 to 5, judged 3.** The ruler is now `research/ref/finished/BA_I2H5zUHg_0413.jpg` (Taylor Welding, a 6010 root in a pipe-to-flange groove, slag on, sun). The lab's camera matched to its view after three rounds of candidates (`concepts/site/out/lab/m8_outside_9a_views*.jpg`): `el=26&az=205&dist=34&fov=42&roll=-25&px=2&py=1`, `xhalf=50`. Pair `reports/before_after/pairs/m8_root_outside_9a_try1.jpg`. Judge: "a square-walled trench filled with grey gravel and dotted with black rivet heads". Gaps: (1) the slag matte grey with white flakes, not dark glassy; (2) square walls and a wide flat floor, not a narrow root low in a V; (3) spatter as rows of black domes. So the fair ruler alone didn't move it: the "sunk" complaint went, the surfaces remained.

**Try 2: the slag as glass, the spatter as it froze. Predicted 5, judged 4.**
- Questions asked: why do the balls read as rivets? Measured (probe `spat_land.js` in the session scratchpad): over 20 mm of a 90 A root, 130 drops stuck on the bevel walls, landing at about 2490 K on wall steel at about 1180 K, the walls tilted 60 degrees. Every one was drawn as a level disc (the matrix never turned to the wall), so on a 60 degree wall it stuck out sideways, and dark, as cold oxide.
- Root cause: where a 2490 K drop meets 1180 K steel the contact sits at about their mean, 1835 K, above the solidus (1753 K): the steel under it melts and the drop runs into it nearly flush. Drawn as a separate piece on the engine's surface, any flat cap stood out of the coarser drawn mesh as a coin (tried: its buried sphere poked out at the bevel's edges as pearls; a flat dome stood out as coins).
- What changed: the engine records each stuck drop's landing steel temperature and surface normal (`Tw`, `n`; no physics changed, all engine checks pass). `SPAT.angle` gives the contact angle from the contact temperature (110 degrees when it freezes at once, 10 once the steel under it melts) and `SPAT.cap` the cap of the drop's volume. A drop fused flush and cooled to the steel is drawn as the steel (not as a piece of its own); one still hotter glows as a low dome turned to the wall; round ones on cold steel as their cap's sphere. Fused ones take the wall's own oxide film (`S.oxT`). The slag: blue-black glass (albedo .025, roughness .1 to .22, F0 .04), lumps a mm or two across (were 0.45 mm, which glittered), and fewer popped flakes. `node tests/check_lens.js` passes.
- Judge: "a flat, wet-looking chevron-rippled sheet laid along the bottom of a square trench". Gaps: (1) the slag: this judge read the real one as dull lumpy charcoal-grey with a few glassy bits (try 1's judge read it as dark glassy: the two disagree, so the slag sits between); (2) the shape: flat, filling the whole floor of a wide flat-bottomed slot, no raised middle, no edges at the walls; (3) the walls: no bevel angle seen, no straw, bronze and blue tint band beside the weld.
- Pair `reports/before_after/pairs/m8_root_outside_9a_try2.jpg`.

**Try 3: the real root's settings and the slag as the reference shows it close up. Predicted 5, judged 3.**
- Questions asked: the two judges disagreed on the slag (dark glassy against dull charcoal), so what does the real one look like close up? Cropped `BA_I2H5zUHg_0413`: dark slate-blue glass in irregular lumps 2 to 5 mm across, soft broad sheen, a few bright silver spots in pockets, no regular ripples. And why does ours fill the floor? Measured the face across the joint 6 mm behind the arc (probe `face_xsec.js`, session scratchpad): today's lab (2.5 mm/s) 3.09 mm up at the middle rising to 4.32 at 2.5 mm out; at a real root's 2 mm/s with the bridge rule and wetting only melted steel (`bridge=1&twet=1753`, new lab switches) 3.62 rising to 4.13 at 2 mm: fuller, still concave, no toe.
- What changed: the lab's `v=2&bridge=1&twet=1753`; the slag satin (roughness .25 to .37) in 2 to 5 mm lumps hiding the ripples, bare flakes about 2%.
- Judge: "smooth, rippling liquid (like wet tar) inside a square, machined-looking slot". So smooth big lumps read as liquid; the real slag is "rough, chunky, broken, sharp glassy flakes, pits".

**Try 4: a fair ruler, two real roots (no code). Predicted 4, judged 3.**
- Question asked: is the ruler the same joint? The game's pipe wall is 6.35 mm (`play/land.js`, `play/cutaway.js`), as the lab's, so a 1/8 root fills about half the groove's depth. `BA_I2H5zUHg_0413` is a pipe-to-flange joint with a much deeper groove; Weld.com's small pipe (`MM3CBFVfRwQ_0254`, 4:14) has a shallow one, the root nearly flush. Ours lies between, so the ruler became both side by side (`research/ref/finished/two_roots_BA_MM3.jpg`); the before became the parked try 4.
- Judge: "dark, glossy liquid filling a flat-bottomed box trench". Gaps, the same three every try: (1) shape: real roots are a narrow, raised, rope-like bead with ragged edges; ours a wide flat sheet wall to wall, no crown, no edges at the walls; (2) slag: real is broken, lumpy, crackled blue-black glass with bright glints, uneven spot to spot; ours smooth and rolling with even white dots and hair-like cracks; (3) walls and steel: real are bright ground steel with grind marks, sharp reflections and heat tint; ours flat matte slate-grey blocks with a hard box edge and a faint reddish smear.

**PARKED again at 4 (tries 3, 4, 3, 3; the best, try 2's look, kept in the code).** What blocks it, and what it would take:
1. **The shape (engine physics, step 9f).** The face is a concave meniscus between two wetted walls (a flat face needs a 120 degree contact angle in a 60 degree V); a real root is crowned because the liquid is pinned at the melt line with metal to spare, the arc's push and the keyhole carrying it. Needs: the keyhole and the arc's push (M5), the melt line pinning; then the toes show as edges with slag lines in them.
2. **The slag (drawing from the engine).** Noise in the shader can't make it: three looks swung between gravel, wet chevrons and liquid. Needs the slag drawn from the engine's own layer (`S.sl`): its thickness lumpy where it froze in drops, cracked into plates by its own shrinking, popped off where thin, glassy chips with sharp edges.
3. **The walls (drawing, and the oxide's rate).** Ground bevel steel needs grind lines along the bevel and a metal sheen; the tint bands need the oxide grown more thinly near the arc (the coating's gas shields the walls while they're hottest, as `OX.air` does for the inside), and the top corner softened.
Pairs: `reports/before_after/pairs/m8_root_outside_9a_try1.jpg` to `try4.jpg`.
