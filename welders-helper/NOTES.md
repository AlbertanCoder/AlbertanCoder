# Welder's Helper Simulator: build notes

Everything about the game lives in `index.html` (one file; Three.js r149 loads from the jsDelivr CDN). These notes record what the game is supposed to be, so work can continue in any Claude Code session.

## Status

- **Round 1 (done):** one full playable winter shift.
- **Round 2 (next):** career mode.
- **Round 3 (later):** polish.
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

## Round 2: career mode (agreed plan)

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

## Round 3: polish

- Camera cuts.
- Better-looking characters (real 3D models, if hosted next to the page).
- Full soundscape: 6010 and 7018 arcs sound different, plus grinder, torch, diesel idle, wind.
- An audio folder with slots for Griff's real voice clips. No text-to-speech.

## Testing

Open `index.html?bot` to get the test hooks: `window.__G` (game state), `window.__F` (actions) and `window.__S3` (3D scene).

The Playwright bot used so far plays good, bad and slow shifts. It checks for panel overflow at these sizes:
- 844×390 (phone sideways)
- 740×300 (Claude app preview)
- 390×844 (portrait)
