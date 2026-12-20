# The welding engine: how it's built (ROADMAP Chapter 1, job 3, Stage B)

The design decisions behind `concepts/site/play/weldphys.js`, so any session can carry on building it. The plan and the stages are in ROADMAP job 3 and the plan file; the numbers and their sources are in `research/weld_physics.md`.

## Units and frame
- Millimetres, seconds, joules, kelvin, kilograms. Power is in W (J/s); pressure in Pa, which is 1e-6 N/mm².
- One moving window of the pipe around the arc:
  - **x** runs across the joint (0 at the joint's centre line, + to the right of travel);
  - **y** runs along the joint (+ is the way you're travelling);
  - **z** runs out through the wall (0 is the pipe's inside surface, + outward).
- Gravity is worked out per row from that row's clock position on the pipe, split into:
  - a part along the surface (along the joint and across it);
  - a part through the surface (pressing metal into the joint on top, pulling it out underneath).
- The window's curvature (about 20° of an 8 in pipe over 40 mm) is left out of the heat. It's kept in gravity's direction row by row.

## The metal: columns
- Each column (x, y) holds one slab of metal from `zb` (its underside) to `zt` (its top).
  - Plain pipe wall: `zb = 0`, `zt = t`.
  - The bevel is a column whose top is lower near the joint: `zt = land + (|x| − gap/2)/tan(bevel)`, up to `t`.
  - Root-gap columns hold no metal at first (`zt = zb`).
  - Weld metal raises `zt` (reinforcement). Penetration and icicles push `zb` below 0.
  - An open keyhole is a gap column with no metal. A burn-through is a column whose metal has fallen out.
- Heat lives in **nz layers per column that follow the slab** (sigma layers: layer k spans `zb + (zt − zb)·k/nz`). The groove's empty space is never simulated, and adding or taking metal only re-spaces that column's layers.
  - Enthalpy is conserved by remapping each layer's heat into the new layers.
  - Neighbouring columns exchange heat layer to layer, across the overlap of their slabs. This is an approximation on steep bevel walls, but it conserves energy.

## Heat
- **Enthalpy per cell** (J/mm³). Temperature comes from a table of E(T) that includes the latent heat across the mushy range, so melting and freezing take and give their real heat.
- Steel's conductivity k(T) and heat capacity cp(T) come from tables (`weld_physics.md`).
- **Liquid conductivity is raised (×2 to ×3).** This is a stated model: it stands for the stirring inside a real pool (Marangoni flow), which the height field can't carry.
- **Solver:** locally one-dimensional implicit steps. Each step does a tridiagonal (Thomas) solve along x, then y, then z, using the capacity at the step's start, then corrects so energy is exact (E += c_eff·ΔT, then T from E).
  - It's stable at any time step, so one or two steps a frame. A plain explicit scheme would need about 15 sub-steps a frame at 0.25 mm.
- **Grid:**
  - x is fine (the detail's cell size) within ±8 mm of the joint and widens geometrically out to ±40 mm, so the far field isn't cut off;
  - y is uniform: 25 mm behind the arc, 12 mm ahead.
- **Boundaries:**
  - the top and underside lose heat by radiation (εσ(T⁴ − Ta⁴)) and air (h of about 10 W/m²K);
  - the far edges are held at the pipe record's temperature.
- **The pipe record:** each frozen row leaving the back passes its mean temperature to a coarse 1D record of the whole joint, which keeps cooling. Rows entering ahead start from it. Preheat, interpass heat, coming back to a tie-in, and the hot pass landing on a warm root all come out of this.
- **The arc's heat:** η·V·I in Gaussian form (radius from `weld_physics.md`), aimed along the rod's axis where it meets the surface. Droplets bring their own heat (superheated metal at about 2300 to 2500 K). Together they make up the arc's share of the heat.
- **Check (`tests/check_weldphys.js`):** a flat plate, constant properties, no latent heat, a line source through the thickness, moving at v. Compared with Rosenthal's thin-plate solution (T − T0 = q/(2πkt)·e^(−vξ/2α)·K0(vr/2α)), the isotherm's width and length must agree within 15%.

## Liquid metal
- The pool is small (about 30 × 40 cells), so **only liquid cells are flowed**, at the real speed:
  - shallow-water equations (depth-averaged Navier-Stokes) for the liquid on its solid floor;
  - explicit time steps of about 0.2 ms, which capillary waves of 1 mm need; about 80 sub-steps a frame over about 1,200 cells.
  - It's cheap because the rest of the window is solid.
- **Forces:**
  - hydrostatic pressure from the through-surface part of gravity;
  - the along-surface part of gravity as a body force;
  - surface tension (pressure −γκ from the surface's curvature);
  - arc pressure (Gaussian, about current squared, plus the 6010 coating's gas jet);
  - each droplet's push where it lands;
  - drag from the floor (3μu/h).
- **Melting and freezing come from the heat:**
  - liquid depth per column = where the layer temperatures cross the mid-mushy temperature, interpolated between layers;
  - melting the floor turns floor into liquid, freezing turns it back;
  - liquid only flows onto a cell whose floor has melted, or over open gap.
- **Wetting and fusion:**
  - liquid that freezes on a floor that never melted is a **cold lap** (lack of fusion);
  - a bevel wall that never melted is **lack of sidewall fusion**;
  - a wall that melted but drained and froze lower than the plate is **undercut**.
- **The root's underside:** gap columns and melted-through land have a second free surface, the underside `zb`, flowing as its own thin film.
  - Its pressure balance: the top's pressure (arc and surface tension), gravity through the wall (which pulls it out underneath), and its own surface tension.
  - That gives penetration (the inside bead), drip-through (a hanging drop pinches off when its neck can't hold its weight; Tate's law falls out), icicles, and a hole when a column empties.
- **Ripples are not drawn.** They are the pool's real wobble (droplets landing, the arc's flicker, the shorts) frozen in place at the trailing edge.

## The rod and the arc
- **Rod length** shrinks at the melting rate MR = a·I + b·L·I², with a and b fitted per rod (`weld_physics.md`). The coating burns with it, making gas and slag in step.
- **Arc length** = the distance from the tip to the surface along the rod's axis. The hand's position comes from the controls; the tip is the hand plus the rod's remaining length.
  - Volts = V0 + E·arc length.
  - If the arc length gets past the arc's limit for the open-circuit voltage, the arc goes out.
  - If a droplet bridges the gap it shorts: the arc goes out for a few milliseconds and the current surges, then it relights with a spit of spatter. Held shorted too long, the rod sticks.
- **Droplets:** each one grows at the tip from the melted rod. It lets go when gravity along the rod, plus the electromagnetic pinch (μ0·I²/4π times a shape factor), plus the gas and plasma drag beats surface tension at its neck (2π·r_neck·γ).
  - It flies along the arc in a millisecond or two and lands with its mass, heat and momentum.
  - 6010's cellulose bursts gas inside the drop, which throws spatter (the explosive transfer seen in high-speed footage).
- **The arc's shape:** a column from the tip to the nearest molten spot along the axis, rooted where the field is strongest. Its brightness follows V·I and its length; its flicker comes from the droplets and shorts, never from noise.

## Chemistry
- **Gas:**
  - The coating's gas shield gets thinner with arc length (and is worse in wind; later).
  - Nitrogen and hydrogen dissolve in the liquid by Sieverts' law, more with a thin shield, a dirty surface or damp rods.
  - As a column cools, the gas above the solid's solubility comes out as bubbles. They rise through the liquid at their buoyant speed.
  - A bubble the freezing front reaches first is a **pore**, written into the bead record by position and size.
- **Slag:**
  - A thin layer field on top of the liquid, made from the coating as it burns. It's lighter (about 3,000 kg/m³ against 7,000), floats, and drifts on the liquid.
  - Slag under freezing metal, or a previous pass's slag left on and not melted out by the next, is a **slag inclusion**.
  - Slag freezes at its own temperature into the crust (its look is job 5).

### Step 5 as built (gas and pores, slag, the crater: done 19 Dec)
- Each column's liquid carries its hydrogen and nitrogen as amounts (ppm by mass times mm3), moved with the liquid in `S.flow` like its heat. So gas is exact: `S.gasBalance()`, off by about 1e-14.
- **Melting and freezing are booked against `Lg`**, the liquid volume each column's gas belongs to. Every move of liquid (`takeTop`, `putTop`, a drop landing) changes `Lg` with the gas; once before the flow and once after conduction, the liquid there now is compared with `Lg`, and the difference melted or froze, whichever step did it. (Two earlier ways were wrong: a snapshot after the flow missed the arc's own melting and hot liquid re-melting frozen metal, so weld metal was counted twice, 44 mm2 against a 26 mm2 melted zone; working weld metal out from the shape broke where a column's top sank below the old steel.) The weld metal tally now matches the melted zone (25.7 against 26.2 mm2; the rest is the mushy edge).
- **Pick-up under the arc:** toward f·K(T)·√p at 50 /s (Sieverts: H log K = −1900/T + 2.423; N log %N = −188/T − 1.25).
  - Shield: cellulosic about 40% H2 (unverified). Air is 1% at a 3 mm arc, doubling every 1 mm longer (stated).
  - fH = 1.9, set so the weld metal holds 30–45 ml H/100 g (S13): 39 at a 3 mm arc.
  - fN = 2.4 (stated): 95 ppm N at a 3 mm arc, 137 at 4, 167 at 5 and up (the cap). No maker publishes a 6010 nitrogen figure (searched 19 Dec).
  - Drops bring gas taken up at 2500 K.
- **Losing gas:** hydrogen goes back to the air at 0.2 /s away from the arc. Nitrogen boils off where the pool passes 3 atm (pBulk, stated).
- **Stirring:** the pool evens its gas out at 30 /s (km, stated: Marangoni flow turns a pool over in tens of ms).
- **Freezing, while the arc stirs the pool** (within tStir, 0.1 s, of the arc being on): the solute layer at the front is far thinner than the freezing outruns (Burton, Prim and Slichter: v·δ/D about 12 with δ about 25 µm from the pool's flow), so the metal freezes at the pool's own level (k_eff about 1). The liquid right at the front sits at that level over ksN (0.3), so past the cap (δ-iron at the bubble pressure, 1.6 atm: 168 ppm) the rest comes out as bubbles at the front. The front catches 1% of them (trap, stated); the rest go out through the top. Hydrogen is trapped as it freezes (it diffuses out later).
  - Replaced 19 Dec: the old rule had each column's whole frozen part share nitrogen with its liquid (the lever rule). That pinned the column's last liquid at the bubble limit, so even a 3 mm arc leaked pores, and the weld metal sat at 0.3 of the pool.
- **Freezing with the arc off** (the crater): Scheil within each column (each bit takes ksN of the liquid it froze from); the last liquid's excess goes into the liquid still beside it, and with none left it comes out as crater bubbles. Checked (`--only=crater`): breaking the arc at a 3 mm arc leaves about 29 crater pores up to 0.9 mm, all formed after the arc went out, where the steady weld before it has none. Welders fill the crater for exactly this; the game's hand can learn to (a pause or a whip back before breaking).
- **Pores:** a growing bubble draws its gas from about 1 mm round it (rP, stated), so gas for a pore joins the nearest pore that close; otherwise it starts one if there's the gas for a 0.05 mm bubble. Held per column (pG and pZ, with how it formed in pS and when in pT) and freed if the metal melts back down to them. `S.poreList()` lists them.
- **State of the checks** (`node tests/check_weldphys.js --only=gas,gaslevels`), all passing:
  - 39 ml H/100 g at a 3 mm arc;
  - no pores past the strike at 3 mm; 55 at 6 mm, 3.8% of the weld metal, the largest 0.93 mm (by arc length: 3 and 4 mm clean, 5 mm 2.7%, 6 mm about 4%; the arc goes out near 7.8 mm);
  - the long arc's weld metal holds more nitrogen (167 against 95 ppm);
  - the balance is exact; Low and Medium detail agree (N 167 and 167 ppm, pores 3.9% and 4.4%).

### Step 5 as built: slag (19 Dec)
- **Made** by the burning coating (`R.slagM`: coating mass times the rod's slag share), landed each frame on the liquid round the arc's root (`S.addSlag`), at 3,000 kg/m3 (unverified for cellulosic). A 6010 1/8 at 90 A makes about 6 mm3 a second.
- **Moves** only between columns that are both liquid (`S.slagStep`, after the flow): with the liquid's depth-averaged speed, plus the arc's gas jet spreading over the pool as a wall jet (vB 150 mm/s at the arc's pressure width, falling as s/r, stated), leaning with the rod (kd 2 times the rod's lean along the surface, stated). So it piles at the pool's back and sides and stays on the bead as that freezes.
  - Tried and dropped: a Gaussian blow under the arc only. With the depth-averaged flow (which runs back into the arc's dent) it held the slag in a ring 3 to 6 mm behind the arc, 1.2 mm thick, and the bead got almost none; without the lean, half of it ran ahead of the arc.
- **Freezes** into the crust where the steel under it is below Tf, 1,473 K (1,200 C: basic slag is fully molten at 1,130 to 1,230 C, rutile 1,240 to 1,270, S21; cellulosic unverified).
- **Buried** (an inclusion, `S.inclusionList()`): liquid metal landing on a column whose slag has frozen (`putTop`, a drop landing) runs over it; frozen slag can't float. It floats back up if the metal melts down to it or loses its cover. Slag on a column with no metal (the keyhole, a hole) goes through to the inside.
- **Balance:** made = on top + buried + through + out of the window, exact (`S.slagBalance()`).
- **Checks** (`node tests/check_weldphys.js --only=slag`), all passing: a normal root keeps the spot under the arc and the pool's front clear (5 and 4 microns), the slag rolls to the back of the pool (352) and lies on the bead as a frozen crust (344 microns); no inclusions past the strike (the cold strike itself traps a little, as real 6010 starts do); over slag left on the joint (a tie-in), a normal root melts it out and a cold fast one (70 A, 5 mm/s) buries 1.24 mm3 in 37 pieces; pushing the rod blows slag ahead of the arc (849 microns against 4 dragging).
- Not yet: slag on the bead slowing its cooling (a blanket), slag running downhill at 3 o'clock beyond what the liquid carries, and how it looks (job 5 builds on this record).

## Shrinking
- Steel heated past about 600 °C shrinks as it cools: transverse shrinkage per unit length grows with the weld's area over the wall thickness (formula and constants in `weld_physics.md`).
- The joint's record turns it into the root gap closing ahead of the arc (fit-up changes as you weld) and, with too much heat, the pipe pulling out of line (hi-lo and angle) at that spot.

### Step 6 as built: shrinking (19 Dec)
- **Each row of weld** goes on a record (`S.weld`) as it leaves the window: where it is, when the arc passed it, its weld area Aw (the weld-metal tally) and the heat put in per mm (`S.heatPerMm()`: the arc's, plus the drops' above the steel's own temperature, about a quarter of the total).
- **Its final shrinkage** across the joint: s = 0.2·Aw/t + 0.05·d (Blodgett, unverified). A root at 90 A, 2.5 mm/s: 22 mm2, 0.80 mm; at 110 A, 2 mm/s: 37 mm2, 1.26 mm. (TWI gives 1.5 to 3 mm for a whole 60 degree V butt weld.)
- **It comes on as the row cools** from 600 C (SHR.Tl, stated: where steel takes up load) to the air, by the thin-plate (2D Rosenthal) cooling of the centreline, T − T0 = (H/t) / (ρc·√(4πaτ)). Checked against the engine's own heat solution 15 and 20 mm behind: 1,158 against 1,203 K and 1,040 against 1,019. So the weld pulls only some 25 s after the arc passes, 60 mm or more behind it, far outside the window.
- **The gap ahead** closes by the mean shrinkage of the last 50 mm of weld (SHR.Lr, stated), easing to none at the next tack 160 mm on (a quarter of an 8 inch pipe with four tacks, stated). Within one rod it barely moves (0.03 mm); it grows as that weld cools (0.22 mm a minute on, 0.31 five minutes on). So the next rod, or the next quarter, starts into a tighter gap, as on real pipe. Unverified: the hinge model and its lengths; Lincoln has welders work opposite each other so the gap doesn't open or close (S5).
- **Cold rows ahead** (never melted, no liquid or slag, top under 600 K) take the gap as it is (`S.reshapeAhead()`, every frame); the steel the pipes bring in is booked as inV, so the metal's books still balance. New rows are made with it (`S.shape(x, y)`, `S.gapAt(y)`).
- **Checks** (`node tests/check_weldphys.js --only=shrink`), all passing: the cooling against the engine; the root's shrinkage; the gap closing with time and less toward the tack; the cold joint ahead closed two minutes on (1.75 mm gap, 1.08 mm2 of steel per mm moved in), metal balanced; a hotter, slower root shrinks more.
- Not yet: the pipe pulled out of line (hi-lo, angle) with too much heat; the gap opening instead (it can, at other speeds and with other tacking); shrinkage across a whole joint's passes (the hot pass, fill and cap add to it when they're built on the engine).

## Particles (sparks, smoke, the coating's flame)
- **Spatter:** born from the shorts and gas bursts with real sizes (0.1 to 1 mm) and speeds. Each flies under gravity and air drag (by its size), cools by radiation (its colour from its temperature), and bounces off or sticks to steel.
- **Smoke and flame:** particles that carry temperature, rise by buoyancy and are dragged by the air.
  - The curl comes from a turbulence model (curl noise scaled by the plume's speed). This is a stated model, not computed flow.
  - The flame's glow is its soot's temperature.

### Step 7 as built: particles (19 Dec)
- **Spatter** (`S.spk`): the drops the rod model throws on shorts and bursts (`R.spat`, about 11% of the rod melted at a 1.6 mm arc) fly under gravity and the air's drag (sphere, Cd 0.47) and cool by radiation (emissivity 0.6, stated) and the air (Ranz-Marshall), through freezing (`mat.TOf`). Landing on steel: into the pool if the column's liquid; still soft (1700 K or more, stated) it sticks (`S.stuck`, the balls the chipping hammer knocks off); hard, it bounces (keeps 30% of its speed into the steel, 70% along it, stated) and rolls off. Beyond the window the steel is the pipe's outside, curving away round an 8 inch pipe; over the open gap a spark falls through.
- A 6 s root at 90 A: 412 mg thrown, 198 stuck (half within 4 mm of the joint's middle, the groove and bevel faces), 5 back in the pool, 188 off the pipe, the rest in the air; balance exact. A 0.3 mm spark stays soft about a tenth of a second. Fall from rest settles at 7.35 m/s against 7.37 from drag = weight.
- **The flame and smoke** (`S.smk`): each frame's coating gas leaves the pool at the arc as one parcel (1900 K, 0.5 m/s up, stated). It rises by buoyancy, (T/Ta − 1) g, takes in still air over its surface at 0.1 of its speed (the plume entrainment coefficient), and curls (a divergence-free pattern at its own size, 30% of its speed, stated). The air it takes in burns its fuel: stated 40% hydrogen, 45% CO, the rest CO2 and steam (the hydrogen share unverified), so 12 MJ and 3.1 kg of air a kg of gas, no hotter than 2,400 K. So it stays hot until it has taken in enough air, then cools into smoke.
- Results: the flame (gas over 1,000 K) reaches 8.6 mm over the pool (none at all without the burning); smoke rises 0.3 m/s and spreads at 0.13 of its height (a plume's about 0.1 to 0.25). Its glow and colour for the picture come in C2.
- Caps per detail level (`DETAIL.spk`, `smk`): 150 and 300 sparks and smoke parcels at Low up to 4,000 and 8,000 at Ultra; a 6 s root at Low peaks at 79 and 66. Cost: nothing measurable (Low 10 ms a frame as before).
- Checks (`--only=particles`): the spark's fall against drag; spatter's books and where it sticks; the flame's height; smoke rising and spreading; no flame without the burning.

### Speed, part 1 as built: the shortest ripples (19 Dec)
- Where a Medium root frame's time went: the flow 17.6 of 22.8 ms, the heat's conduction 3.8, everything else under 1. The flow ran 600 sub-steps a frame (the cap; it wanted 617, and High wanted about 1,700) because the fastest wave the grid holds sets the step, and that's a ripple two cells long.
- Same sums, laid out better (no small helper functions in the hot loop, the two directions apart): 17.6 to 15.3 ms, results identical to the last digit (a fingerprint of the whole state after a 3 s root).
- The physics: shallow-water flow makes short ripples feel the full depth, so they run far too fast (a 2 mm ripple 1.5 ms against the real 2.4; real ones only stir the liquid about their own length down, w^2 = (g k + gamma k^3/rho) tanh(kH)). The flow's pressure is now smoothed at the grid's own scale, (1 − B hx² ∂²/∂x²)(1 − B dy² ∂²/∂y²) with B 0.5 (stated), solved exactly along each run of liquid (walls at the dry ends). Ripples move toward the real rule and not past it: 1 mm at Low 0.59 to 0.93 ms (real 0.86), 2 mm 1.51 to 1.94 (2.44), 4 mm, the pool's size, only 9% (5.14 to 5.62; 7.13). Sub-steps: Low 250 to 83, Medium 667 to 250.
- Tried and dropped: the full finite-depth rule (H²/3 in place of B hx²). It got the ripples right (2 mm: 2.35 to 2.47 ms against 2.44), but changed the pool's own flow enough that the arc dug the root through (8 holes, the bead gone), even at three times the sub-steps; the root's other stated numbers were set with the old flow. Smoothing each column only by its own depth also blew up (liquid leaving a deep column into a thin film carried a depth the film's smoothing didn't cover).
- Result: a Medium root frame 12.4 ms (the flow 7.2, conduction 3.8), Low 5.4; the pool the same (5.2 by 8.4 mm); all 52 checks pass (one judged the slag over the whole window, ahead of the arc too, where a speck lay on steel not yet welded; it now judges from the strike to the arc).
- Checks (`--only=ripples`): the ripples against the real rule, with and without; the sub-steps saved.
- Still to do (part 2): the heat's conduction (3.8 ms), the engine in its own thread beside the drawing (the target's 60 frames a second at Medium with the drawing), High and Ultra on the graphics card (High 95 ms a step now).

## Detail levels (PC first)
| | Low | Medium | High | Ultra |
|---|---|---|---|---|
| fine cell (mm) | 0.4 | 0.25 | 0.15 | 0.1 |
| layers through the wall | 3 | 4 | 6 | 8 |
| spatter alive (max) | 150 | 400 | 1500 | 4000 |
| smoke and flame (max) | 300 | 800 | 3000 | 8000 |
| where | CPU | CPU | GPU heat and liquid | GPU |

The physics is the same at every level; the checks run at two levels and must agree. The phone gets Low, later.

## The bead record (what the game, the grading, the cut test and the X-ray read)
Per sample along the joint (the existing BEADLOG resolution), from the frozen rows:
- the frozen profile across the joint (top and underside);
- fusion into each wall;
- undercut depth;
- pores (position, size);
- slag inclusions;
- drips and icicles;
- the hottest the steel got (for its oxide colours);
- the shrinkage.

The existing field names (w, pen, lf0/1, uc0/1, drip, wd, rp, h, dp) are filled from these.

## M5's keyhole (19 Dec, night: found while wiring M6's roar; PARKED after three rounds, waiting on Shad)
- **What's wrong.** The engine's root opens no keyhole. At 90 A (and up to 125 A, 2.5 to 5 mm/s, rod upright or dragged, tip held low at the coating's height) the arc's share over an opening (`S.through`, `R.pk`) stays under 0.01, against 0.45 for a keyhole the core's size. A real 6010 root holds a hole about the core's size at the front of the puddle: the dark notch through the lens, the root's penetration, and the source of the pipe's roar.
- **What was found, by centre-line traces of the gap (scratch probes, 19 Dec):**
  1. The pool's front runs 2.5 to 3 mm ahead of the arc along the open gap. It comes from the pool flowing forward along the gap into empty columns, which `putTop` fills from z = 0 as if the gap had a floor. Blocking flow along y into empty columns stops it; blocking flow along x alone does not.
  2. The bridge rule (`o.bridge`, off by default): liquid bridges into an empty gap column only between two melted walls. It pins the front at the melt line, about 1.2 mm ahead of the rod's tip (1.6 mm ahead of the arc's root). Engine checks all pass with it on. Still no keyhole: the gap is full under the arc.
  3. A stronger arc doesn't open it: the arc's pressure times 3 changes nothing, times 10 only drips metal through (21 mm3 in 2.5 s) with the gap still full ahead.
  4. The arc's sweep (the part of its push along the surface from the rod's lean, acting as a shear on the liquid's top) changes nothing measurable at 15 degrees of drag, even times 3 and with the bridge rule. Taken back out.
  5. The arc's root always lands on the pool just behind the tip (the nearest metal, liquid a little favoured), so its pressure pushes the front forward, never back.
- **The physics that should decide it.** A static bridge across a 2 to 3 mm opening is held against the arc's 100 to 300 Pa (surface tension holds up to about gamma / a, 1,000 to 1,500 Pa), so a keyhole isn't blown open. Pipe-welding practice (LWTech's open pipe-welding text, https://openwa.pressbooks.pub/lwtechweldingpipe/?p=69): hold the rod in place until the keyhole forms, then lengthen the arc to about one rod diameter and travel; to end, push through the keyhole. So the keyhole forms by melting the land through where the arc sits and the liquid draining into the pool behind and the inside bead, with the arc then kept at the front.
- **Next experiments, in order:** (a) where the arc's root lands on a DCEP 6010 root (the work is the cathode; cathode spots on steel are mobile and need not favour the liquid): drop the liquid's preference and let the root sit at the keyhole's front walls; (b) the melt line too far ahead (the liquid's raised conductivity, stated x2 to x3, carries heat forward); (c) the drops landing behind the keyhole, on the pool, as the drag angle sends them; (d) a strike held still until the land melts through, then travel, as the text says. Measured each time by the centre-line trace and `S.through`; done when the good root holds a keyhole about the core's size at the arc that closes behind into the root with its inside bead, and the engine and sound checks pass.
- **Round 2 (19 Dec, night; options OFF by default, `tests/keyhole_trace.js --o=... --ro=...`):**
  6. The deposit's floor: `S.deposit` fills an open-gap column from z = 0 when a drop lands over it. With drops kept out of the open gap (`o.noFloor`, also with `meltedWalls`: only between two melted walls) and the bridge rule, the gap never bridges at all: the metal piles on the bevels (an open root, the tip climbing to 5.8 mm with the arc held at 1.6), the "keyhole" is the whole gap.
  7. Why: `findRoot` is deterministic, so over a symmetric open gap the arc always lands on the same side and only one land edge heats. With the root jumping among near-equal spots (`rod` option `rootJump` 0.3) both lands melt, the gap bridges, and the pool fills forward to the melt line again (share 0.08 to 0.10): the same as the bridge rule alone.
  8. So every variant ends one of two ways: the gap filled up to the melt line (ahead of the arc), or never bridged. A keyhole needs the bridge's front to sit under the arc while the walls ahead are already melted. Next lever: how far ahead the walls melt (the liquid's raised conductivity, stated x2 to x3 for stirring, carries heat forward; real Marangoni flow in steel with sulphur runs inward and down, not forward), and what thins and removes the bridge's front under the arc (its heat, evaporation, the drops landing behind). Measure the melt line's lead over the arc against footage of a root's keyhole (the hole's front edge is the melt line).
- **Round 3 (19 Dec, night; PARKED after it, waiting on Shad; `tests/keyhole_trace.js --melt --kliq=...`):**
  9. The melt line's lead: at 90 A, 4 mm/s, the land edges' tops melt 1.0 to 1.25 mm ahead of the rod's tip and right through 0.5 mm ahead; the arc's root sits 0.35 to 0.45 mm behind the tip. The liquid's raised conductivity barely moves it (kLiq 2.5, 1.5, 1: top 1.25, 1.0 to 1.25, 1.0 to 1.25). So the melt line is not too far ahead: a core-sized keyhole (3.2 mm) round the arc would reach about that far. What's wrong is that the gap ahead of the arc fills with a thin sheet (0.7 to 1.2 mm thick at 0.5 to 1 mm ahead, against the 2 mm gap) instead of staying open.
  10. The plain engine (no switches) lays 25 mm3 a second at 90 A (about 30 to 36 is usual for a 1/8 6010) and leaves a root 2.3 mm thick in the gap with a concave face and almost no inside bead (0.13 mm; a good root shows about 1 mm): the same missing keyhole seen from inside.
  11. The sheet rule (`o.sheet`, OFF by default; true or a factor on the opening's width): Taylor and Michael (1973, "On making holes in a sheet of fluid", J. Fluid Mech. 58) show a hole in a liquid sheet larger than about its thickness grows and a smaller one closes; for the open gap (a slot of width w) moving the front on by dy makes 2 w dy of new top and bottom and wets 2 th dy of wall, so the gap bridges only where the sheet is thicker than w and pulls back where it's thinner. Added both ways (no bridging from a sheet thinner than the opening; a sheet liquid to its bottom beside the open gap and thinner than it opens, its metal going to its wet neighbours), held where both lands' bottom corners at the gap are still solid (Gibbs: a contact line pins at a sharp edge). It opens the root: the arc's share through it reaches 0.3 to 0.49 (0.45 is a core-sized keyhole). But it doesn't hold a keyhole: at factor 0.5 to 1, with and without the bridge, no-floor and root-jump switches, the gap ends either open behind the arc (the metal heaped on the bevels, the tip climbing to 9 mm) or bridged solid ahead (factor 1, after 4 s). Sending the opened sheet's metal only to thicker neighbours (`o.sheetTo: 'thick'`) built thin towers 5 to 9 mm tall in the gap (drops landing on them, the bridge rule keeping them from spreading); to every wet neighbour (the default) it didn't.
  12. What's left, for whoever picks it up: the engine's root is about 20% light on metal and puts none on the inside, so a sheet thick enough to hold behind the keyhole (over 2 mm across a 2 mm gap) isn't there; and the height field can't hold a sheet with a free underside pinned at the lands' corners and bulging below (the inside bead). Next tries: the burn-off and deposit at 90 A against a measured 1/8 6010 rate; the inside bead (liquid through an opening wetting the lands' undersides); then the sheet rule again. Shad's memory of where the keyhole sits (under the tip, or just ahead, and how big) sets the target.
- An unmeasured source to fetch: the 1989 paper on measuring covered-electrode arc force (https://informahealthcare.com/doi/abs/10.1080/09507118909447661).

## Step 8: the full root round the pipe (plan, 19 Dec, night; ROADMAP Chapter 1 job 3, the twin's step 8)
The aim: the engine runs a whole root, 12 to 6 o'clock on both sides, with a welder who changes amps, angle and speed the way a real one does, and the pool behaves by its place on the pipe (flat on top, running ahead down the side, hanging underneath). Jobs, one at a time, each with number checks and a before, after and real picture:
1. **Gravity by clock.** On a level (5G) pipe, travelling downhill, at clock angle th (0 at 12, 90 degrees at 3): g = [0, sin th, -cos th] in the window frame (x along the pipe, so no part across the joint). At 12 it presses the pool into the joint, at 3 it runs it ahead, at 6 it pulls it out of the pipe (the inside bead sucks back, the outside hangs). The engine already takes g from the pose each frame (S.g, used by the liquid, the root's underside, the slag film and the particles); what's new is the driver moving it with the arc (th = th0 + y / R, R the root's radius) and checks that the pool behaves by position. The window's own curve (about 20 degrees of an 8 inch pipe over 37 mm; the pool's ends 0.45 mm low at 12 o'clock over +-10 mm) is left out unless the checks need it. Probe: `node tests/full_root.js` (fixed clocks, then round the pipe).
2. **A welder round the pipe.** The driver as a real welder: drag from the game's `RODPAD.ideal(clock)` (12 degrees on top, 23 down the side, 8 underneath with a push, `need`), the amps called down 10 past about 4:30 (the game's `wantAt`), the travel speed read off the pool (kept about the rod's size: speed up as it runs ahead or grows, slow as it shrinks, Lincoln's keyhole rules), and the rod change near 5 o'clock (a flick out, the crater, the new rod struck ahead and dragged back in). Check: a whole side with the inspector clean past the strike and the tie-in; the 12 o'clock speed carried down the side runs ahead (cold lap); full amps at 6 drips or sucks back.
3. **Arc blow** (M1's leftover): the work current's path through the pipe to the ground clamp makes a lopsided field at the arc, which pushes the arc away from the clamp (Lincoln), more at the joint's ends; residual magnetism a stated input. Check: the arc's offset by clamp position and amps.
4. **The tie-ins round the ring**: the second side starting over the first side's start at 12 and finishing over its stop at 6, the pipe record carrying the first side's heat round.
Then the clip: the whole root through the lens, graded against real footage of a root going round (Taylor Welding's bottom, WeldTube's 6 inch).
- **Job 1 DONE (19 Dec, night; numbers, nothing new on screen): gravity by clock.** The engine already behaves by position once the pose carries g by clock; nothing in it needed changing. `node tests/full_root.js --check` passes: on top too hot drips through the root (1/8 at 125 A, 1.5 mm/s: 218 mm3 at 12, none at 6); down the side the metal runs ahead into the open gap (its height 2 to 5 mm ahead of the tip, the game's 5/32 at 130 A, 4.5 mm/s: 1.22 at 12, 2.08 at 3; at 3 mm/s 1.65 and 2.62; at 1.5 mm/s it filled the groove ahead to the top); underneath the root's inside sucks back (0.31 proud at 12, -0.29 at 6), too hot deeper (-1.41, the outside hanging to 6.61 against 3.28 at 12); the good hand fuses clean at 12, 3 and 6. Found, not fixed: (a) the run-ahead rides on the parked keyhole's flaw (the gap ahead fills at 12 too, 1.2 mm high); (b) at 3 o'clock the inside bead is exactly flat: the underside is held only by the wall-ward weight and the arc's push (both nil behind the arc there), and the pool's own surface pressure from its top isn't in it; (c) nothing drips off the outside overhead (a hanging drop needs about 2 pi r gamma / (rho g), over 100 mm3 at r = 1 mm, so that may be right for a 5 to 50 mm3 pool; Shad's word decides); (d) a good hand with no push sucks back 0.29 mm at 6: the welder's push underneath (job 2) should bring it back.
- **Job 2 DONE (19 Dec, night; numbers): a welder round the pipe** (`play/pipewelder.js`, `PIPEWELDER.create(W, S, o)`; probe `node tests/full_root.js --round [--stiff --stub=170 --push= --kr=]`). He leans the rod by the game's `RODPAD.ideal` (12 degrees on top, 23 down the side, 8 underneath), pushes in underneath (`need`, the arc aimed 1.6 to 1.0 mm), calls the amps down by twos from about 4:18 (130 to 120, the game's `wantAt`), keeps the puddle the width he likes and speeds up as metal runs ahead into the gap, and changes rods at a 45 mm stub (a 5/32 at 130 A did the whole side in 72 s, so a change is forced with `--stub=170` for the check). `node tests/full_root.js --check2` passes: a clean side 12 to 6 (no burn-through, fused, no cold lap, no pores); the 12 o'clock hand carried down leaves 4.8 mm of cold lap (2 to 3 and 5 o'clock) and 13 pores; he goes 5.2 mm/s at 12:30, 6.2 at 3 and 4.1 at 5:30; the amps 130, 128, 126, 124, 122, 120; a rod change at 3:58 ties in fused. Found on the way: (a) with a mild speed-up on run-ahead (kr 0.25) he left 11.6 mm of cold lap at 3 o'clock; a real welder's harder speed-up (kr 1) clears it, as Lincoln's rules say; (b) pushing in underneath doesn't change the inside's suck-back (-0.24 at 5:19 with or without): the gap ahead is already filled, so there's nothing for the push to drive metal through (the parked keyhole again); (c) the tie-in is cold (3.6 mm of cold lap, 11 pores from the stop's crater, as an unground stop really is); warming the crater 2 s made the cold lap worse (8.4 mm) and the pores fewer (7): the tie-in is job 4's.

- **Job 3 DONE (20 Dec; numbers): arc blow** (`play/weldphys.js` `o.blow`, OFF unless set; `node tests/check_weldphys.js --only=blow`). A field across the arc pushes on its current, I La (j x B), against the column's stiffness, the axial momentum it carries (Maecker's kM mu0 I^2/4pi, kM stated 1.5, plus the coating's gas jet and the drops, as in the arc's push on the pool): tan th = I La |j x B| / F. The foot is found on the rod's line by the usual rule, then carried La tan th sideways and the metal found straight from the tip toward there (the arc's length the new distance). Searching round a tilted axis with the nearest-metal rule was tried first and undid a strong blow (60 G moved the foot less than 40 G; a longer arc not enough). Inputs: `Br` [across, along] gauss, the pipe's residual magnetism in the gap; `clamp {side}`, the ground on one pipe (the work current's tube field, mu0 I/(4 pi R) round the pipe at the joint, away from the clamp); `R`, `kM`. Results (1/8 6010, 100 A, 3 mm arc, 15 degree drag): 20 G tilts 13.5 degrees, the foot 0.64 mm off the rod's line (specs' limit, DNV-OS-F101 20 G average; the arc unsettles, Energiforsk 2023:982); 40 G 27 degrees, 1.6 mm (deflects, the same study; half a root gap or more); 60 G 39 degrees, 2.1 mm (TWI: arc blow from about 50 G). A field across the gap blows along the joint (back 1.6 mm; forward only 0.1, the bent arc landing on the pool's front, the metal in its way); along the joint, across into a bevel (1.6 mm). More amps stiffen it (80 A 30, 100 A 27, 130 A 22 degrees: its jet goes as I squared, the push as I; unverified against practice, where "less current" is the usual advice for the self-field blow at plate ends, not modelled). A 4.5 mm arc's foot moves 3.2 mm at 40 G against 1.6 at 3 mm (Lincoln: hold a short arc). The ground clamp on the pipe: 0.6 degrees, away from the clamp. Not modelled: the arc's own field crowding at cold steel (tacks ahead, the joint's start and stop, plate ends), which pulls it toward the steel; it belongs with job 4's tie-ins. Sources: DNV-OS-F101; Energiforsk report 2023:982 (weldability of district heating pipes, DN150); TWI FAQ "How do you prevent arc blow?" (https://www.twi-global.com/technical-knowledge/faqs/faq-how-do-you-prevent-arc-blow).

## 9f: the engine's keyhole and the root's inside (20 Dec, ROADMAP step 9f; all OFF by default, the engine's checks unchanged)
- **The switches** (`play/weldphys.js`; `tests/root_section.js` measures the root's cross-section behind a steady hand):
  - `jet`: the arc's push centred on the rod's axis where it meets the arc's root's height, narrowed by the coating's cup (`jetS`, stated 0.7 mm), and the arc's heat landing there too (the nearest-metal root pinned to one land, where a real open root's arc wanders over both). The sheet rule with the pool and the arc in it: a front of liquid depth th steps into an open slot of width w only where P_pool - P_jet + 2 gamma (1/w - 1/th) > 0 (wetting the slot's walls pulls it in, its own rim pulls it back, Taylor and Culick), using the liquid's depth (a land melted only on top can't bridge), the pool's smoothed pressure from behind the front, and nothing at all within the plasma channel's radius of the axis (Elenbaas and Heller, I = pi Rc^2 sigma E: 1.8 mm at 90 A). The push that goes down the open hole lands on its walls (`S.jetRim`, `rimW`). Drops don't land in the open slot under the jet.
  - `mar`: Marangoni flow from the steel's sulphur (wt%, 0.005 tried), Sahoo, DebRoy and McNallan's dgamma/dT (S16): negative above about 1,900 K, so the surface pulls away from the arc. Capped at 1 m/s (the boundary layer's limit).
  - `tack`: a tack weld (mm) ending at y = 0, the gap filled to the land, to start on.
  - With `bridge` and `Twet` 1760 (wetting only melted steel), `gamma` 1.2 (the weld metal's surface tension near its freezing range from S16 with 0.04% oxygen and 0.005% sulphur, stated; the engine's default 1.5 is clean iron's side) and the hand riding the bevels on the coating (the tip's core at 2.8 mm, `--tipz`), the rod's root jumping (`rootJump` 0.3).
- **What it does** (90 A, 3 mm/s, 15 degrees drag): a keyhole that travels with the arc (the arc's share through the root 0.47; 75 A 0.42, 110 A 0.53), the pool's front about 2 mm behind the tip, the root closing behind it every row (no holes), fused through both lands (0.1 to 0.4 mm below the inside; 75 A only 0.07, 110 A 0.33), nothing dripped, its face 2.6 to 3.5 mm deep in the 6.35 wall (a real root's 2.6 to 3.5).
- **Tried and found** (in order): the jet alone with the pool's pressure: the pool still floods the slot to the melt line 1.5 to 2 mm ahead (its front's 2 gamma (1/w - 1/th), about 500 Pa for a 3 mm pool in a 2 mm slot, beats a 6010 jet's 540 Pa peak, and nothing pushes back ahead of the jet); stronger or narrower jets only drip; Marangoni alone barely moves it; the front's own bulge over the slot's edge read as 4 to 14 kPa of grid-scale curvature (now the smoothed pressure from behind it); sideways entry from one land filled the slot from a floor (the zipper); taking the column's push onto the front as a pressure made it bistable (never bridged or bridged solid). What holds: the plasma channel the arc burns down through the slot, and a sheet as deep as its liquid.
- **Still short: the inside bead**, 0.2 to 0.4 mm (a real 12 o'clock root about 0.8 to 1.5). The underside hangs to its pressure, and behind the hole only the root's weight is left (about 250 Pa; gamma 1.2 gives 0.3 to 0.4 mm). A real one needs about 700 to 1,000 Pa held while it freezes. Neither the push down the hole (spread 0.75 to 2.5 mm behind it: no change) nor the face's crown supplies it; the static balance in a wetted V would even give suck-back. The likely cause is the metal pushed through the keyhole freezing in place against the lands' cold undersides before it can relax, which the columns (both faces sliding together, the underside's shape set by pressure alone) can't hold. Next lever: an inside layer with its own volume that freezes from the lands' undersides in.
