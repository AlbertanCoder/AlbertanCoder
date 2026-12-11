# Welder's Helper Simulator: build notes

Everything about the game lives in `index.html` (one file; Three.js r149 loads from the jsDelivr CDN). These notes record what the game is supposed to be, so work can continue in any Claude Code session.

## Status

- **Round 1 (done):** one full playable winter shift.
- **Round 2 (done):** career mode. See "Round 2: what's built" below.
- **Accuracy pass (done 2026-12-08):** all 13 owner answers are built and tested (see "Accuracy pass" below). Not built: a 3D pickup for Dylan, which waits for the Round 3 camera work.
- **Round 3 (next):** polish.
- Not yet tested on a real phone outside the Claude app preview. The owner plays on an **iPhone, held sideways**.

## The game

You are the helper for **Griff "Griff" Gunn of Top Gunn Welding**. Griff is the **bead / root welder** on a **poor boy crew** pipeline spread in the **northern Alberta bush**. Pipe is 8"–16", SMAW, **6010 root, downhill**. **Changed 2026-12-10 (Shad):** you are mostly the helper; before any pass you can choose to take over as Griff under the hood and run it (root, hot pass, fill, cap); you switch back to the helper for rod changes and clean-up. Plan: `~/.claude/plans/functional-singing-marble-*.md`.

### People

