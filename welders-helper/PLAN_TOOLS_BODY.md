# Plan: Welder's Helper — real tools, real hands, real body positions

(The overall game plan stays in `welders-helper/PLAN_PLAYABLE.md`. This plan pauses it after Step 3's first cut and comes back to Step 3, clamping up, when this is done.)

## Context
Shad played buffing on his phone and saw problems:
- The hands, fingers and grinder don't look or move like the real thing (it looked like two grinders).
- The tools are simple shapes: the stinger is 4 shapes, the rod is a plain cylinder, there's no ground clamp and no handheld amp remote.
- Every hand uses one shared grip.
- The body reaches for the tool instead of holding it the way a helper does.

He wants time spent studying the body mechanics, how each tool looks, and how it looks *in use*, so the game feels hands-on.

**His answers:**
- **Research:** I study it on the web and he corrects it from experience.
- **Tools:** built in code with real proportions; no free models, no brand names.
- **Hands:** a proper grip for each tool first.
- **Body:** the helper's own body on each job first; Griff later.
- **Tools to do:** all of them. Grinder, cord and the rack on the rig; stinger, 6010 rod, leads and ground clamp; amp remote; tiger torch and temp stick.
- **Checking:** a private "tool bench" page on his phone, rated 8+ before anything goes into the game.
- **Order:** grinder and grip first.
- **Gloves:** leather welding gauntlets.
- **Stinger:** classic jaw-type stinger, 1/8" 6010 root rod.

## What exists to build on
- **Body and hand bones:** the body is CC0, built into `crew-model.js`. Each hand has 15 finger joints.
- **Helpers in `concepts/site/parts/crew.js`:**
  - joint tools `ik2`, `rotTo`, `setWorldQ` (lines 325-333)
  - `sampler`/`sample` and `baseFrame` for poses
  - `setupMe`/`meFrame` for your body
  - `PLAY.bodyFx`
- **Hands now:** gloves are the hand mesh painted with a creased shader (`crew.js:100-139`). `cuffs()` is at `crew.js:336`. Every grip is one shared set of finger turns (`P.grip`, `P.curl`).
- **Tools now:**
  - `grinder()` in `play/buff.js:92` (about 22 parts, the best one so far)
  - the stinger in `crew.js:389`
  - the rig grinder post in `truck.js:338-351`
  - reels and leads in `truck.js:320-438`
  - the rod oven in `truck.js:352`
  - `torch()` in `fp/index.html:276`
- **Research already done:** `concepts/poses/poses.json` (5 sources, notes per clock position) and `poses_baked.json`, which includes `helper_buff_bevel`, `helper_grind_root`, `helper_hand_rod` and `helper_torch`. Also `research/handson_ref.md` and `research/welding_ref.md`.

## The work, in order (each piece: build → tool bench → Shad rates → into the game)

### 1. Reference sheet (`welders-helper/research/tools_body_ref.md`)
Web research written as short plain notes plus measurements. Shad corrects it before any building.

**Grinder:**
- 7" grinder sizes: body length, gear head, guard angle, side handle positions.
- Paddle trigger and lock-off.
- Flap disc vs wire cup vs wire wheel.
- How the cord runs off the back and over the shoulder or arm.

**Grinding posture:**
- Two hands; side handle in the off hand, thumb over the top.
- Body braced: elbows in, back straight, knee down.
- Keeping your head out of the spark line.
- Disc angle on a bevel vs on the root.

**Stinger and rod:**
- Jaw stinger parts and sizes: lever, spring, jaw grooves at 45° and 90°.
- Rod clamped by its bare end.
- How it's held: pistol grip, other hand steadying.
- Rod drag angle.

**6010 rod:** 1/8" x 14", flux colour, bare grip end about 1", colour dot, stub length when it's done.

**Leads and ground clamp:** lead size, how leads lie in snow, how they're tied to the pipe; the spring ground clamp and where it goes.

**Amp remote:** handheld box, big knob, lead or clip, where it's carried.

**Torch and temp stick:** tiger torch bell, hose, regulator, flame shape; temp stick chalk and how you swipe it.

**Helper body positions:**
- buffing the end
- signalling
- handing a rod butt-first
- catching the stub
- kneeling to grind the root
- turning the remote

### 2. Hands: gauntlets and grips (`concepts/site/parts/hands.js`, new)
- **Gauntlets:** leather welding gauntlets on your helper.
  - Their own mesh over the hand bones: thicker fingers, seams, a stiff long cuff over the coverall sleeve.
  - Darkened fingertips and palm, scorch marks.
  - The old painted glove is kept for the other crew.
- **A grip library:** each grip stores turns for every finger joint, built for that handle's size. Grips:
  - `grinderBack` (trigger paddle under the fingers)
  - `grinderSide` (wrapped round, thumb over)
  - `stinger` (pistol grip)
  - `rodPinch` (rod held between thumb and two fingers)
  - `remoteKnob` (thumb and finger on the knob)
  - `torchWand`
  - `signal` poses (point, fist, flat hand)
  - `rest`
- **Order of placement:** the hand is placed on the handle first, then the arm reaches (`ik2`) and the wrist is turned with a full twist, not just aimed. Fingers then close until they touch the handle, so they no longer pass through it.
- **Reuse:** the `PLAY.bodyFx` helpers.

### 3. Grinder, cord and the rig rack (`concepts/site/parts/tools.js`, new; buff.js uses it)
**The grinder:**
- 7" grinder rebuilt to the reference sizes: ribbed gear head, vented motor, paddle trigger with lock-off, back handle, side handle on either side, half guard that turns.
- Swappable flap disc, wire cup and wire wheel, with discs that wear down.
- No brand.

**The cord:** a hanging, sagging cord to a power box (spider box) that follows the grinder.

**The rack:** the rig grinder rack rebuilt with hooks or a tray, coiled cords and a bin of discs and wheels. It replaces the post in `truck.js:338`.

**Buffing posture redone:**
- one knee down, elbows braced
- disc at the bevel angle
- head out of the sparks
- both grips from step 2
- the see-through-arm trick stays as a fallback

### 4. Stinger, 6010 rod, leads, ground clamp (tools.js)
- **Stinger:** jaw stinger with lever, spring and grooved jaws; the rod clamped in a groove.
- **Rod:** 6010 with flux, a bare end and a colour dot. It burns down to a stub with a glowing tip.
- **Leads:** sagging leads to the reels; a spring ground clamp on the pipe.
- **Rod can:** rebuilt with rods in it.
- **Where it shows:** Griff's hand and the rod handoff later.

### 5. Amp remote (tools.js)
- **The remote:** a handheld box with a big notched knob, its lead, and a belt clip.
- **How it's used:** held in your hand when you're asked "Up five!", with the thumb-and-finger grip turning the knob.

### 6. Tiger torch and temp stick (tools.js)
- **The torch:** bell, wand, valve, hose to the propane bottle, and a flame that bends in the wind.
- **The temp stick:** the chalk stick with its cap.
- **How it's held:** torch-wand grip and torch posture for Step 4.

### 7. Helper body positions
Each job gets a set pose built from the baked poses (`helper_buff_bevel`, `helper_grind_root`, `helper_hand_rod`, `helper_torch`, `helper_wait_watch`) plus live adjustments:
- arms reach to the tool's grip points
- feet planted
- the body leans toward the work

Signalling gets real arm signals: forearm up with a circling finger, arm out pointing, flat-hand stop.

## The tool bench page (`concepts/site/bench.html`, new; private page)
- One tool at a time on a plain stand: turn it with your thumb, zoom in.
- A "held" view shows the gauntleted hands gripping it.
- A "posture" view shows the helper body using it.
- My reference notes for that tool are shown beside it.
- Same file structure as `play.html`, loading `parts/hands.js` and `parts/tools.js`, so the game uses exactly what Shad approved.

## Files
- **New:**
  - `concepts/site/parts/tools.js`
  - `concepts/site/parts/hands.js`
  - `concepts/site/bench.html`
  - `research/tools_body_ref.md`
  - `tests/check_bench.py`
- **Changed:**
  - `play/buff.js` (uses the new grinder and grips)
  - `play/lineup.js` (signal arm poses)
  - `parts/crew.js` (gauntlets on your body, grip hooks)
  - `parts/truck.js` (the rack)
  - `play/build.py` (adds the bench page to the published files)
- **Not touched:** the live `index.html`.

## Verification
- **`tests/check_bench.py`:**
  - every tool builds with no console errors
  - finger tips sit on the handle surface (distance check), not inside it
  - triangle counts stay phone-friendly
  - screenshots of every tool in all three views
- **Existing tests still pass:** `check_play_buff.py`, `check_play_lineup.py`, `check_play_walk.py` (rerun in the background after each piece; check free memory first).
- **Shad's check:** the bench page is published privately to his phone and he rates each tool and grip. 8+ goes into the game; under 8 gets reworked from his notes.
- **Saving:** a local git commit after each piece; never pushed. `RESUME_HERE.md` is updated each time.
