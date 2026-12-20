# Spatter that burns and bursts (step 9a(2), try 3, 20 Dec 2026)

Why: the real 6010 root through the lens (4fuSXbIuuiU at 1:55, frame f0062) shows one thick orange streak from a big drop (like ours) and a
starburst: a drop that burst in the air into 15 to 25 thin, pale, forking lines. The engine threw only whole drops, so it could never make the
hairlines or the forks. In the engine now (`play/weldphys.js`, `PK` and step 7): every flying drop burns in the air, and a drop's carbon
bursts it into fine pieces.

## The physics, and where each number comes from
- Burning: Fe + O -> FeO, 272 kJ a mole (NIST heat of formation of FeO), so 17.0 MJ a kg of oxygen, 3.49 kg of iron with it.
- The oxygen comes in through the drop's boundary layer, as its heat leaves (Lewis number about 1): hc / cp at the air's 23.3% oxygen by mass.
  A diffusion limit; the measured burning is below it, so a share eta of it, fitted: 0.78 makes a 0.05 mm drop in still air burn at 2,500 K.
- Measured burning iron particles in air: single particles 2,300 to 2,800 K; a drop-tube furnace about 2,500 K in air (2,800 K in pure
  oxygen); a flat-flame study (63 to 75 um) found the diffusion-limited model overestimates the rate and the peak temperature; particles over
  5 um ignite in air near 1,080 K; iron melts at about 1,810 K and FeO at 1,650 K.
- The air round a hot drop is hot: its conductivity and viscosity are now taken at the film's mean temperature (as T^0.8 and T^1.7). This
  cools drops by the air about 3 times faster than the old room-temperature values did; the burning gives about that back.
- Bursts: iron particles with carbon in them micro-explode when carbon monoxide builds up inside, more readily with more carbon, strong and
  weak bursts told apart by how many pieces fly (Leicester's study, below). The timing has no measured source: here a drop bursts once the
  oxygen it has taken in reaches its carbon's own (16/12 of 0.1% carbon) times a random 0.5 to 1.5. The pieces fly out at the speed the
  bubble's surface energy gives them (a bubble of 0.8 of the drop's radius, overpressure 2 x 1.5 N/m / its radius): about 2 m/s from a 0.4
  mm drop. Half the drop goes as 8 to 24 pieces (the reference's starburst has 15 to 25 branches); the carbon leaves as the gas.

## Numbers (`node tests/spatter_burn.js`, `--fit`, `--root=4`)
- A 0.05 mm drop at 2,500 K in still air: burning 2,440 K at 5 ms, 2,370 K at 20 ms, its iron gone in 33 ms; not burning 1,820 K at 5 ms,
  1,070 K at 20 ms.
- A 0.3 mm drop at 4 m/s: burning 2,430 K at 20 ms and 2,240 K at 100 ms; not burning 2,300 and 2,060 K (big drops lose more by radiation,
  which the burning can't match, so they still cool, more slowly).
- A 90 A root, 4 s: 220 bursts a second, 14,000 pieces; the pieces just born are a median 77 um across (10% 37, 90% 209), 4.1 m/s, 2,390 K;
  bursts a median 66 mm from the arc (10% within 25 mm), about 9 pieces a second born within 15 mm of the arc.
- Checks (`node tests/check_weldphys.js --only=particles`): the burning drop holds 2,300 to 2,800 K; a burst keeps the metal and momentum
  and gives the pieces the bubble's energy; the books balance with the oxygen burnt in and the dust; the arc's own drops still stick half
  within 4.0 mm of the joint's middle (as before), the burst pieces half within 36 mm.

## Sources
- Burning iron particles, temperatures: https://par.nsf.gov/servlets/purl/10546241 ; https://doaj.org/article/8bd131eab85d421589876623befed1ff
- Diffusion-limited model overestimates (63 to 75 um, flat flame): https://arxiv.org/pdf/2212.06432v2
- Ignition of fine iron particles: https://arxiv.org/pdf/2110.15461
- Micro-explosion with carbon: https://figshare.le.ac.uk/articles/journal_contribution/Micro-explosion_of_burning_iron_particles_with_carbon_impurity/28322792
- Spark testing (mild steel's sparks fork): https://en.wikipedia.org/wiki/Spark_testing
- Real frame: research/ref/lens/root/4fuSXbIuuiU_0115_clip/f0062.jpg (local only)

## The camera's white (try 4, 20 Dec)
- Measured on the real frames: the thin burst lines are pale (blue 0.82 of red, green 0.82), the cooling bead is pink-grey (0.66), and the one
  thick streak and the pool are orange. Our try 3 lines: 0.34 to 0.52. Not the video's compression: our frames sent through the real clip's
  own encoding (H.264, 1280 x 720, 1.45 Mbps, 4:2:0) stayed 0.37 to 0.53. Not colour coarseness: blurring the colour (not the brightness)
  by up to 6 pixels moved them only to about 0.5.
- What fits: a camera whose white balance is warm. Our camera kept a 6,500 K body white; with its white at about 2,800 K, a 1,500 to 1,700 K
  bead comes out 0.66 and a 2,500 K burning piece 0.82 (blackbody through the camera's colours, the sRGB curve), two separate things in the
  frame agreeing, and the arc comes out blue-white, which is what the judges of the parked arc and pool (M2 and M5) said ours lacks.
- Built: `SPEC.camWB(W)` (gains, green kept at 1) and `uWBc` in the final pass; the lab's `wb=` (kelvin, camera only, default 6500, so nothing
  else changes). Try 4 used `wb=2800`.
- Rendered, it overshoots: the streaks come out 0.96 to 1.56 (the arc mirrored in the drops and the arc-lit steel get the blue gain too) and
  the steel beside the arc purple (1.3). The fit above was for blackbody light alone, before our film curve, and the camera's deep-red leak
  (8%, fitted earlier to the same reference's pink bead under a 6,500 K white) now partly counts the same thing twice. Next, in step 9c (the
  camera model): fit the white and the leak together on the whole frame (the bead, the pool, the streaks and the arc's tint at once), then
  regrade the jobs graded with the camera against this reference.
