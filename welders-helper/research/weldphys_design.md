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

### Step 5 as built (gas and pores; slag next)
- Each column's liquid carries its dissolved hydrogen and nitrogen (ppm by mass), moved with the liquid's volume and heat in `S.flow` as one more reservoir, so gas is exact like mass and heat. The pool is well stirred, so a column's liquid is one mix.
- **Pick-up under the arc.** Liquid within the arc's spot moves toward a(T) = f·K(T)·√p at about 50 /s. K is Sieverts' constant for liquid iron (H: log K = −1900/T + 2.423, ppm/√atm; N: log %N = −188/T − 1.25). p is the gas's share of the shield:
  - a cellulosic shield is about 40% H2 (unverified);
  - the air drawn into the shield grows with arc length (stated: 1% at the working 3 mm, plus 2.5% for each mm longer), and is 79% N2;
  - f = 1.6 for the arc's split (monatomic) gas, set so a 6010 at its working arc gives the measured 30–45 ml H per 100 g (S13).
- **Losing gas.** Away from the arc, the pool's top surface gives gas back toward the plain air's level (H about 0, N 0.79 atm) at about 5 /s. That's a stated rate.
- **Freezing.** Where a column's liquid gets shallower by freezing, the solid keeps what δ-iron holds at 1 atm, as a share of the liquid (about 0.3 for both gases: H 6.9 against 23 ppm/√atm at the melt; N 0.013 against 0.044%, unverified). The rest goes into the liquid still above it.
- **Bubbles.** Bubbles form in that liquid when its gas would stand at more than 1 atm plus the surface tension of a 0.05 mm bubble (1.6 atm in all). They rise at their Stokes speed (25 mm/s at 0.1 mm across). A bubble that reaches the top first escapes. One the freezing front catches is a **pore**, in `S.pores` with its place and size.
- **Checks:**
  - a 3 mm arc gives 30–45 ml/100 g hydrogen and no pores;
  - a long arc (7 mm) gives pores;
  - gas in equals gas in the liquid, plus the solid, plus pores and escaped (exact).

## Shrinking
- Steel heated past about 600 °C shrinks as it cools: transverse shrinkage per unit length grows with the weld's area over the wall thickness (formula and constants in `weld_physics.md`).
- The joint's record turns it into the root gap closing ahead of the arc (fit-up changes as you weld) and, with too much heat, the pipe pulling out of line (hi-lo and angle) at that spot.

## Particles (sparks, smoke, the coating's flame)
- **Spatter:** born from the shorts and gas bursts with real sizes (0.1 to 1 mm) and speeds. Each flies under gravity and air drag (by its size), cools by radiation (its colour from its temperature), and bounces off or sticks to steel.
- **Smoke and flame:** particles that carry temperature, rise by buoyancy and are dragged by the air.
  - The curl comes from a turbulence model (curl noise scaled by the plume's speed). This is a stated model, not computed flow.
  - The flame's glow is its soot's temperature.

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
