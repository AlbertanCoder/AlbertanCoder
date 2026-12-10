# Plan: Welder's Helper — the playable joint (aiming for 9/10)

## Where we are (2026-12-10)
- Step 0, tidy up: done.
- Step 1, walk the site: done. Shad rated walking 8+.
- Step 2, buffing: done. Shad rated the redo (real arms, steady view) 8+. Walk into the hoarding, tap "Buff the bevel", circle your right thumb round the pipe end. Rust and frost come off where the disc goes; sitting on one spot turns the steel straw then blue and rounds the land; Griff passes or fails it and says why.
- **Step 3, guide the joint in: next.**
- Steps 4 to 7: not started.

## Why
Shad rates the night-site concept 6.5-7.5: "looks really really good", but he wants to *play* it, not look at it. He wants a hands-on first-person sim (button to switch to third person) where you do one whole joint as the helper, start to finish, with your own thumbs, on his iPhone held sideways.

Shad's answers:
- One whole joint.
- Drag the tool with your right thumb; your left thumb walks.
- A button switches to third person any time.
- Real recorded sounds are OK.
- Free models and textures with a credit line are OK.

## The big idea: new looks, old brains
The live game already holds most of the *rules* of a joint. Its free-roam mode runs buff → bring → fit → prep → root → tracks → pull → move, and it already has:
- patience, Dylan's strikes, run-off, X-ray faults and the end card
- Griff's, Dylan's and Kurt's lines, and the career save

It looks fake because its 3D scene is old. The new site concept (`concepts/site/` with `parts/*.js`) and the first-person close-ups (`concepts/fp/`) look good, but you can't play them.

**So:** a new page, `play/index.html`, that loads the good-looking site parts and the first-person hand pieces, and reuses the game's rules. The old 3D calls get re-pointed at the new scene. The current live game stays untouched until the new one beats it. Then it takes over and the old one is retired.

## What you'll do on the joint (each job is a thumb gesture you can be good or bad at)
1. **Walk to the job:**
   - Left thumb: a floating stick. Right half of the screen: look.
   - One big context button: Buff / Signal / Torch / Rod…
   - A camera button switches between first and third person. Hand jobs glide into first person by themselves and back out after.
2. **Buff the bevels:**
   - Right thumb drags the grinder round the pipe end, and the steel turns bright where you've been.
   - Hold too long in one spot and you round the land; Griff will notice.
   - Sparks, grinder pitch dropping under load, and one green/red ring at the disc as your only cue.
3. **Guide the joint in:**
   - Draw the real crane hand signals on screen: circles up to hoist, down to lower, point to swing, flat wave to stop.
   - The sideboom answers a beat late and the joint swings, so you stop early.
   - Bump the bevel and you re-buff it. Stand under the load and you're run off.
4. **Clamp up:** tap the wedges in rhythm and crank the clamp with circle drags. Then check the gap with a rod stub.
5. **Preheat:**
   - Sweep the tiger torch round the joint. You "paint" the heat on: frost melts, the wet ring dries, 6 o'clock stays cold if you skip it.
   - Swipe the temp stick: chalky means not yet, wet smear means good.
   - Torch roar; the wind bends the flame if the tarps aren't tied.
6. **The root, beside Griff:**
   - He moves round the pipe in the researched poses (top, side, kneeling, lying under).
   - On "Rod!", drag a rod from your hip can to his glove, butt first, then catch the stub into the can.
   - "Up five!": turn the amp remote in 5 A clicks, by ear, because the arc crackle changes with the amps.
   - Grind his stops so they feather out.
7. **Grind the root:** chase the wagon tracks before the hot pass catches you, without grinding through.
8. **Leapfrog:** pull the ground clamp, coil the lead with circle drags, then move the hoarding to the next joint. Each chore takes under 30 s and finishes itself near the end.
9. **End card:** X-ray result and pay stub. It tells you *why*: "porosity at 4 o'clock: scale left on the bevel".

## Building order (one piece at a time; Shad plays each on his phone before the next)
- **Step 0: tidy up.**
  - Save the unfinished round-3 crew work (balaclavas, hood, gloves) to git.
  - Fix two leftovers: the washed-out light inside the hoarding, and the crewman walking right beside the camera.