- **Griff** is real and agreed to be in it.
  - Tough love, fast and loud. Full swearing is allowed.
  - **Work gags only: no drugs, no divorce, no personal-life jokes.**
  - Real catchphrases: "I'm dialed", "fucking dialed", "hurry up fuck", "you're sprayed right out". Local slang: "hailed out", "right out of it".
  - Wears a light grey pipeliner hood with the Top Gunn sticker (from the owner's photo, 2026-12-08), plus a few small coloured stickers.
- **Dylan, the foreman,** is real and keeps his real name.
  - Split-second mood swings, from super friendly to screaming lunatic.
  - Shows up when the helper is slow or the hot pass catches Griff. Each visit is a strike; 3 strikes and you're fired. He also spaces about 3 joints in 10 himself (never the first joint, never in orientation); that is not a strike.
  - **No drug references.** His fuel is energy drinks, gas-station coffee and schedule panic.
- **Everyone else is fictional:**
  - Kurt, the spacer.
  - Shayne, the hoe operator.
  - Rusty, the hot pass welder, and Tanner, his helper.

### Branding

- The **Top Gunn Welding logo** is redrawn as shapes in code (`LOGO`, `logoSVG`, `drawLogo`): navy wings, white and red stripes, five stars. **Keep the phone number off the logo.**
- Rig: red one-ton crew-cab dually with a blue engine-drive welder. Miller-like shape, but **no brand name or logo** on the welder.

### Joint flow (real order, every joint)

1. Buff the bevels, then check the land (1/32" to 1/16").
2. Signal the pipe in with the hoe. Hold to move, let go to stop. Standing under the load is an instant run-off.
3. Space it with Kurt (or Dylan): hand him the rod stub, bar or wedges he calls for, then signal Shayne's hoe to nudge the pipe ("Nudge in", "Back off", "Hoe up/down") until the gap is 1/16" to 3/32" and the hi-lo is 1/16" or less, then "Clamp it".
4. Preheat to at least 100°C (temp stick).
5. Run Griff's heat at the welder on the truck during the 6010 root (5/32", 110–140 A). He calls amp changes at the top, sides and bottom.
6. Grind the root. The whole root is ground into a U to take out the **wagon tracks** (the slag lines along both edges of the root bead): drag back and forth along 8 sections until each turns clean, and stop on the bad spots (tie-ins, starts, high spots, slag) to feather them. Dwelling too long grinds through. Sections left with tracks go to the X-ray as "Wagon tracks left in the root". The hot pass chases you; getting caught costs patience, adds X-ray risk and brings a Dylan strike.
7. Pack Griff's six things.

Each joint also gets one tool call and one winter job-site problem.

### Rules

- **Lose** if any of these happen:
  - Griff's patience hits 0.
  - Dylan's 3rd strike.
  - A serious safety mistake (instant run-off).
- **End of shift:** joints are X-rayed. Results come the next morning at camp, with Griff's reaction and his repair rate, then a paystub.
- **Pay:** $30/hr, 12-hour days, overtime after 8, $160 LOA, a tip from Griff, docks for gear left on the ROW.

## Round 2: career mode (agreed plan, now built)

- 14 days on / 7 off. A hitch is 5 playable shifts with a day 1–14 counter.
- Each hitch is a season:
  - Winter.
  - Spring breakup.
  - Summer: bugs, heat, fire bans.
  - Fall: rain, wildlife.
- Ladder (what Griff calls you): "Hey You" → "Kid" → "Grinder" → your name → "My Helper". Pay goes from $30 to $38/hr as you climb.
- Short camp scenes between shifts.
- Gear shop: warm gear, better tools, bribes for Griff ("double-double", no real brands), cosmetics.
- Helper customization: name, coverall colour, hard hat colour, sticker.
- Day 1 orientation shift: can't fail, can be skipped.
- Difficulty: Green or Pipeliner.
- Saves in localStorage, with a warning that the phone can wipe them.

## Round 2: what's built

The title screen offers **Continue career / New career** (or **Start a career** with no save), plus the old **Quick shift** and **Short shift**. Quick and short shifts are always winter, pay $30 and call you "Kid".

### The career loop

Each step leads to the next:
1. Sign-on (`newCareer`): name, difficulty, Day 1 orientation, and free looks.
2. Truck screen (`hub`): the next shift and the shop.
3. The shift. It opens with the 6:30 tailgate (`tailgate`). If the last shift's X-ray sheet is waiting (`C.pendingX`), it shows first (`revealX`).
4. The day's paystub (`showStub`, which calls `careerBank`). The X-ray result is worked out here but saved as `C.pendingX`, not shown.
5. Motel night scene (`camp`).
6. Back to the truck screen.

After the 5th shift of a hitch, that shift's X-ray sheet shows ("DAY 14 · 6:30 TAILGATE"), then the days-off summary (`daysOff`) replaces the motel night, then the next season starts. Quick shifts show the sheet straight after the shift, labelled as the next morning's tailgate, then the paystub with Griff's tip.

### How it works

- **Save:** `localStorage['tgw.career']` holds the object `C`, written after every shift, camp choice and purchase. The title and truck screens warn that clearing browser data or private browsing wipes it. If writing fails, a red warning shows.
- **Days:** a hitch is days 1, 4, 7, 10 and 13 (`DAYS`). Seasons rotate winter → breakup → summer → fall (`SEASONS`).
  - Each season sets: temperatures, sunrise and sunset (`lightAt`, `tempAt`), ground, track and bank colours, snow on or off, and snow, rain or bug particles.
  - The 3D side is `S3.season(se)`.
  - Breath shows only below +5°C.
- **Seasonal content:** problems and between-joint stories carry a `w:` season tag. Untagged ones show in every season.
  - New seasonal problems:
    - Breakup and fall: mud, sinking skids, rain on the joint, wet rod can, slick ditch.
    - Summer: bugs in the hood, fire hazard (burning a fire break is a run-off), heat in the hoarding, wasp nest, wildfire smoke.
    - Fall: bear, hunters.
  - A problem option can define its own run-off text with `rh`, `rd` and `rq`.
- **Ladder:** `RANKS` rep thresholds are 0, 20, 65, 130 and 220. Pay is $30, 32, 34, 36 and 38, plus up to $3 from asking for raises at camp.
  - Rank 3 is the player's name. With no name it falls back to "Bud".
  - In career mode `K()` swaps "Kid" in Griff's lines for: "new guy" (rank 0), "Kid", "Grinder", or the player's name.
  - You can't drop below your current rank.
- **Rep per shift:** a finished shift is worth +10, plus or minus these. `careerBank` scores patience and Dylan at the end of the shift; the repair lines and Griff's tip ($60, or $30 if patience was under 60, for zero repairs) come when the sheet is shown (`revealX`):

  | Factor | Effect on rep |
  |---|---|
  | Zero repairs | +6 |
  | One repair | +2 |
  | Two or more repairs | −3 for each repair after the first |
  | Patience 70 or more | +4 |
  | Patience 40 to 69 | +2 |
  | No Dylan strikes | +3 |
  | Each Dylan strike | −4 |

  Failing a shift costs rep instead: sent to the truck −8, fired −12, run-off −15. Orientation is a flat +5. In a career, getting fired or run off doesn't end the save: Griff talks Dylan into one more chance.
- **Difficulty:**
  - Green: timers ×1.25, patience losses ×0.7.
  - Pipeliner: timers ×1.
  - Every hitch after the first trims timers by 3%, down to a minimum of ×0.88. Root amp drift also grows 5% a hitch, up to +30%.
  - Not owning the season's gear costs another 10% on timers.
- **Orientation:**
  - 1 joint, can't fail. Patience can't drop below 15, a run-off becomes a warning, and Dylan never comes.
  - Pays 8 h at $30 plus LOA.
  - Skippable from the truck screen.
- **Shop (`SHOP`):**
  - Season gear: mitts, rain gear, bug jacket.
  - Tools:
    - Rod can strap: tool call timers +25%.
    - Big-bell torch: preheat ×1.25.
    - Big grinder: grind ×1.25.
    - Paint-pen marks (shop key `remote`, kept so old saves still own it): amp drift ×0.6.
  - One treat for Griff per shift, which raises starting patience: double-double +8, donut holes +12, jerky +16. Starting patience can go up to 120.
  - Looks: `COV`, `HATS`, `STK`. Three of each are free. The rest are bought, then worn.
  - The helper's 3D look comes from `S3.setHelper`.
- **Motel nights (`CAMP`, code still says camp):** one choice per night.
  - Effects carry into the next shift through `C.next`:
    - starting patience;
    - rep;
    - Dylan owing you one, which lets one strike slide;
    - hot pass speed;
    - easier fit-ups.
  - The raise scene only appears at rank 2 and up. It only works if the most recent X-ray sheet you saw (`C.lastX`) had zero repairs.
- **HUD:** shows the season and day (e.g. WINTER 7/14) when the HUD is wide enough.

## Accuracy pass (next, before Round 3)

The owner answered every question on 2026-12-08. These answers are final; build to them. Make one change at a time and test each before starting the next.

### What changes

1. **Root heat:** the helper turns the knob **on the welder on the truck** when Griff yells "up" or "down". There is no remote.
   - Replace "Heat remote" in `PACK` with **"Wire wheel grinder"**. **(done)**
   - Griff's strike line now says "Set me at 120" instead of "on the remote", and the yellow remote is gone from the 3D helper's hand. **(done)**
   - The shop's "Clicky remote" becomes **"Paint-pen marks"**: you mark Griff's usual heats on the welder's dial. It keeps the same effect (amp drift ×0.6). **(done)**
   - The 3D helper walks to the near side of the truck bed beside the welder for the root (`atWelder`), faces it, then walks back for the grind. **(done)**
2. **Root amps:** **5/32" 6010, about 110–140 A** **(done)**: targets 110–140, gauge 100–140, the whole amp scale moved up 30. Griff still calls changes at the top, sides and bottom.
3. **Lingo:** "six-o" becomes **"sixty-ten"**. Every other word is fine as it is ("hoarding", "buff", "tiger torch"). **(done)**
4. **Units:** show gap, land and hi-lo **in inches** (1/16", 3/32"), not mm. **(done)**: shown to the nearest 1/64", reduced (one fit-up tap = 1/64"); zero hi-lo shows "Flush".
5. **Joint order:** **buff the bevels → signal the pipe in → space it → preheat → root → grind → pack up.** **(done)**: `BASE` order changed; the intro and title-screen text match.
6. **Spacing (was fit-up):** **(done)**: `FETCH` (the call), `fitSpace` (the hoe signals), `DYSP` (Dylan's lines), `G.sp` (who spaces this joint, picked in `startJoint`). In 3D, Dylan walks to the clamp from the far side so he never walks through the pipe.
   - **Kurt is the spacer**, not the fitter, and spaces most joints. **Dylan spaces some joints himself.** Dylan spacing a joint is not a strike.
   - The spacer uses an **external line-up clamp** and checks the gap by sliding a **bare rod stub** into it.
   - Meanwhile the helper **signals the hoe to nudge the pipe** and hands the spacer what he needs (rod stub, bar, wedges).
7. **New step, clamp release:** once Griff has about **half the root** in, the **spacer** pulls the clamp and carries it to the next joint. **(done)**: `G.clampOff` is set at half the root; the 3D `lineClamp` shows from signalling until then, and the spacer stands at the clamp the whole time it's on. The clamp just disappears; nobody is shown carrying it.
8. **Hot pass:** it must start within **about 5 minutes** of the root. Getting caught keeps all three penalties: Griff's patience, X-ray risk and a Dylan strike. **(done)**: the grind's hot pass meter counts down from 5:00 (the meter's 0 to 1 is 5 minutes).
9. **The day:** **(done)**: `tailgate()` opens every shift with a season-based safety topic and Dylan's talk. `jClock` runs joints from 7:00; lunch (`LUNCH`) replaces the story at the first break at or after about 11:15 and adds 30 minutes. The day ends around 6:15–6:30 PM. The camp story now says 6:30.
   - A **6:30 tailgate safety meeting**, then drive out on the ROW. The first joint goes in around 7.
   - **Lunch only:** about 30 minutes in the warm truck around noon, with no coffee breaks.
   - One camp story mentions a "5 AM safety meeting". Change it to 6:30.
10. **Dylan, when he isn't spacing:** he drives the ROW in his **pickup**, pulls up when the crew is slow, yells, then leaves. **(done in text)**: the visit opens with his truck sliding to a stop and ends with it halfway down the ROW. **3D pickup done 2026-12-09** (see Round 3).
11. **Nights:** the crew stays in a **motel in town and is paid LOA**, not in a work camp. **(done)**: the camp scenes, the end-screen button ("Back to the motel") and the night header ("MOTEL · NIGHT OF DAY") are reworded.
    - Camp scenes become motel and town scenes. Code names such as `CAMP` and `camp` can stay; only the text changes.
12. **X-ray:** the X-ray crew shoots at night, and **repairs are handed out at the morning tailgate**, not "at camp". **(done)**: see "The career loop" above. The end of a shift shows only the day's pay, and the sheet comes out at the next tailgate.
13. **Joints per day:** still play **4–6 joints**, but the day's tally shows the real count (**about 20–30 roots**) and the clock skips ahead between the joints you play. **(done)**: `G.roots` (20–30; equal to the joint count for orientation and one-joint tests) shows on the tailgate, the between-joint screens ("Roots in"), the paystub header and the X-ray sheet. Career stats and the repair rate still count only the joints you play.

### What stays the same (owner confirmed)

- The helper preheats with the tiger torch and checks it with a temp stick. Preheat is **100°C minimum**.
- The helper grinds the root.
- Gap is **1/16" to 3/32"**, land is **1/32" to 1/16"**, and hi-lo is **1/16" maximum**.
- Pay is $30–38/hr, 12-hour days, overtime after 8 hours and $160/day LOA.

## Round 3: polish

- Camera cuts, including one that shows Dylan's pickup pulling up (accuracy item 10).
  - **Done 2026-12-09: Dylan's pickup.** Owner picked a white half-ton crew cab. `dyT` (built like the rig with `mergeParts`, front faces +x) parks at `DYP` (-10,0,5.1) on the travel lane, clear of every camera spot. `S3.cut(n)` is a hard cut (no glide); cutting to `dylan` skips him ahead to 1.8 m from his spot. `dylan()` cuts to `VIEWS.dytruck`; `updDylan` cuts to `dylan` at 2.3 s and the yelling now starts at 2.9 s (was 2.2). Truck states in `dyS.st`: 0 gone, 1 sliding in (1.7 s, fishtail, snow or dirt spray), 2 parked, 3 backing out (it can't drive on: the hoe blocks the lane). If Dylan shows up without the truck camera (end of shift), the truck is simply parked. Light bar flashes; headlight and bar glows are sprites, no extra lights. Check with `tests/check_dytruck.py`; `__S3.dyS()` gives the truck's state.
  - **Done 2026-12-09: hoe swing cut** (owner picked it next). `enterSignal` sets `G.swing=SWING` (2.6 s, a top-level constant) and cuts to `VIEWS.hoe` (from up the travel lane past the hoe, looking back at the hoarding). In the 3D, `swT` counts from when `s.hang` turns on: lift 1.7 m off the skids (0–0.8 s), swing over the line (0.8–2.0 s), come down to the signal start point (2.0–2.6 s). `updSignal` holds the signal phase (timer and movement) until the swing ends, then cuts to `signal`; the stance question's timer still runs. Skids now stay where the joint lay while it hangs (they were hidden before). Check with `tests/check_swing.py` (it sets `G.ti` to the signal step, since the 3D only hangs the pipe when the current task is `signal`).
  - **Owner, 2026-12-09:** keep the 2.6 s hoe swing on every joint.
  - **Owner, 2026-12-09: Day 1 orientation was lame; rebuild it as a "real first day"** (ride in, meet the crew, Dylan's safety talk, Griff walks you through your first joint). **O1 done:** `startShift` calls `arrival()` instead of `tailgate()` when `G.orient`. `CREW` lists the shots (view, who, name card, panel text, line); `nextShot()` cuts to each, `card()` shows the name card (`#card`, top left of the 3D view, bar in the person's colour). 3D: `S3.intro(k)`: `'drive'` moves the rig along the travel lane (put back at `rigHome` after; headlight glows `rigGlow`), `'crew'` parks Dylan's truck with Dylan by it, shows `shayne` (a person who only exists for this intro) by the hoe, turns Rusty and Tanner to the camera and adds fill light; `intro(null)` clears it all (also in `toMenu`). Views `idrive`, `igriff`, `ikurt`, `ishayne`, `ihot`, `idylan`. **O2 done:** for `G.orient`, `tailgate()` hands over to `orientTalk(i)`, which steps through `OTG` (view, speaker, line, panel text; `ask` shows the `OTGQ` questions with Dylan's gag answers, `sign` toasts "FLHA signed", `go` drives out). 3D `intro('tg')` stands the crew in a half circle (radius 2 m) round `TGP` behind Dylan's truck, set at the end of `update` so it wins over their walking; leaving it puts Griff back on his side and the next view is a cut. Views `itg` (wide over the crew), `itg2` (Dylan close), `itgG` (Griff close). **O3 done:** `startJoint` sets `G.coach` on the orientation's first joint (and the `coach` class on body, which hides `.tbar`; `toMenu` clears it). `runTask` sends each step not yet in `G.shown` to `showStep(k)` (mode `'demo'`, `OGUIDE[k]` view and Griff's line, Let me try / Skip the demos). In the frame loop, while `G.coach`, each step's clock `t.t` is held at 0.5 s or less and grind's `t.chase` is held at its start, so nothing times out; `OCOACH[mode]` tips come every 10 s, not in the stance, land or fetch phases, none in the root (Griff's amp calls are the coaching). The orientation day still runs 7 AM to about 5 PM over the one joint (old behaviour).
  - **Done 2026-12-09: arc strike cut.** `enterRoot` cuts to `VIEWS.strike` (close-up from in front of the pipe on Griff's hood and the top of the joint); `updRoot` counts `t.ct` and cuts back to `joint` at 2.0 s (the 1.1 s strike wait plus about 0.9 s of welding). The game passes `strike` (seconds of the strike wait left) to the 3D: Griff aims the stinger at 12 o'clock, his head dips and the hood snaps down in the last 0.5 s. The first 0.2 s of the arc (`stT`) is 1.6x brighter with a bigger arc glow and a 26-spark burst. Check with `tests/check_strike.py`.
  - **Fixed 2026-12-09 (owner spotted it): Griff's rod poked out through the pipe.** The rod was a fixed 30 cm stick in line with his arm, and the arm pointed at the arc, so the tip ran 35–40 cm past the arc through the pipe. Now `stick(A,a)` puts his hand where the 0.62 m arm and 0.4 m holder-plus-rod both fit, on the outside of the pipe, turns the stinger toward the arc and sizes the rod so the tip just touches it. `tests/check_rod.py` runs a whole root and fails if the tip is more than 3 cm off the arc or the rod goes inside the pipe.
  - **Owner, 2026-12-09: the root is two downhill halves.** Griff runs 12 down to 6 on his own side, then goes round and runs 12 down to 6 on the far side. Built: `arcOf(prog)` (negative angles = his side), the bead is two rings (`ring`, `ring2`), the amp calls follow the real position in each half (top, side, bottom, then top again: he calls you back to the top heat at the swap), and the step label shows TOP / SIDE / BOTTOM / OTHER SIDE. At half root (`t.swapped`) the arc goes out for 1.6 s (`t.sw`) while Kurt pulls the clamp; at 0.7 s the camera cuts to `strike2` (mirror close-up) with Griff already on the far side (`S3.griffSide(1)`, `G.gside`), he nods and strikes, and 0.9 s later it cuts to `joint2`. The root is watched from `joint2` (from the open right side, the ring face-on, both halves visible), not `joint`. When the next task starts, `runTask` puts Griff back on his side and the next `view()` is a cut so the jump isn't seen. Griff now leans in while getting ready to strike, so his shoulder doesn't jump when the arc starts.
- Better-looking characters. **Step 1 done (2026-12-08):** `person()` builds rounded people in code: capsule legs that swing when walking (`p.legs`, in `walk()`), a tapered torso with round shoulders, arm capsules, gloves, boots with soles, ears, nose, eyes, beards, and cap-style hard hats with a peak, ridge and lamp strap. The helper's hard hat sticker is on the side. `hood()` is a curved pipeliner shell hinged at the temples, so it sits on the head when flipped up. The parts (`g`, `up`, `hd`, `arms`) are unchanged, so all animation still works. Other realism options offered to the owner, not chosen yet: lighting and materials, wear and textures, real 3D models hosted next to the page.
- Full soundscape: 6010 and 7018 arcs sound different, plus grinder, torch, diesel idle, wind.
- An audio folder with slots for Griff's real voice clips. No text-to-speech.
- **Pipeline video research (2026-12-08):** frames and captions from four YouTube pipeline videos (helper day in the life, tie-in crew, how to grind the bead, helper first day). Owner picked **wagon tracks** first (done, see joint flow step 6; this also dropped the old "That's good weld, leave it" penalty, since the whole root gets ground). Not chosen yet: a clear face shield and tan leather gauntlet gloves on the helper while grinding; a morning supply run (grinding discs, clear hood lenses, earplugs, ice and water). The videos are US summer work, so check anything new against Alberta winter tie-ins with the owner.

## Look and realism (owner decisions)

- **2026-12-08: owner picked concept 1, "Night tie-in in the hoarding"** (`concepts/look_1_night.png`). Camera just outside the hoarding; Griff under the hood, the arc lighting the tarps and throwing his shadow; the helper beside him. Daylight (concept 2) is for driving and walking between joints.
- **Owner answers for the look (2026-12-08):**
  - Shelter: **white pop-up canopy, orange tarp walls on three sides, heater outside blowing in through a black duct** (replaces the plywood booth).
  - Griff's rig: **stays a red crew-cab one-ton with the blue welder** (owner confirmed; an earlier "white" answer came from a wrong description). Add the real-rig details: lead reels, rod oven, bottles, headache rack, ranch bumper, **Top Gunn decal on the door**. No brand names.
  - Griff: **brown insulated coveralls with reflective tape, leather welding sleeves, long tan gloves, toque under the grey hood.**
  - Helper: **full winter kit: orange coveralls with tape, hard hat covered in stickers with a lamp, frosted balaclava, safety glasses, long tan gloves, clear face shield that flips down for grinding.**
  - Build order: shelter, then lighting and materials, then the rig, then people's gear, then pipe markings and the right-of-way. One at a time, checked on screen.
  - **Done 2026-12-08, step 1 (shelter):** the plywood booth is gone. `build3D` now has a 4.35 x 3.6 m white pop-up canopy (x -1.95 to 2.4, z -1.6 to 2.0, eaves 2.35 m, peaked roof with a snow cap that hides in summer by colour). Orange tarps hang on the back wall and the left wall behind the pipe. The left front and the whole right side are rolled up and tied at the eave, so Rusty, Tanner, Dylan and Kurt can walk in. Also: trampled dirty floor patch, a work light on the back rail, and a heater on a skid behind the back wall with a black ribbed duct poking in under the tarp. The grind camera now sits under the roof. Kurt's standby spot moved from (2.3,-1.4) to (2.75,-1.2) so he isn't standing in a canopy leg.
  - **Done 2026-12-08, step 2a (arc shadow, owner picked "arc shadow only"):** a spotlight `arcSh` sits at Griff's arc and aims at the back and left tarps, so his shadow stands huge on the tarp and the pipe and bottle shadow the floor. Shadows are on in the renderer, but the shadow map is only redrawn while he welds (`R.shadowMap.autoUpdate=false`, `needsUpdate` each welding frame). The ground, tarps, roof and floor patch only check for shadows while the arc is lit (`setShadows`). People, pipe and clamp cast; transparent stickers don't. Each tarp is two faces: the inside takes the shadow, the outside (`hoardFx.tarp`) glows orange with the arc's flicker. The arc's plain point light is now the same light as the tiger torch (`arcL=torchL`: they never burn together), so the scene still has the same number of lights. Speed (software-rendered test, `fps.py`): plywood booth 22 fps, canopy 19 fps, canopy with arc shadow 18 fps idle, about 8% lower while welding.
  - **Done 2026-12-08 night, step 2b (line-up clamp):** Shad said the old clamp (two round hoops, four long rods) looked nothing like a real one. Real external line-up clamps are **cage clamps**: two rings of flat bar either side of the joint, hinged to open like jaws; short bridge bars across the joint with jack bolts and pads pressing each pipe; a toggle latch at the top with a long lever. The root is run between the bars. `lineClamp` is now built that way (8 bridge bars, sized from the pipe), merged into one mesh with vertex colours (one draw call). Still red; on and off exactly as before (`s.clampOn`, pulled at half the root).
  - **Done 2026-12-08 night, step 3 (rig):** the rig is now a red crew-cab one-ton dually (cab 2.1 m, hood and grille, slanted windshield, door seams and handles, running boards, tow mirrors, ranch bumper, single fronts and dual rears with chrome rims, amber cab lights), a flat deck with diamond-plate underbody toolboxes, a hitch and a vise, a headache rack with mesh and two work lights (the rig spotlight moved up to them), the same blue welder in the same spot, two lead reels side by side across the back (the welding and ground leads now come off them), a rod oven and rod can by the reels, and oxygen and propane bottles in a rack by the cab so the helper's spot at the welder (`atWelder`) has a clear view. Built from a shared `mergeParts` helper into five meshes (paint and metal, matte black, glass, lights, snow), down from about 45. The line-up clamp uses the same helper.
  - **Done 2026-12-08 night, step 4 (crew gear):** new `person()` options: `sleeves` (leather colour: sleeves over the arms and a yoke round the shoulders), `gaunt` (long gauntlet cuffs), `bala` (black balaclava over head and neck, eye opening, frost patch at the mouth; ears and bare nose hidden), `glasses`, `stickers:n` with `sc` colour offset (up to 11 stickers on the hard hat dome, merged into one mesh), and `shield` (clear face shield hinged at the hat; `update` lowers it while the grinder is out, buff or grind, and flips it up otherwise). Griff: sleeves, tan gauntlets. Helper: balaclava, glasses, 10 stickers, tan gauntlets, shield. Kurt and Tanner: stickers and glasses. `setHelper` (career looks) still works: it only changes coverall and hat colour and the Top Gunn sticker.
  - **Done 2026-12-08 night, step 5a (pipe markings):** the pipe body material uses one shared canvas texture `fbeT` (256 around x 2048 along): coating green `#3a8268` with scuffs, yellow and red mill bands near the -x end of each length, and a white mill stencil with the job's pipe size, twice along each length, on the front-top face so the joint camera sees it. Checked upright and reading left to right in a standalone render.
  - **2026-12-09: owner confirmed** the clamp stays **red** (his crew's are red), and the new look is **good, move on**. Next is Round 3 camera cuts, starting with Dylan's pickup.
  - Test tips: `__S3.light('Daylight')` in `--js` gives a daylight scene until the next joint; `views.py --wheel=-700` zooms the camera in.
  - **Done 2026-12-08 night, step 5b (right-of-way):** one block before the hoe: spoil pile (dirt mounds at z -7.45 with snow caps on the top third, snow as its own mesh), snow fence (canvas mesh texture with alphaTest on planes at z -6, x -42..-9 and -1.5..42, T-posts merged), sideboom at (13,-3.8) (tracks, body, cab, counterweight on the far side, A-frame boom to a tip over the line at z .1, hook block), light tower at (5.8,-4.6) turned to face the hoarding (trailer, genset, outriggers, mast, four lamp heads with glow sprites `towerGlowM`; its opacity follows night in the light update). About 12 extra draw calls; frame rate unchanged.
  - 2026-12-08: on this PC `check_grind.py` now says "Ground through" every run, on the previous commit too, so it is the test bot overshooting on slow frames, not the game.
  - Test note: `check_grind.py` can report "Ground through" on a slow run because the bot overshoots between polls; rerun before trusting it.
- Concept scene: `concepts/concept_src.html` (Three.js r149, same as the game). Build and render with `python concepts/render.py index.html [night day eyes cartoon]`; it copies the Top Gunn logo code in from `index.html`. Its parts (hoarding, white crew-cab welding rig, sideboom, light tower, people with stickered hard hats, balaclavas, frost, gauntlets, crouched welder, pipeliner hood with flat lens and front sticker) are meant to move into the game.
- Real-world reference (frames from 14 YouTube pipeline videos, mostly Canadian winter tie-ins): pop-up canopy with orange tarp walls and a heater duct; white one-ton crew-cab rigs with welder, lead reels, rod oven and bottles on the deck; hard hats covered in stickers; frosted balaclavas; leather welding jackets and long tan gloves; lighter green coated pipe with paint stripes, marker numbers and bare ends; blinding arc, sparks, headlights and exhaust steam at −34.

## Testing

Open `index.html?bot` to get the test hooks: `window.__G` (game state), `window.__C` (career save), `window.__F` (actions, including `hub`, `camp`, `campPick`, `daysOff`, `buy`, `look`, `careerShift`, `menu`) and `window.__S3` (3D scene). Add `&n=1` to make every career shift a single joint, for fast tests.

The original Playwright bots (not in this repo, and not found on this PC on 2026-12-08) played good, bad and slow quick shifts. They also run the career loop: sign-on, orientation, camp, shop, a full hitch, days off, every season's look, and a fired-in-career shift. It checks for panel overflow at these sizes:
- 844×390 (phone sideways)
- 740×300 (Claude app preview)
- 390×844 (portrait)

## Hands-on steps (round 4, from 2026-12-09)
- Owner: "It doesn't seem like a real good simulation"; his reason: you don't do the work hands-on. Steps move from side-panel buttons to doing it yourself in the 3D view, one step at a time.
- **Buffing (H1):** in `build3D`, `HB` holds it: `handsOn(segs)` (`S3.hands`) builds the patches from the step's `t.segs` (same objects, so the 3D reads `d` and `p` live) as a few blotches each on the bevel face and the band behind it; `S3.hands(null)` clears it, and the 3D clears it by itself when the mode isn't `'buff'`. While it's on, canvas drags don't orbit the camera: `hbAt(e)` intersects the finger's ray with the plane of the pipe end and stores the clock angle `HB.c` (0 at the top, clockwise as you look at the end, 3 o'clock is -z); `S3.handPtr()` gives `{dn,c}`. `updBuff` buffs the spot under the angle (spot i covers i×45° ± 22.5°) while held; 1.2 s on clean metal is a waste (+0.6 s, Griff line). The helper is hidden and a headlamp (`HB.lamp`, always in the scene at intensity 0 when off) lights the end. View `hbuff` (distance set from pipe size: `PR*5.2`). Sparks come from `s.buffing` ('rust' or 'ice'), not the old `grindA`. The old tap buttons are gone; `buffTap` still exists but nothing calls it.

## Realism reference (2026-12-09, Shad: "make it very realistic looking"; it's stick welding)
Looked at real photos (Wikimedia Commons: "Gas pipeline welding, Azna 2017", "Gas pipeline weld, Azna 2017", "Constructing natural gas line in winter, Finland", "Welded pipeline awaiting burial") and read on downhill cellulose (6010/8010) pipeline welding. What real looks like, and where we're off:
- **Arc:** a small, very bright white core with a blue haze around it, lots of tiny orange spark streaks spraying out and down, and a thin grey-white smoke plume rising (cellulose rod smokes a lot). Ours: big flat glow sprite, no smoke.
- **Stinger and rod:** copper-brown clamp-style stinger, a long rod (about 14 in new) with a grey or pinkish flux coating; it burns down short. Welders wear leather sleeves or jackets (brown or maroon), leather gloves, and a small round pancake hood under the hard hat.
- **Pipe at the joint:** the bare band at the ends is dull dark grey steel (mill scale), not shiny chrome; coating edges are chipped and scuffed near the joint. Ours: bright silver bands, clean green.
- **Finished weld:** a slightly raised silver-grey cap with chevron ripples, dark heat tint either side; the root and hot pass carry dark slag until ground. Ours: a smooth grey ring.
- **Right-of-way in winter:** flat overcast white sky, pipe string sitting on stacked timber skids, trench with a snowy spoil pile beside it, yellow sidebooms with lattice booms and an excavator, spruce bush both sides, workers in hi-vis with reflective stripes.
- **Biggest gap overall:** the people and machines are blocky boxes and the materials are flat and cartoony. "Very realistic" means better lighting and materials first, then the close-ups (arc, weld, pipe), then the people and equipment.
- **R1 welding close-up done:** `millT` (mill scale canvas) on the bare end bands `mB` and on the inside of every length (`mIn`, BackSide, same geometry as the coating); `fbeT` has sling scuffs within ~40 px of both ends. Bevel band `bm` is a dull buffed grey and only glows (faint red) above 190°C. Joint groove `gap` is a lathed V (30° bevels, 1.6 mm gap). Bead material uses `beadT` (one ripple per texture repeat) as map and bump; `half()` rescales the torus UVs so there's one ripple every 6 mm whatever the bead length (`RIP`). Arc: `arcS` core is small, `arcH` blue haze, `tail` fire sprite on the bead just behind the arc, `wsm` smoke pool (22 sprites, ~9 a second while welding). Sparks are `LineSegments` streaks (`spL`, head plus a tail along the velocity); `emit(...,ARCSP)` sends arc sparks out and down instead of up. Bead heat glow is weak now (`heat*.22`). Stinger has a copper jaw; rod is pinkish flux 0xc2a596. View `bead` for close inspection shots.
- **R2a people reshaped:** `TP` is the torso profile (radius by height) used by `TORSO` (lathe, scaled 1.15 wide, .72 deep) and by `torsoBand(y)` for stripes that sit on it. Shoulder pivots moved to x ±.275, y .545 (rod check still passes). Faces get a jaw sphere, eyebrows (`o.brow` colour) and a mouth when there's no balaclava.

## Real crew models (R2, 2026-12-09)
- Source: Quaternius "Universal Base Characters" (Superhero_Male_FullBody) and "Universal Animation Library", both CC0. Zips and extracted files live in `_assets_src/` (git-ignored).
- `tools/build_crew.py` (needs `python -m http.server 8765 --bind 127.0.0.1` in welders-helper) runs `tools/build_crew.html` headless and writes `crew-model.js` (`window.CREW_GLB`, base64 GLB, about 950 KB). At build time it: paints clothed areas near-white with a fabric grain (the game tints them), flattens the normal map there, smooths the muscles out of the suit and puffs it out 2-3 cm, bakes the idle animation's curled fingers into the rest pose, adds the CC0 beard, and drops every other texture and animation.
- In the game (`dressCrew` in build3D): each `person()` keeps its simple rig as an invisible driver. Meshes marked `userData.body` are hidden. Every frame: pelvis and spine blend from the figure's base to its torso turn, neck and head follow the head turn, arms and legs use a two-bone reach (shoulder to the simple figure's wrist point at arm-local y -0.5, hip to ankle at leg-local y -0.778) with elbows bending back/out and knees forward. Hands and feet copy the limb's turn.
- Colours come from a shader on a shared material: part per vertex (skin, clothes, gloves, boots, from each vertex's main bone), bind-pose height for the reflective stripes, the leather sleeve area, the vest stripe and the balaclava. `cCov`/`cTop` uniforms are the figure's own `cov`/`topM` colour objects, so `setHelper` recolouring still works.
- Hats, hoods, glasses, lamps and shields are moved onto a holder (`acc`) inside the head group, placed each frame at the real head's centre and scaled to its size.
- Known: in the headless test browser, a random basic (vertex-colour) material sometimes fails to link on the first page load since the model was added. Standard three.js shader, not ours; logs are empty; shows up in roughly half of first loads, never on later pages. Watch for it on real phones.

## Dylan's character (Shad, 2026-12-09)
- 28, sharp pipeliner, no patience for slow or sloppy. Best buddy or screaming, nothing in between.
- Runs on no sleep, energy drinks and money: day trades and bets on everything from his phone (up or down thousands on oil and gas, fifty bucks on the crew's joint count).
- Shad said no drink or drug jokes; sleep is fine. Shad asked for "very conservative, far right"; left out because he's a real person and politics is personal. Ask Shad if he wants it anyway, and whether Dylan knows about the game.

## H2 hands-on root grinding (2026-12-09)
- `handsGrind(t)` in build3D (exposed as `S3.grindHands`) builds, in `HB.gg`: per section (8, clock i*45° to (i+1)*45°) two dark wagon-track strips at the bead edges and a bright ground band over the crown; per spot a small mesh on the bead (hi lump, slag blobs, start crater, tie-in lump with a seam). It reads `t.secs`/`t.spots` live each frame: tracks fade, band brightens, red glow from g 1.6 up to SEC_THRU, black when through; spots flatten and brighten, glow from 1.15, black when through.
- `HB.mode` is 'buff' or 'grind'; buffing pieces moved into `HB.bf`. `hbAt` in grind mode hits a cylinder of radius RR+RT round the pipe axis and sets `HB.c` (clock) and `HB.gx` (distance along the pipe from the joint). Grinding counts only when |gx| < 3.5 cm; pressing beside it for 0.7 s is a miss (Griff yells).
- Camera: `HB.vc` eases toward the grinder once it's more than 0.3 rad off-centre; target is the bead at `HB.vc`, looking from the +x side.
- Spot reach is now the disc size: 7.2/od/pi % of the way round (2.2 to 5.5 %), not a flat 5.5 %.
- With a mouse, hovering aims the grinder (pointermove updates `HB.c` for mouse pointers); touch needs a press.
- Headlamp 0.55 in grind mode (1.5 washed the close-up out).

## Shad's answers for the realism rebuild (2026-12-09)
Shad: "it doesn't feel like a real welder helper simulation... no multiple choice... like what it's like out at work".
- Control: walk your helper around third-person. Phone sideways: left thumb stick moves, one big action button on the right that changes with what you're next to, drag the right side to look.
- While Griff runs the root the helper does all of: grind starts/stops/tie-ins behind him as he goes, run the amperage, hand rod and take stubs, move leads and the ground clamp.
- Crew order: Griff in front running beads (root), hot pass welder + helper 1-3 joints behind, fill welder + helper 1-3 joints behind them.
- Line-up: a sideboom holds the next joint; Shayne runs it (moves off the hoe; hoe stays in the background). External cage clamp, Kurt runs it, off once enough root is in.
- Winter: plywood/tin welding shack set over each joint by sideboom or skid, lights inside.
- Griff's rig: red 2016 one-ton crew-cab dually, top trim (no logos). Drives along the ROW and parks a few metres off each joint. Regular pickup box with a red diesel engine-drive welder in it; leads off a reel to the joint.
- Scoring stays but shown in the world: Griff's patience, Dylan's three strikes, X-ray results next morning; no pop-up menus.
- First playable: walk and work one joint with the new controls. Then make it look real.
- First joint: NPS 12, 12 m single joints.
- Page stays public; OK to publish each finished piece.

## Pipeline spread research (2026-12-09, web research; Shad's answers above win where they differ)
- Crew order: line-up (sideboom holds the joint in nylon slings until the root is in), root welders, hot pass within ~5 min of the root (1-3 joints back), fill/cap spread further back. Welder numbers paint-sticked beside each weld.
- Skids: crossed 4x6 in timbers about 1.2 m long, 2 per layer, 3-6 layers; 1-2 stacks per 12 m joint about 1-2 m back from each weld; sand bags/pipe pillows/carpet on top; pipe bottom 40-75 cm off the ground so you can lie under 6 o'clock.
- Pipe: green FBE, 5-15 cm dull grey cutback each end, white mill stencil, painted joint/welder numbers, plastic end caps until line-up.
- **Dylan (Shad, 2026-12-10):** "a completely unhinged maniac that fires people for the smallest thing." Running gag: he fires crew over nothing and rehires them a minute later; you get strikes for small mistakes, 3 strikes = RUN OFF screen, then he calls next morning ("You coming in or what?") and you carry on. He is a real person: clean workplace comedy only (no slurs, threats, drug/alcohol jokes, private life). Hook: `window.DYLAN.strike(reason)`, `PLAY.runOff()`.
- **Open air (Shad, 2026-12-10):** "Most of the time we don't weld in tarp shacks, it's usually out in the open." No hoarding by default (`?shack=1` brings it back for testing); the joint is lit by a light tower / rig lights at night.
- **Day or night shift (Shad, 2026-12-10):** a Day shift / Night shift choice on the title. Day = winter daylight, low sun; night = the Sodium night look. Same jobs.
- **Crew at the joint (Shad, 2026-12-10, from his phone screenshot of job 2):** "where is the stabber, the spacer, the pre heater": put the real line-up and welding crew in the game doing their jobs (research: `reports/Pipeline crew roles and duties.md`).
- **Griff's amps (Shad, 2026-12-10):** Griff only changes amps by 2s: he calls "up 2" or "down 2". If the helper turns it more than he asked (say 5) and he finds out, he gives you hell. The game's knob clicks in 1 A steps and Griff notices big jumps in the arc.
- Root: 5/32 6010 ~125 A, 12 down to 6; narrow convex bead 6-8 mm, wagon tracks, start/stop lumps. Helper grinds it to a U with a 9 x 1/8 in pipeline wheel on edge, pipe still hot. Hot pass 8010, later passes wire-wheeled (not ground). Cap 1-3 mm proud, chevron ripples, heat tint 2-4 cm each side. A rod lasts ~45-60 s.
- Preheat: propane tiger torch 75-100 mm back from the bevel, temp stick.
- 6010/8010 rod is NOT kept in a rod oven (needs moisture): sealed tins and a hip can. Oven is for 7018.
- Mainline usually uses an internal clamp; Shad's crew uses an external cage clamp, so keep that.
- Rig: one-ton dually, diesel engine-drive welder (red one about 1.7 x 0.6 x 1.2 m, upright exhaust, panel on one end, louvred doors), 2 lead reels (30-50 m), grinders on hooks, headache rack with lights and amber strobe, buggy whip with flag, mud flaps, block-heater cord from the grille. Leads lie on the snow to the joint; ground clamp on the pipe near the joint.
- 2016 one-ton crew cab dually: ~6.7 m long, 4.37 m wheelbase, 2.44 m over rear fenders, ~2.0 m tall; tall flat square hood ~1.3 m at the nose, huge chrome mesh grille, chrome tow mirrors, running boards, 5 amber roof lights, flared rear fenders, polished ~17 in wheels (dished fronts, flat rears with chrome caps), vertical tail lamps. No logos in the game.
- Sideboom (mid-size): ~3 m over tracks, 6-7 m lattice A-frame boom hinged low on one side, slab counterweight on arms on the other, low cab mid-rear, winch drums, load block on wire rope; yellow; signalled with crane hand signals.
- Winter shack: open-bottom plywood/tin on a steel frame, ~2.4-3 m square, ~2.4 m tall, half-moon pipe notches in the end walls, heater and lights, set over the joint by a sideboom.
- Gear: small fibreglass pipeliner hood on the hard hat or a skull cap, flips down with a nod, stickers; welders in tan/brown leather sleeves with bib and gauntlets; FR coveralls (often insulated) with silver tape bands; balaclavas, hard hat liners.
- Helper per joint: buff bevels 30-60 s/end, preheat 1-3 min, ground clamp, hand rods, grind root 2-4 min, then leapfrog (pull ground, coil lead, move the rig 12 m).
- Photos: Wikimedia Commons "Poorboy crew Conklin Alberta OJ (16319601379).jpg", "Pipeline construction in Canada.jpg", Category:Side-boom_cranes.

## Free roam ("Work a joint", S1.1 to S1.3)
- `G.mode='roam'`, `G.t=roamNew()`. The 3D world shows `t.wm` (idle/buff/signal/fit) through the old modes, so the same hoe swing, clamp and close-ups are reused. Your helper is driven by `roamMe()` in build3D, not the old helper script.
- Action button: `roamActs()` lists everything doable with a spot; the nearest within 1.1 m wins ("Put back" loses ties). E/Space on PC.
- Tools live on the rig: grinder and amp remote on the deck's back corners, rod can and tiger torch on the snow by the back wheels. You carry one at a time.
- Order chosen: buff the open pipe end *before* the next joint comes in (you can't buff a clamped bevel), then signal, then Kurt clamps.
- Signal pad: only shows when you're within 7 m of the pipe end and not under the load. Left/right are flipped to match the screen (camera angle). Standing under the load for 1.6 s ends the joint.
- Test hooks on `__S3`: mePos, mePut, walkTo, itemPos, whoPos, rimPt, camInfo, rigBox.
- Known: in the buff close-up a crew member's hands can poke in at the right edge.
- **Part 2 and 3 (2026-12-09):** phases after `fit`: `prep` (ground + preheat) → `root` → `tracks` → `pull` → `move` → next joint (`roamNext`, 5 joints, clock +45 min each).
  - Rod can and amp remote go **on your belt** (grab once, keep); grinder and tiger torch are **in your hand**, one at a time. A real helper wears the hip can and remote, so you only juggle the grinder and torch.
  - Preheat: hold the action button with the torch at the joint; right after you let go the button offers the temp stick for 2.5 s. Melts at 100°C. It cools slowly (about 3°C/s at 125), so put the ground on first. 200°C cooks the bevel (patience −7). Below 92°C after melting, you have to heat it again.
  - Root: `ROD` seconds a rod (20 in game, real is ~50; `?rod=6` in tests), 3 rods a side. "Rod!" about 6 s before it burns out; hand it from within 1.4 m of Griff. Late = he stands there, patience −2 every 2.5 s. Each burnt rod leaves a stop to grind (tap "Grind the stop" with the grinder). Amps drift; Griff calls changes each third of a side; off by more than 4 for 3.5 s costs patience. At the half, Kurt pulls the clamp and Griff goes to the far side and needs a fresh rod.
  - Wagon tracks: same close-up and rules as the old grind step (`t.gr`), Rusty's hot pass arrives in 45 s; caught = patience −12 and the misses are saved in `t.def` for the X-ray later.
  - Portrait full screen: `aspK()` now pulls the close-ups back when the view is taller than wide, or most of the root was off screen.
  - Amp remote pad: top right in landscape, above the action button in portrait. Keys on PC: `-` `=` for 1 amp, `[` `]` for 5.
- **2026-12-09: merged a publish from another session** (live 1796857551-a2bf, not made here): Rusty runs the hot pass with his own stinger and rod (`RW`, hood flips, 5 s rod + 2.5 s change), `stick(A,a,w)`/`unstick(w)` take Rusty or Griff. Folded into the local file before republishing, so nothing was lost.

## What top job sims have (research, 2026-12-09 evening)
No pipeline welding sim exists to copy. From welding trainers and hands-on job sims (PowerWash, Car Mechanic, House Flipper, Farming Sim, Construction Sim, Lincoln VRTEX, Miller AugmentedArc), ranked:
1. The work shows on the surface (grime/rust/frost visibly coming off). 2. Live green/yellow/red cues while you work (VRTEX). 3. A debrief that names causes. 4. Sound as the reward (grinder pitch under load, a ding when done). 5. Tool choice matters. 6. Highlight what's left. 7. Sparks, flash, small shake (not too much). 8. Pay buys upgrades that cut busywork. 9. Weather and atmosphere (fog, haze, breath, frost). 10. Camera and controls that don't fight you (snap to the task on a phone). 11. Teach by doing, sparks in the first 30 s. 12. Vary the jobs.
Browser on iPhone: PBR + environment map, decals and half-res bloom are fine; pixel ratio ~1-1.5, under ~100 draw calls, one shadowed light. No vibration on iPhone Safari, so sound and visuals carry the feedback. Proof it works on phones: Slow Roads (web.dev/case-studies/slow-roads).

## Free 3D models found (2026-12-09 night search; licences as each page states)
- No account needed (CC0, Poly Haven), downloaded to `_assets_src/models/` with `ph_models.py`: garden_gloves_01, propane_tank, portable_generator, flood_lights.
- Sketchfab (CC-BY, free login needed to download, so Shad would have to fetch them): worker "Mapontes v2 Animated Worker" 42da3640654a42c78d0fbb4b265391c9 (light v1 41dd5a856d454c8aa5834541971cb87e, Mixamo rig, shirt and jeans); FP arms e3c42c05b22944e5839deb8e003f0987; leather work gloves 7f77c9de776b450480d3226903f10b48; welding mask 4f0462e1c43e4c1db947b8eb9d37b746; grinder scan 8db23dbfd2a54c1c9524931b753292a4; diesel generator box c305341e187b486d9f2700630dbb9a11; light tower 9addea6a4129438b83a1fc3ed4a784ec; D8 dozer scan b26ce56081304c1988ec7490e439d882 (sideboom base); construction pack a6cccf5af6514f2f9289beeead38fe1b; sandbags 8cda4370170746d393aa311a7c080c50.
- Nothing good free: realistic rigged worker in coveralls, pipeliner hood, 7"/9" grinder, tiger torch, recent crew-cab dually, sideboom, bevelled pipe. Avoid uploaders watsonmalik459, amogusstrikesback2, hotdoggaragecanada, tangwang920, David_Holiday (rips). Possible worker route: MakeHuman (exports CC0) rigged in Mixamo.

## Free sound effects found (2026-12-09 night; Freesound previews load without login, ids are freesound.org/s/ID)
- Grinder: 516592 (9in grinder, CC0), 516593 (wind-up/run/stop, CC0). Arc: 367200 (crackle, CC-BY YleArkisto), 438496 (start/stop, CC0), strike 62925 (CC0). Nothing confirmed as 6010: listen first.
- Torch: 244230 burn + 244229 light (SyntaxSeed, CC0). Diesel: 516759 generator (CC0), truck idle 128160 (CC0).
- Wind: 783602 (Jasper cabin, CC-BY Trashcan_Studios), 454213 (CC0). Boots on squeaky snow: 161192 (Quebec, CC0).
- Pipe drop 848209 (CC0), clamp 181635 (CC0), excavator tracks 91402 (CC-BY Benboncan). Kenney Impact Sounds (CC0) for clanks. BigSoundBank is all CC0.
- Gaps: real 6010, engine-drive welder revving on strike, sideboom, slag chipping.

## Shad's answers, 2026-12-10 (every step by hand; research in reports/Pipeline girth weld step by step.md)
- Camera: walk in third person; every job drops into first person on your hands.
- Buffing tool: 4.5" grinder with a knotted cup brush (not the 7" flap disc).
- Winter order: torch the frost off, buff, put the land on, clamp, preheat.
- Land: grinding disc held flat on the root face, then a file for the inside burr. The helper does it.
- Gap: drive a wedge with a hammer, check the gap with a rod stub all round.
- Clamp: the helper hangs it, cranks it and runs the screws down; Kurt watches and coaches.
- Preheat look: the pipe goes dark and wet round the flame before it dries (he did not pick steam wisps, frost ring or freezing drips). Target 121 C, 250 F temp stick.
- Amps: Griff calls "Up 2 / Down 2", the helper walks to the welder on the truck and turns the dial.
- Root grind: the helper grinds it; hot pass within 5 minutes of the root.
- Marking: paint stick on top of the pipe, upstream of the weld; the helper writes it.
