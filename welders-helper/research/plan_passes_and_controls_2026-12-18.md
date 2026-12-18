# Plan change: every pass looks real, and easier controls (voice, tilt, wheel)

## Context
Shad, 18 Dec night, after the one-rod root was called good:
1. Photo-real on every pass, not just the root. Study the hot pass, fill and cap the same way, and get them looking good before moving on.
2. Controls that are easy while you're dragging the rod, and different for phone and PC. With one hand on the rod you can't also work the amps and your wrist. On a real job the welder calls "up" or "down" and the helper turns it.
   - Phone: turning the phone sets the rod angle.
   - Voice: "up 5", "down 2"; the helper repeats it and turns it.
   - PC: the mouse wheel sets the rod angle.
   - Must work on most phones (iPhone and Android, any browser) and desktop browsers. Where voice or tilt can't run, the buttons and pad still work.

The build is stopped at a clean point (commit af0d79d, backed up). The green fan behind the rod on screen was not built; it stays in the Stage 1 list.

## Shad's answers (18 Dec night, asked one at a time; these become answers 52 to 57 in PLAN.md)
1. **Order:** looks first (hot pass, then fill, then cap). The voice and tilt test page goes on Shad's phone alongside, so we know what works before it goes in the game.
2. **Phone tilt:** turn the phone like a steering wheel. Clockwise lays the rod down, anticlockwise stands it up, and the rod on screen turns the way you turn. Small turns: about 20 degrees covers the whole range, so the screen never flips sideways. The pad stays as backup.
3. **PC mouse wheel:** sets the rod angle while you weld. Roll toward you to lay it down, away to stand it up, a couple of degrees a notch; W and S do the same. Leaning in (answer 31) moves from the wheel to two keys shown on screen.
4. **Voice listener:** a small private word listener inside the game, on phone and PC. It knows only up, down and the numbers; no voice leaves the device; it works in every browser and with no signal; one-time download of a few MB. It has to hear you over the arc on Shad's phone before it goes in the game.
5. **Asking for the mic and tilt:** one card before your first weld: "Call your amps out loud and steer the rod by turning the phone?" One tap allows both (the tap iPhone needs). Skip keeps the buttons and pad. It can be changed in settings. PC offers voice only. It listens only while the arc is on.
6. **Test page:** update the phone test page already online (`concepts/site/phonetest/`, live at albertancoder.github.io/welders-helper/phonetest/). Only that folder is pushed to the public repo; the free game stays frozen. The page shows a short result for Shad to paste back.

## What's already there (reuse, don't rebuild)
- `play/voice.js`: words to amps ("down" is one step, "down two", "up five", "town" heard as down). Not loaded by the game yet. Check: `node tests/check_words.js`.
- `play/runrod.js`: live amps calls (`CALL`, steps 2, 5 or 10 saved as `wh_ampstep`, the Up / by / Down buttons; quick taps add up to one call).
- `play/rodpad.js`: the angle pad. `RODPAD.set(ang,push)` is the one way in for every new angle control. The pad keeps drawing the rod as you see it (`RODPAD.scr()`).
- `play/hood.js`: `HOOD.H.sa` / `.ta` / `.gz`, the screen angles of the rod, the joint and the green zone.
- `play/welder.js`: the wheel turns the machine's dial only while that dial is open. Leave that alone.
- Reaching each pass in tests: `__HP.bot(1)` (hot pass) and `__FC.bot('fill'|'cap',1)`, as in `tests/check_runrod.py`.
- Real footage: `FyM4wm0cdQM` (8 inch joint, 6010 then 8010, through the lens 18:38 to 23:19), `xKtuxoLA1BY` (7010 fill, close), `d8BYcS1mW9Y`. Copies are in the old scratchpad `study/v`; download again if gone. Reference only, never in git.
- Tools from the root work: `tests/clip.py`, `tests/arc_compare.py`, and the scratchpad's `still.py` and `compose.py`.