- **Step 1: walk the site on your phone.**
  - Build `play/index.html` on the site parts. A live loop, not the capture-only renderer, so `CAP` and fixed-timer code get split out.
  - Left stick, right-side look, the context button and the camera button.
  - First person: your gauntlets in view, your boots when you look down, breath fog.
  - Third person: your own helper body walking, seen over your shoulder; anything blocking the camera fades.
  - Real sound starts on your first tap.
  - Performance check:
    - Measure frames per second on Shad's iPhone.
    - Have a phone quality setting: fewer trees, softer shadows, lower resolution, bloom at half size.
    - Target 30+ fps.
  - Publish as a private page, check it loads, and Shad walks it. **Checkpoint: Shad rates walking around.**
- **Step 2: the tool-on-steel system and buffing.**
  - One shared "thumb is the tool" system: press on the steel, drag, stay in the band, and the result shows on the metal.
  - It's built from the first-person concept's pipe-end paint and scrub (`concepts/fp/index.html`: `paintEnd`, `scrub`, `composeEnd`, grinder pose in `stepBuff`, sparks).
  - iPhones can't sense finger pressure, so "pressure" means how long you hold and how fast you move.
  - **Checkpoint: Shad buffs a bevel and rates the feel.** This is the make-or-break step: if it doesn't feel hands-on, we fix it before going on.
- **Step 3: guide the joint in.** Sideboom and crane signals, load swing, clamp, gap check.
- **2026-12-10: steps 4-7 are replaced by the whole-joint plan** (you weld as Griff): `~/.claude/plans/functional-singing-marble-*.md`. Kept below for history.
- **Step 4: preheat.** Torch heat painting (from fp `torch`, `paintFrost`, `stepHeat`), temp stick, wind and tarps.
- **Step 5: the root.**
  - Griff's poses per clock position (`concepts/poses/poses_baked.json`), rod handoff and stub catch, amps by ear, grinding stops.
  - Rules reused from the game's `roamRoot` and `roamTracks`.
- **Step 6: grind the root and leapfrog.** Wagon tracks, then pack up and move the hoarding.
- **Step 7: the whole joint in one go.**
  - End card, X-ray, pay stub and career save (reused).
  - A Credits screen listing every borrowed model and sound (`parts/snd/CREDITS.txt`).
  - **Checkpoint: Shad plays the full joint and rates it.** If 9, it becomes the game.
- **After that:** cold hands that wobble your drags until coffee, weather fights, more joints per shift, Dylan's visits. These come from the existing game rules.

## Files
- New: `play/index.html`, plus `play/*.js` for the input, camera, tool-on-steel system and one file per job.
- Rules lifted out of the live `index.html` into a shared `play/rules.js`:
  - data tables and dialogue (lines 448–769)
  - the scoring and patience state `mkG`
  - free-roam phase logic (`updRoam`, `roamRoot`, `roamTracks`, `roamDef`, `xray`, `endShift`)
  - career save
- Reused as they are: `concepts/site/parts/*.js` (truck, sideboom, crew, hoarding, night, sound), `parts/tex`, `parts/snd`, and the crew body in `crew-model.js`.
- The live game `index.html` is not changed during this work.

## Risks I'm watching
- **Phone speed:** the concept is heavy (2,260 trees, a 44k-triangle truck, soft shadows, bloom). Step 1 proves it on the real phone before anything else is built on it.
- **The page host:** it refuses some file types. It served textures and JSON before; sound files are untested. If they're refused, the sounds get packed inside a .js file.
- **Feel can't be judged from stills:** that's why every step ends with Shad playing it, not looking at pictures.

## How each step gets checked
- An automated test per job, like the existing `tests/check_*.py`. It drives fake thumb drags through a `?bot` hook on the new page and checks the steel got buffed, the rod got handed, the fault got recorded, and so on.
- A screenshot set at 1280x720 and 844x390 with no console errors.
- The free-roam tests on the live game still pass (it isn't touched).
- A private page for Shad to play on his iPhone, with his rating saved in `RESUME_HERE.md`.
- A local git commit after every step; never pushed.
