# Welder's Helper: play as the welder

## Context
Shad (2026-12-11): "Can you switch to the welder when he is welding? ... You can pick if you want to be a welder or the welder helper."
Today you only ever help: Griff runs the root and the hot pass by himself (`play/weld.js`, `play/hotpass.js` through `WELD.runPass`)
while you hand rods, feather stops and pull the clamp. Shad wants a choice of role at the start, and a way to take the stinger
from Griff mid-weld. His answers (2026-12-11):
- **Welder role = prep, then weld:** the same shift as now (thaw to preheat, amps), then YOU run the root and the hot pass.
- **Your helper is Griff:** roles swap; he catches stubs, feathers your stops, hands rods, pulls the clamp, and rides you about your welding.
- **Controls:** touch the joint to strike, drag your thumb down the joint, and the rod follows. Too fast won't burn in, too slow blows
  through, and drifting off the line wanders onto the bevel. Lift to break the arc.
- **Hood view:** a dark lens showing the arc, puddle and keyhole like a real hood, plus a small keyhole-size meter for learning.

Facts used (from `research/welding_ref.md`):
- 6010 root, downhill from just off 12 to 6 on each side.
- The keyhole is "a little V dancing on top of the rod".
- A cold root is narrow and lumpy, with humps at starts and stops.
- Stops are feathered so the restart ties in.
- The clamp comes off once enough root is in.

## How the welder role plays
- **Picking a role:**
  - The title screen gets a **Helper / Welder** pick under the day/night pick (saved like the shift; `?role=welder` for tests).
  - Job cards and the end screen use your role's words: "Run the root" against "Help Griff on the root", "Set your amps".
- **Hood view:**
  - **Hood down:** when your thumb touches the joint, the hood comes down. The scene drops to a dark green lens; the arc, puddle, keyhole and the hot bead behind stay bright.
  - **Hood up:** it lifts about a second after the arc breaks.
  - **What you see:** only your forearms and the stinger, like the other job views.
- **One framing per rod:**
  - Real welders reset their body between rods, so the camera picks a welder's-eye view for each rod's stretch of the joint: standing over the top, crouched at the side, low and looking up at the bottom.
  - It is placed so the whole stretch, from the crater to where the rod runs out, fits between the job card and the bottom edge, upright and sideways.
  - The view stays still while the arc is on, and moves only during the rod change. That way your thumb always means the same spot on the joint.
- **The rod follows your thumb:**
  - Your thumb picks the nearest point on the joint as drawn on screen.
  - The rod tip runs a fixed ~16 mm ahead of that point along the joint, so your thumb covers the finished bead, not the puddle.
  - The tip moves toward that target at a capped speed and can't jump.
  - How far your thumb sits off the line on screen becomes how far the arc sits off the gap's centre, capped at ±6 mm.
- **Keyhole model (one number, k, relaxing over ~0.4 s):**
  - Heat goes up with amps against the asked amps, and down with travel speed against Griff's own speed (`1/(PASS.rods*ROD)`).
  - **Good:** k between 0.75 and 1.3, which shows green on the meter.
  - **Blowing through:** k over 1.5 for 0.8 s is a burn-through fault (`bt`) at that clock.
  - **Not burning in:** k under 0.55 for 1 s is a lack-of-fusion fault (`lof`).
  - **Wandering:** more than 2 mm off centre for 0.6 s is a `lof` fault, "wandered onto the bevel".
  - At most one fault per kind per clock hour.
  - **On screen:** the puddle grows and shrinks with k, and the keyhole V sits at the front of the puddle. The bead ribbon is fatter when slow and thinner when fast.