## Part A: hot pass, fill and cap look real (first)
Same method that got the root there: real beside ours, the same ruler, one change at a time, a before and after for each.
1. Add `--pass=hot|fill|cap` to `tests/clip.py` (and the scratchpad's `still.py`), reaching the pass the way `check_runrod.py` does.
2. Study each pass from the real footage, frame by frame. Write up what it looks like through the lens in `research/four_passes_study.md`: the puddle's size and shape on the bead below (no keyhole after the root), how the weave carries it wall to wall, fire and smoke from 8010 against 6010, sparks, the slag coat, and how the bead behind cools and ripples. Find more through-the-lens footage per pass if what's here is thin.
3. Measure our clip and the real footage with `tests/arc_compare.py` (add pass-specific measures: puddle width against the groove, how far back the bead glows).
4. Hot pass, then fill, then cap. Each gets reworked in `play/hood.js` (the puddle quad, bead heat, slag, fire, keeping the root's look intact): a real-beside-before-beside-after clip, opened on Shad's PC and sent; his rating by multiple choice; at 8, or when he calls it good, on to the next pass.

## Part B: voice and tilt test page (alongside Part A, while Shad has his phone)
In `concepts/site/phonetest/`:
- **Tilt:** a big rod drawing that turns as you steer the phone. One tap asks iPhone for motion access; Android needs no tap. Read the steering turn from gravity across the screen (`devicemotion`, with `deviceorientation` as a second reading), zeroed where you hold it, and allow for the screen being sideways. The page reports how steady it is, how fast it responds, and whether the screen flipped.
- **Voice:** the candidate private listener, a small ready-made word model running in the page (TensorFlow.js speech commands: knows up, down and zero to nine). It listens through the mic with echo cancellation while the game's arc sound plays out loud. You say a short list of calls and it counts hits, misses and false alarms. If it can't hear well enough over the arc, the next candidate is Vosk in the browser limited to our words (a bigger download), brought to Shad before switching.
- A result code at the end, for Shad to paste back.
- `tests/check_phonetest.py` extended: fake motion events, and a fake mic fed recorded calls (made offline with Windows' own speech voice) mixed with the arc sound.
- Publish only `phonetest/` to the public game repo, the way 89b10a5 did. Check that nothing else on the site changes.

## Part C: the controls in the game (after Part A, using what Part B taught)
1. **PC wheel and keys** (`play/rodpad.js`): while you strike or weld, each wheel notch is about 2 degrees through `RODPAD.set` (toward you lays it down), with W and S the same. Trackpad scrolling is added up so it doesn't race. Leaning in goes on two keys when the lean is built (Stage 1, head and hood).
2. **Phone steering** (new `play/rodtilt.js`): steering turn, zeroed at the strike, with a small dead zone and smoothing. About 20 degrees each way covers the rod's range; it feeds `RODPAD.set`. While tilt is on it owns the angle; the pad still draws the rod and still does push in and long arc. On Apprentice, turning past the dead zone takes over from Griff, like tapping the pad.
3. **Voice** (new `play/listen.js` with the model, plus `play/voice.js` and `play/runrod.js`): only while the arc is on. A call is heard, `voice.js` turns it into amps using the agreed step (fixing the Stage 8 item where a plain "down" always counted 5), and it joins the same `CALL` queue as the buttons. The helper repeats it ("Down five") and turns it a moment later. A word only counts when up or down clearly wins. The arc sound is taken out by echo cancellation, and headphones are suggested on the card.
4. **The card before your first weld** (`play/ui.js`): one tap asks for the mic and, on phones, motion. Skip keeps the buttons and pad. Settings gets "Call amps out loud" and "Steer by turning the phone". Saved between plays.
5. **Fallbacks:** no sensors, motion refused or a desktop means the pad and keys. No mic, mic refused, or the model won't load means the buttons, with one quiet line from the helper and no error.
6. Stage 8 keeps the rest: the helper's own name and lines, and "what do you want, fives?" before the root.

## PLAN.md and RESUME_HERE.md updates (first thing after approval)
- Order of work: Part A (look of hot pass, fill and cap) comes next, with Part B alongside, then Part C, then the rest of Stage 1 (green fan on screen, hand wobble, head and hood, striking and rod changes, learning it, HUD pick).
- Stage 1, Angle and PC controls: add the steering tilt and the wheel; the lean moves to keys.
- Stage 8: the listener and the in-game voice move up to Part C; the phone part no longer waits.
- Shad's answers table: add 52 to 57 from the six answers above.
- RESUME: replace the "paused" entry with where Part A starts.

## Verification
- **Looks:** for each pass, an `arc_compare.py` table of real against before against after. Then a real-beside-before-beside-after clip, opened on Shad's PC and sent, with his rating. `check_runrod.py --pass=hot|fill|cap`, `check_playtest.py --pc --first` and `check_feel.py` still pass, and the root's look is unchanged (root clip compared).
- **Test page:** `check_phonetest.py` passes with fake motion and the fake mic. Then Shad's pasted result from his iPhone (and an Android if he has one) decides the listener and the tilt reading.
- **Controls in game:** a new `tests/check_controls.py` covers:
  - fake steering turns the rod both ways and the pad matches;
  - a wheel notch is about 2 degrees;
  - the card shows once and Skip leaves the buttons;
  - recorded "down", "up five" and "down down" with the arc playing land in `CALL` as the right amps, and the helper repeats them;
  - fallbacks work with the mic and motion refused.

  `node tests/check_words.js` passes with the agreed step. `check_version7.py`, `check_feel.py` and `check_playtest.py` still pass. On Shad's phone, a before and after video of a rod run by turning the phone and calling amps.
- One graphics test at a time; check free memory first. Each step: commit, push to backup, update RESUME.
