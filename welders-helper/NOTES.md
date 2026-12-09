# Welder's Helper Simulator: build notes

Everything about the game lives in `index.html` (one file; Three.js r149 loads from the jsDelivr CDN). These notes record what the game is supposed to be, so work can continue in any Claude Code session.

## Status

- **Round 1 (done):** one full playable winter shift.
- **Round 2 (done):** career mode. See "Round 2: what's built" below.
- **Round 3 (next):** polish.
- Not yet tested on a real phone outside the Claude app preview. The owner plays on an **iPhone, held sideways**.

## The game

You are the helper (you never weld) for **Griff "Griff" Gunn of Top Gunn Welding**. Griff is the **bead / root welder** on a **poor boy crew** pipeline spread in the **northern Alberta bush**. Pipe is 8"–16", SMAW, **6010 root, downhill**.

### People

- **Griff** is real and agreed to be in it.
  - Tough love, fast and loud. Full swearing is allowed.
  - **Work gags only: no drugs, no divorce, no personal-life jokes.**
  - Real catchphrases: "I'm dialed", "fucking dialed", "hurry up fuck", "you're sprayed right out". Local slang: "hailed out", "right out of it".
  - Wears a pipeliner hood with stickers.
- **Dylan, the foreman,** is real and keeps his real name.
  - Split-second mood swings, from super friendly to screaming lunatic.
  - Shows up when the helper is slow or the hot pass catches Griff. Each visit is a strike; 3 strikes and you're fired.
  - **No drug references.** His fuel is energy drinks, gas-station coffee and schedule panic.
- **Everyone else is fictional:**
  - Kurt, the fitter.
  - Shayne, the hoe operator.
  - Rusty, the hot pass welder, and Tanner, his helper.

### Branding

- The **Top Gunn Welding logo** is redrawn as shapes in code (`LOGO`, `logoSVG`, `drawLogo`): navy wings, white and red stripes, five stars. **Keep the phone number off the logo.**
- Rig: red one-ton with a blue engine-drive welder. Miller-like shape, but **no brand name or logo** on the welder.

### Joint flow (real order, every joint)

1. Signal the pipe in with the hoe. Hold to move, let go to stop. Standing under the load is an instant run-off.
2. Buff the bevels, then check the land.
3. Fit-up with Kurt: gap 1.6–2.4 mm, hi-lo 1.6 mm or less.
4. Preheat to at least 100°C (temp stick).
5. Run Griff's heat on the remote during the 6010 root. He calls amp changes at the top, sides and bottom.
6. Grind the root ("find then fix"). The hot pass chases you; getting caught costs patience, adds X-ray risk and brings a Dylan strike.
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
3. The shift.
4. X-ray results and paystub (`showStub`, which calls `careerBank`).
5. Camp scene (`camp`).
6. Back to the truck screen.

After the 5th shift of a hitch, a days-off summary (`daysOff`) replaces camp, then the next season starts.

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
- **Rep per shift (`careerBank`):** a finished shift is worth +10, plus or minus these:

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
    - Clicky remote: amp drift ×0.6.
  - One treat for Griff per shift, which raises starting patience: double-double +8, donut holes +12, jerky +16. Starting patience can go up to 120.
  - Looks: `COV`, `HATS`, `STK`. Three of each are free. The rest are bought, then worn.
  - The helper's 3D look comes from `S3.setHelper`.
- **Camp (`CAMP`):** one choice per night.
  - Effects carry into the next shift through `C.next`:
    - starting patience;
    - rep;
    - Dylan owing you one, which lets one strike slide;
    - hot pass speed;
    - easier fit-ups.
  - The raise scene only appears at rank 2 and up. It only works if your last shift had zero repairs.
- **HUD:** shows the season and day (e.g. WINTER 7/14) when the HUD is wide enough.

## Accuracy pass (next, before Round 3)

The owner says the simulation isn't accurate yet. Get the real details from the owner (and Griff) before changing anything. Claude can't watch videos. Open questions:

1. **Who does what.** Does the helper really run Griff's heat on the remote during the root, grind the root, preheat and pack the leads? Or do some of those belong to someone else (a preheat hand, or Griff grinding his own root)?
2. **Order of each joint.** Currently: signal the pipe in → buff the bevels → fit-up → preheat → root → grind → pack up. What's the real order, and what's missing (spacers, clamp release, cleaning between passes)?
3. **Fit-up.** Who sets the gap and hi-lo on a poor boy crew, and how (line-up clamp and bar, the welder, the fitter)?
4. **The hot pass.** How soon must it follow the root, and what really happens if the helper is too slow?
5. **The numbers.** 6010 root amps, preheat temperature, gap, land, hi-lo limits. Current values are typical procedure values, not Griff's.
6. **The talk and the day.** Start time, breaks, how the foreman acts, lingo that's wrong.

## Round 3: polish

- Camera cuts.
- Better-looking characters (real 3D models, if hosted next to the page).
- Full soundscape: 6010 and 7018 arcs sound different, plus grinder, torch, diesel idle, wind.
- An audio folder with slots for Griff's real voice clips. No text-to-speech.

## Testing

Open `index.html?bot` to get the test hooks: `window.__G` (game state), `window.__C` (career save), `window.__F` (actions, including `hub`, `camp`, `campPick`, `daysOff`, `buy`, `look`, `careerShift`, `menu`) and `window.__S3` (3D scene). Add `&n=1` to make every career shift a single joint, for fast tests.

The Playwright bots play good, bad and slow quick shifts. They also run the career loop: sign-on, orientation, camp, shop, a full hitch, days off, every season's look, and a fired-in-career shift. It checks for panel overflow at these sizes:
- 844×390 (phone sideways)
- 740×300 (Claude app preview)
- 390×844 (portrait)