- **Rods and stops:**
  - The rod burns down while the arc is on (`G.rodMax` 14–16 s) and visibly shortens.
  - Griff calls "Watch your rod" about 3 s before the end, and at the stub the arc breaks by itself.
  - Lifting your thumb early is also a stop.
  - **Restarting:** touch back on within ~8 mm of the crater for a good tie-in. Further off, or after the crater has gone cold (~6 s without Griff's feather), is a cold tie-in fault (`tie`).
  - These are the same fault kinds Griff's root already records, so the root grind, the end screen and Dylan all react to your welding with no change on their side.
- **Griff as your helper:**
  - He walks to the helper spot (`helperAt`).
  - At each stop he knocks out the stub, feathers the crater (grinder in his hand, sparks with `WELD.emit`) and hands you a rod butt first.
  - He knocks the clamp off at half.
  - He reuses the existing `catchStub()`, `featherDone()`, `handRod()` and `knockClamp()` after short animations (`griff.reach`, `setMode('crouch')`).
  - **Amps:** two small buttons, "Up 5" and "Down 5", call to Griff, and he turns the machine after a second.
  - **What he says:** work-only lines in his voice ("Keep 'er tight, bud", "You're cooking it!", "Dialled", "Give'r").
- **Hot pass:** the same controls through `runPass`, hotter and faster, with no feathering.

## Switching mid-weld
- **Helper role:** a **Take the stinger** button shows during the root and the hot pass.
  - If Griff is under arc, he breaks the arc first.
  - A short fade (the existing side-switch fade) swaps places: you take his spot and stance, he takes the helper spot.
  - You carry on from his crater.
- **Welder role, or after taking it:** a **Give Griff the stinger** button shows between rods.
- **Faults:** both of you write to the same fault list, so the result shows who welded where ("your stretch 2 to 4 o'clock: too hot at 3").

## Build steps (one at a time; each ends with its checks, a local commit, and the notes updated; never push)
0. [x] **Keep the old plan:**
   - Copy the audit 2 plan (kept below the line in this file) to `research/audit2_plan.md`.
   - Point `RESUME_HERE.md` at it and at this plan.
1. [x] **Role pick and wording:**
   - Title pick, `PLAY.role`, `?role=`, role words on cards and the end screen.
   - The welder role still plays exactly as today at this step.
   - Checks: full check plus human runs upright, both roles.
2. [x] **Welder's view and Griff as helper, bot-driven:**
   - Per-rod framing, hood lens and exposure, your forearms gripping the stinger (`HANDS.grip` / `ik2`).
   - Griff doing the rod changes, feather and clamp with his animations.
   - The weld's progress still comes from the existing bot here.
   - Checks: screenshots upright and sideways at top, side and bottom; anatomy check on Griff helping.
3. **Thumb control and the keyhole model:** (PAUSED 2026-12-11 by Shad until the pose fix, restyle and playthrough job is done; parked, not committed: `play/runrod.js`, not loaded by play.html, and `tests/check_runrod.py`)
   - Touch, strike, drag, lift and restart; the meter, puddle and keyhole visuals; faults.
   - A welder bot that drives the same touch path.
   - New `tests/check_runrod.py`:
     - scripted good, too slow, too fast and wandering runs must give a clean root, `bt`, `lof` and `lof` (wandered) at the right clocks;
     - a late restart gives `tie`;
     - the root grind must seed tracks at those spots;
     - the rod tip must sit 16 mm ahead of the thumb within a few pixels.
4. **Switching both ways mid-weld**, in the root and the hot pass. Checks: switch at each phase (welding, stub, rod, clamp, far side).
5. **Hot pass in the welder role.** Same checks plus a full run.
6. **Proof and Shad:**
   - `check_play_human.py --role=welder` with real touch drags along the joint on screen, upright, sideways and Android.
   - The helper role is re-proved too.
   - Send Shad a short GIF of the hood view plus screenshots.
   - Publishing still needs his OK (and he still has to pick a drawn look; neither is assumed).

## Critical files
- `concepts/site/play/weld.js`:
  - role state;
  - a small driver hook so the 'weld' phase takes its progress, offset and camera from "you" instead of the timer;
  - Griff-as-helper sequence;
  - swap;
  - framing.
- **New `concepts/site/play/runrod.js`:** your welding (touch mapping, keyhole model, meter, puddle and keyhole visuals, hood, welder bot), built on `window.WELD` / `__W` like `hotpass.js` is.
- `concepts/site/play/hotpass.js`: passes the role through `runPass`.
- `concepts/site/play/ui.js`: title role pick (next to `shiftPick()`), role words in `JOBDEF.amps/root/hot`, meter and swap button placement inside the existing card and button rules.
- `concepts/site/play/play.js`: `PLAY.role`, `?role=`.
- `concepts/site/scene.js`: a hood factor on the exposure (`fin.uniforms.exp` / `GRADE_EXP`).
- `concepts/site/play/welder.js`: "Set your amps" wording when you're the welder.
- **Reuse:**
  - `arcPoint`, `phAt`, `clockOf`, `setBead`, `hump`, `stop`, `strike`, `emit`, `griffTo`, `helperAt`, `placeSting`, the 'switch' fade (weld.js);
  - `CAMK`-style framing (rootgrind.js);
  - `PLAY.tool` `body`/`meCut` for the forearms-only view;
  - crew driver `reach`/`setMode`/`go`/`gazeAt` (parts/crew.js).
- **Tests:**
  - `tests/check_play_full.py` and `tests/check_play_human.py` get `--role=welder`;
  - new `tests/check_runrod.py`;
  - `tests/check_anatomy.py` and `tests/check_arms.py` cover Griff helping and your arms in the hood view.

## Verification
- `node --check` on every edited JS file.
- `check_runrod.py`: each scripted skill level gives the expected faults and clocks.
- `check_play_full --role=welder` and `--role=helper`, upright and sideways.
- `check_play_human --role=welder`: real touch drags; 3 clean upright, 1 sideways, 1 Android. The helper role stays clean too.
- `check_anatomy` 0 faults, `check_arms` no new flags.
- Contact sheets and the hood GIF reviewed by eye.
- RAM over 4 GB and one browser test at a time (render lock).

