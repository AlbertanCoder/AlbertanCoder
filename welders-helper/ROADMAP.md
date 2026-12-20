# Welder's Helper: the roadmap, from tonight to a finished Steam game

The whole story in chapters. `RESUME_HERE.md` says which chapter is current and exactly where it stopped. `PLAN.md` has the detail behind each stage and all of Shad's answers. This file is the order and the finish line.

## Where we are now (update this whenever a chapter or step finishes)

**Bookmark:** the exact chapter and step in progress is the BOOKMARK line at the very top of `RESUME_HERE.md`. After a crash or a reboot, start from it and check it against this whole roadmap.

**At 19 Dec 2026, early morning:** Chapter 0 DONE. Steps 1, 3, 4, 5 and 6 judged 8; step 2's two bottom jobs (the kneeling view, Griff's ducked body) parked at 6.5 and step 7 (the wire wheel on slag) parked at 7.5, waiting on Shad. Chapter checks: check_ownrods, check_controls, check_voice and check_version7 pass; check_runrod only the old Journeyman wander repair; check_pose and check_feel fail at the bottom of the pipe (Griff's hand off the stinger, and the rod tip off your thumb, both from the step 2 bottom work as far as the runs show). Next: Chapter 1, starting with check_feel.

**Done so far:**
- The weld itself, in the browser:
  - the root run with your own thumb or mouse, rod by rod;
  - the hot pass, fill and cap looking like the real thing (PLAN Part A, rated 7 to 8);
  - the arc, puddle and keyhole, called good.
- Most of Stage 1, rated 7 on 18 Dec:
  - the green fan, nodding your own hood (with flash and spots if you forget), leaning, the lens shade;
  - scratch strikes and arc-strike marks, the helper slapping rods in, Griff's one tip per rod;
  - the new screen look (B, on the gear), controller support, words that match mouse or thumb.
- The free web game (frozen) and the phone test page, both live on albertancoder.github.io/welders-helper/.
- PLAN, this roadmap, the handoff prompt, the desktop pick-up shortcut, and the career plan with truck upgrades.
- Chapter 0 (19 Dec): straight rods; spoken heat calls; the rod pail; crossing on the grinder side; hands on the grinder (all judged 8). Parked: the kneeling view and Griff's ducked body at the bottom (6.5), the wire wheel on slag (7.5).
- The grading rule (a judge that sees only the before and after; 8 passes; park after 4 or 5 tries) and the shared heat and memory lock with Dirt Yard and Home Network Security (`%USERPROFILE%\claude-heavy.py`), 18 Dec night.

**In progress:** Chapter 1. Shad's order (19 Dec, on a call): 1) the bottom of the pipe (PARKED at 5 after 4 tries, 19 Dec; what's left goes to job 3) ("gets super weird looking ... you can't really weld it properly because it's so hard to see"), with the rod's angle right all the way round; 2) calling your amps out loud ("does not work. Whatsoever"; in real life you tell your helper up or down on your heat) on iPhone, Android and PC; 3) a real arc and molten puddle on all four passes (Shad, 19 Dec; the job below); 4) real grinders and discs (Shad, 19 Dec; the job below); 5) the slag while it burns and when you chip it ("doesn't look that real"), built on the new puddle. Then his four picks from the 7 (the crowded phone screen, the loud green fan, fiddly strikes and rod changes, leaning on a phone). Plan: `~/.claude/plans/wobbly-coalescing-rainbow-of-0b17333c-11c2-4192-a578-6d41e73f0ac6.md`.

**Missing, in order:**
- Chapters 1 to 12: the rest of the game itself (Chapter 1 now).
- Chapter 13: career mode.
- Chapter 14: music and voices.
- Chapter 15: graphics polish.
- Chapter 16: the Windows app.
- Chapter 17, everything for Steam. Nothing is started yet:
  - no Steamworks account and no fee paid;
  - no final name, store page, screenshots, trailer or price;
  - no AI disclosure and no licence clearance.

## How every session works (Shad, 18 Dec 2026, night)

1. Read `RESUME_HERE.md` (the top section first), then this whole file, then the current chapter's stage in `PLAN.md`.
2. Say in a few plain lines where things stand, then carry on without waiting.
3. Work the current chapter one fix at a time. For each fix:
   - take a "before" picture of the thing, the same shot every time;
   - make the change;
   - take the "after" picture from the same spot and put the two side by side;
   - grade it by the grading rule below. 8 or more is a pass and you keep going; under 8 you keep working on it. Don't wait for Shad's yes. He'll say later if it isn't really fixed, and his word goes to the top of the list;
   - run the checks that cover it (the chapter names them);
   - commit, push the backup (`git push backup claude/focused-newton-16v91f`), and write the commit hash and one plain line in `RESUME_HERE.md`.
4. When a chapter's "done when" is met: put its pictures on the before and after page (`reports/before_after/index.html`, newest on top), tick it here and in `RESUME_HERE.md`, commit, then **re-read this whole roadmap** before starting the next chapter, so the full story stays in view. Then start the next chapter on your own.
5. Shad's playtest notes always jump the queue. Add them to the current chapter (or to "Chapter 0" if they're fixes), then carry on.
6. Stop and ask Shad only for:
   - anything that goes public (the website, Steam, a store page);
   - anything that costs money;
   - anything that can't be undone;
   - choices only he can make (the game's name, real people's voices or names, the Top Gunn logo).
   Everything else, decide sensibly and keep going.
7. Mind the laptop's heat and memory (it hit about 90 C on 18 Dec). One heavy job at a time across all terminals (this one, Dirt Yard, Home Network Security), through the shared lock: run every picture, clip, playtest, game check or build as `python -I C:/Users/SHADHUNTER/claude-heavy.py run --owner "Welder's Helper" --log RESUME_HERE.md --wait 8 -- <the command>`. It checks memory, CPU load and the laptop's temperature, pauses and writes it in `RESUME_HERE.md` when it's hot or memory is tight, and gives the lock back the moment the step ends. Exit 75 or 76: do light work (notes, planning, small edits) and try again. Small windows (960 x 540 is plenty for a look), and never two game tests at once. For pictures, use the graphics card (`tests/still.py`, which uses `--use-angle=d3d11`) rather than the slow software drawing most checks use.
8. **Keep the bookmark current.** The BOOKMARK line right under the title of `RESUME_HERE.md` says the chapter, the step, and the exact next action. Update it after every step, so a crash or a reboot loses nothing.
9. **Hand yourself off.** When the chat gets heavy (around 70% of the context used), or at the end of a chapter:
   - update the bookmark and `RESUME_HERE.md`;
   - commit and push the backup;
   - run `python -I tools/one_window.py handoff`: it opens the desktop shortcut's .bat, waits until the new window's Claude is running and working, then closes the old window and its terminal (Shad, 19 Dec: one window per project, always; the .bat also closes older idle windows before it starts). If the new one never confirms, the old window stays open and carries on.
   Never launch it with work uncommitted, and never keep working after launching it: two sessions must not edit at once.

10. **Grading, a rule every chapter follows (Shad, 19 Dec, tightened).**
   - Each job gets ONE picture with three things side by side: before, after, and the real thing (real welding video frames or photos of the same thing: a real arc, real slag, a real rod at the bottom of a pipe). `tests/pair.py <before> <after> <name> --real=<reference>` makes it. References live in `research/ref/` and `concepts/site/out/study/`; find more with `research/yt_search.py` and `research/yt_story.py` (frames from real videos).
   - A fresh judge subagent, given only that picture, grades the AFTER against the REAL thing, 0 to 10, strictly, with one line on why. Never the code or your own claims. 8 or more passes: commit, push the backup, update the BOOKMARK, move on. Under 8 keeps being worked on.
   - Stuck limit: after 4 tries under 8 (not 5), park it: flag it in `RESUME_HERE.md` under "Waiting on Shad" with its grade and its three-way picture, and move to the next job.
   - **The moment a job is parked (Shad, 19 Dec)**, send it to him right away (`SendUserFile`, proactive; his Duet chat itself only takes posts when he runs `/send-to-project`): the three-way picture (before, after, real reference), your grade, and one short question: "Your grade, and why?" Then move on to the next job without waiting.
   - When Shad is around, send him the three-way picture (`SendUserFile`, proactive) and ask his grade. If he says under 8, ask him exactly why, fix that, and carry on. His grade is final, and overrides the judge's any time.
   - **Shad's grade always beats the judge's, both ways (Shad, 19 Dec).** Judged 7 and he says 8: stop, it passed, move on. Judged 8 and he says 7: stop, ask him what's wrong, rework it, then carry on. Send every before, after and real-reference picture with `SendUserFile` as soon as it's made, not in batches.
   - Every visual change gets this, as pictures or a short clip where motion matters.
  - **Under 8: work it out backwards from the 8; never retry the same thing (Shad, 19 Dec, night; standing rule for every graded job, the parked-jobs retry included).** 8 still passes. When a job scores under 8, stop retrying and work from first principles:
    1. **Define the 8.** What exactly a real welder would see or hear in the reference, broken into measurable traits: shape, colour, size, motion, timing, sound.
    2. **Gap analysis.** For each trait, how ours differs and by how much. Name the single biggest gap.
    3. **Root cause.** Why that gap exists: keep asking "why" until the real cause shows: a wrong physics model, the wrong reference, the judge measuring the wrong thing, a rendering or engine limit, or a misunderstanding of the real process.
    4. **Research the real thing in depth** (how it truly looks, sounds and behaves, and why), and question your own questions: are they the right ones?
    5. **Plan backwards.** The smallest change that closes the biggest gap, and a prediction of the new score before trying it.
    6. **Try, compare, learn.** Before and after against the reference, check the prediction, update the understanding. Every retry must change the approach.
    Each job's note, and every parked note, shows the questions asked, the root cause found, what changed and why, and the scores (predicted and judged).
   - Each chapter's "done when" means every job in it passed at 8 or more, or was parked under the stuck limit.

Standing rules (all in `PLAN.md` and `CLAUDE.md`): plain English with Shad, never push this branch to `origin`, the free web game stays frozen, no real brand names or logos in the game, Griff and Dylan are real people (work gags only), leave the Dirt Sandbox alone.

---

## Chapter 0: tonight's playtest fixes (18 Dec, night): DONE 19 Dec (steps 2 and 7 parked, waiting on Shad)

**Goal:** everything Shad hit on his 18 Dec night playtest is fixed and looks right in pictures.

**Work, in this order:**
1. **Straight rods.** No bends anywhere; the rod goes in the stinger straight (`play/weld.js` `rodBend` returns 0, stance `bend:0`). PLAN Stage 5f already called for this.
2. **The bottom of the pipe (6 o'clock).** The view was a camera under the pipe staring straight up, with the rod pointing at your eye, so the angle couldn't be read and the angle pad went haywire. Now any rod that runs into the bottom gets a kneeling welder's view: head low beside the pipe on his own side, a little along it, looking up and in, held still for the rod (`play/weld.js` `rodView`, `G.roll.fixed`). Then make Griff's body match from outside: kneeling with his head ducked under the pipe, stinger straight under the joint (PLAN 5e).
3. **Spoken heat calls.** "Up", "down", "up five", "down five" do nothing today, because the word listener was never put in the game (it waited on the iPhone test page). Build it: a small private word listener in the page that knows up, down and the numbers (the TensorFlow.js speech-commands model knows exactly those words), mic only while the arc is on, nothing leaves the device. Feed `play/voice.js` (words to amps, using the agreed step of 2, 5 or 10) into the same call queue as the buttons (`CALL` in `play/runrod.js`), so the helper repeats it and turns it. One card asks for the mic before your first weld (answer 56). If the mic is refused or the model won't load: the buttons, and one quiet line from the helper.
   - DONE 18 Dec night, judged 8 (`reports/before_after/pairs/voice_calls.jpg`). `play/listen.js` is the phone test page's listener in the game: the card "Call your amps out loud?" (Use my voice / Skip) comes up once as your first rod starts and pauses the game; Settings has "Call amps out loud". Mic only while the arc is on, plus 3 s after. Calls go through `RUNROD.callAmps`, so you see "You: Up 5!" and Griff says it back. `VOICE.parse(words, step)` takes the remote's step for a bare up or down (`RUNROD.by`). Mic refused or the listener won't load: Griff says once, "Can't hear you. Hit the buttons, I'll turn it."
   - Check: `tests/check_voice.py` (spoken calls through a pretend mic, the card both ways, the mic refused), all pass. Pictures: `tests/voice_shots.py after`, then `before --old=<commit>`. Test switches: `?voice=1` turns it on with no card, `?voicecard=1` shows the card even in a test.
   - Learned: the listener's first 2 s after the mic starts are thrown away (at 1.2 s, as on the phone page, the mic waking up read as an extra "up"). "Down, down" can land as one call of 4 or two of 2.
   - The judge's notes for later (not needed for the pass): nothing on screen shows the mic is listening during the weld, and Griff's caption says "Up 5" in figures.
   - `check_runrod` passes apart from one case that fails the same on the code before step 3: Journeyman "wander" (the bot 3.5 mm off the gap's centre) blows through once and gets a repair it shouldn't (12 cold-lap faults, 1 repair, 449 s). Open; look at it with Chapter 2's defects.
4. **Rods in a rod pail.** Today the rods sit in a little steel tube on top of the pipe (`kit()` CAN in `play/weld.js`, `placeCan`), and the helper walks round carrying it at his side (`play/weld.js` near line 650). Make it a pail on the snow by the joint with the rods standing butt up, the way most welders keep them. The helper carries the pail by its handle when he changes sides. The same pail replaces the standing `rodcan` tube in `parts/hoarding.js`.
   - DONE 19 Dec, judged 8 on the third judged try (7, 7, 8; `reports/before_after/pairs/rod_pail_try1.jpg` to `try3.jpg`). The pail (`kit()` in `play/weld.js`, origin at its bottom, `CAN` kept as the name) sits on the snow at `PAIL` (.62 out, 1.0 along on your side), 25 cm tall, 25 across at the top, 18 rods butt up, a black wire bail with a grip leaning over while it sits (`bail(k)`). The helper bends his knees to take a rod (`H.drop(.36)`, lean .3, 1.1 s), carries it by the grip at his right side (pail at hand -.44), the stub bucket a touch out from his left hand. In helper mode you carry it the same way (`swCarry`). `parts/hoarding.js` `rodPail()` is the same pail for the spare by the propane bottle. Pictures: `tests/pail_shots.py <name> [--old=<commit>]` (joint, fetch, carry).
   - Learned: holding the arms out with `H.reach` while he walks makes him hunch, whatever the height; let the walk swing them. The judge's small knocks for later: the pail is small and partly hidden in the joint shot, the crouch is a bit stiff, the glove hovers over the rods.
   - `tests/check_play_hands.py` fails before and after the pail at the same place (the "Help Griff on the root" button never shows: the game now opens with you welding), so it's out of date, not broken by this.
5. **Crossing the pipe on the grinder side.** When the welder goes over the pipe to do the other half, he goes over on the grinder side of the joint (the grinder rack is on the pipe at `STAND.ZS`, +1.08 along it). Today he crosses a metre out on whichever end he's standing (`switchFrame`, `G.gz` in `play/weld.js`). The helper's crossing (`play/crewhand.js` `ZC`) follows the same rule. Don't climb through the rack itself.
   - DONE 19 Dec, judged 8 on the third try (7, 7, 8; `reports/before_after/pairs/cross_grinder_side_try1.jpg` to `try3.jpg`). Found: kneeling for the bottom, Griff ends up just to the grinder side (z +.15), so "a metre out on his own end" put him through the rack (it covers .73 to 1.41 along the pipe). Now Griff goes over at `SWZ` .26 along (between the joint and the rack), facing the rack (`ry` 0, `back:-1`), his legs swung back over the joint. The helper goes over at 2.0, well past the rack's far end, both at the side change (`hSwitch` in `play/weld.js`) and for his other jobs (`play/crewhand.js` `ZC`). In the climb itself (`overFrame` in `parts/crew.js`) the leg swings up to 86 degrees (was 98, kicked out above the hip) and he leans in up to .42 rad (was .57, lay along the pipe with his head out over the rack).
   - Pictures: `tests/cross_shots.py <name> [--old=<commit>]` (one fixed camera, a frame a second from the start of the side change; bystanders hidden). `tests/pair.py <before> <after> <name>` stacks a before and after for the judge and the page.
   - Check: `tests/check_ownrods.py` passes ("over to side two").
   - The judge's small knocks for later: the climb is still a stiff bike-mount leg swing (PLAN 5c's movement test, Chapter 5); from that camera Griff's hood comes close to the remote box in one frame.
6. **Floating arms while grinding.** Not fixed yet (no record of it anywhere). Find it in pictures: the helper grinding the root and brushing (`play/rootgrind.js`, `play/capjobs.js` `carry`), and your own arms when you grind. The hands have to sit on the grinder's grips and the arms reach them.
   - PART DONE 19 Dec, your own arms, judged 8 on the second try (`reports/before_after/pairs/grind_arms_try2.jpg`; try 1 was measured only). Found with `tests/grind_shots.py`: grinding yourself (weld mode), the left half's bottom left your right palm 25 cm off the back handle (the motor trailed "back along the groove", which on the left half hung it straight down under the pipe), and at 2 o'clock your left palm sat 11 cm off the side handle. Your body also jumped sides partway down each half (about 1 o'clock right, about 5 left) where the back handle crossed over the top. Fix, in `play/rootgrind.js` and `play/capjobs.js` (same code): `mySide()` picks your side by the half the wheel is on (it changes only once the wheel is .25 rad into the other half, eased over a fifth of a second); the motor sticks out toward your side and a little up (`n + (side, .25)`, the crew hand's rule with his .6 made 1); your body stays on that side and comes in closer as the back handle goes under the pipe. All palms now 4 to 7 cm off their handles. Check: `tests/check_version7.py` all good.
   - Pictures: `tests/grind_shots.py <name> [--old=<commit>] [--at=rootgrind|brush1] [--crew]` (a frame as the wheel passes 12:30, 2, 3:30 and 5 on each half: your view, and a camera in front of you; prints each palm's distance to its handle). `--crew` plays the crew game in the welder role so the crew hand grinds (not tried yet).
   - The judge's knocks for later: in your own view the forearms sometimes read as brown lumps over the grinder (the first-person cut shows only 30 cm round your hands); the front views are dark.
   - DONE 19 Dec, the crew hand (judged 8 first try, `reports/before_after/pairs/crew_settle_grinder.jpg`). Measured all the way round with the new `--trace` (palms every 0.1 s): while he works, his palms were already 2 to 6 cm off the handles at every clock (grinding and brushing). What floated was setting it down: the grinder jumped from his hand onto the pipe the moment he got to his spot, his hands 60 to 74 cm behind it, catching up over a second (start of each half). Fix, in both files: settling in (now .9 s) his left hand takes the side handle (.3 s), then the grinder goes from where it hung onto the pipe (.6 s); lifting off at a half's end it comes up off the pipe with his hands on it; walking, it turns into its hang over .6 s, and it no longer sits a frame at the next half's start (`handOn`, `carry(H,dt)`). His hands now hold each handle as a tool grip (`dir`, pinky to index; the grips' `ax` run the other way), which is what lets them keep up: plain holds are capped at .6 m/s in `parts/crew.js`, tool grips at 2. Palms now 3 to 4 cm off everywhere; the only flag left is his left hand taking hold in the first .2 s.
   - DONE 19 Dec, your own brushing (judged 8 first try, `reports/before_after/pairs/own_brush_sides.jpg`). Kneeling, just past 12 on your right half the side handle stands up over the top of the pipe, 60 cm from your left shoulder: your left palm was 14 to 16 cm off it for half a second every pass. Just past 6, before you change sides, the back handle hangs under the far side (right palm 13 to 14 cm off). Fix (PLAN 5b, "if a reach is too far, he moves his feet"): `reachIn()` in both files shuffles you in toward a handle that's more than 46 cm from its shoulder and eases you back out once both hands have room, never nearer the pipe than 30 cm, mirrored across when you change sides. Brushing now 3 to 7 cm all the way round; your root grind too, except 10 cm for a moment just past 6 before you change sides (left alone: switching sooner there would let a small thumb wiggle near 6 throw you back and forth across the pipe).
   - Tried and taken back out: turning the grinder over on your right half (fixed the top, made the bottom worse, 10 to 19 cm). The real fix for the top is the stance in `research/tools_body_ref.md`: at 11 to 1 a helper stands bent over the wheel (the crew hand does; you kneel the whole way round), and past 3 and 9 he flips the grinder so the side handle points down (Shad's answer, 10 Dec). Both belong with Chapter 5 and 6.
   - `tests/grind_shots.py` now also takes `--trace` (worst palm per half hour, and each moment over 10 cm with the job state), `--settle` (a strip of 10 frames as the crew hand sets the grinder on the pipe), `--clocks=.8,1.1,5.42 --tol=.07`, and draws your body solid from the outside camera. Checks: `tests/check_version7.py` all good.
   - Seen in the pictures, for Chapter 5: on the right half the crew hand bends right over the pipe with his face close to the wheel at 3 and 5.
7. **Buffing slag out of the weld looks fake.** The wire wheel on the hot pass and between fill and cap (`play/rootgrind.js` brush mode, `play/capjobs.js`). Study real footage of a wire wheel on pipeline slag first: dark glassy slag that cracks and flicks off in chips and flakes, bright steel and fine brush marks underneath, a spray of fine sparks and dust, the wheel's knots a blur. Then rebuild it to match.
   - PARKED at 7.5 after 5 tries (19 Dec, 342070a, kept in the game). YouTube wouldn't play in the test browser, so the study (in `research/four_passes_study.md`) went by thumbnails and what's known. Done: the wheel's blur with a frayed edge, crust that cracks off the middle on the first pass and holds at the toes, satin brushed steel with finer ripples (the hot pass's own material), flakes, dust and short sparks. Still wanted (last judge): flakes smeared by speed, not round dots; a dust haze; the brushed bead less like an evenly white tube. Close-ups: `tests/brush_shots.py`.

**Done when:** each of the seven has a before and after picture judged better, the checks pass (`tests/check_pose.py --photos` for the welder's body, `tests/check_ownrods.py` and `tests/check_controls.py` for the controls at the bottom, `tests/check_runrod.py`, a new check for the voice words, `tests/check_feel.py`), all committed with hashes in `RESUME_HERE.md`, and the pairs are on the before and after page. Then a short note for Shad to play it (`python -I tests/serve_phone.py` serves it to his PC and phone on home Wi-Fi).

## Chapter 1: finish Stage 1, see it and control it: CURRENT

**Goal:** the controls are easy on phone and PC, and Stage 1 reaches Shad's 8 (he rated it 7 on 18 Dec).

**Work:**
- His four picks from the 7: the phone screen is crowded at the bottom while welding; the green fan is too loud; striking and the rod change feel fiddly; there's no way to lean in on a phone.
- PLAN Part C: steering the rod by tilting the phone (`play/rodtilt.js`), the one permission card for mic and tilt, settings for both, fallbacks. Tilt waits on Shad's result from the phone test page (albertancoder.github.io/welders-helper/phonetest/). If it hasn't come, skip tilt, do the rest, and remind him once.

**Job 3: a real welding physics engine: the arc, the rod and the molten puddle, root, hot pass, fill and cap (Shad, 19 Dec; rebuilt the same evening).** Placed after voice and before the slag: slag floats on the puddle and freezes behind it, so slag built on today's puddle would be thrown away. It pulls Chapter 2's live puddle and defects and Chapter 3's look forward for all four passes; those chapters keep only what's left (the sound, the X-ray and cut test reading the bead record). The full plan: `~/.claude/plans/wobbly-coalescing-rainbow-of-0b17333c-11c2-4192-a578-6d41e73f0ac6.md`.
- Why it matters on the way to Steam:
  - The weld is the heart of the game; everything else is the cherry on top.
  - The holy grail is the weld through the lens: everything dark except the bright puddle and the arc, the rod burning off, the metal wetting in at the edges and freezing into a bead.
  - A buyer judges it from the trailer and the first minute under the hood, and real welders, the people Shad most wants playing, spot a fake puddle at once. Every later chapter (defects, the film, the test, the store page) is built on top of it.
  - Shad: "a one-to-one experience, as close as possible to the real deal. Actually welding, putting a real rod in."
- What's wrong now: nothing in the weld is metal.
  - The puddle (`hood.js` `M.pud`) is a flat rectangle with a painted pool.
  - The flame is a card that turns to face you, and the arc a white blob sized by a noise curve.
  - The rod shortens by the clock, not the amps.
  - `puddle.js` only works out a few numbers.
  It reads as a sticker or a GIF following the rod. The bottom of the pipe was parked at 5 after 4 tries (8f64300) because those tries changed the camera, never the metal.
- What it must do: real outcomes come out of the simulation, never scripted.
  - Too hot burns through, drips through the pipe and distorts it.
  - Too cold leaves lack of fusion.
  - Undercut, porosity, cold lap, slag inclusions, a sag at the bottom, a run-ahead down the side.
  - Amps, arc length, rod angle, travel speed and gravity by clock position all matter as they do on real pipe.
- How: our own engine, from the ground up, at real scale (mm, seconds, amps, volts, kelvin), plain JavaScript (`play/weldphys.js`), drawn by Three.js (`play/weldfx.js`). No ready-made engine does welding: game physics engines move solid bodies, fluid libraries don't melt or freeze, and engineering weld simulators take hours per second. Built and tested in this order:
  1. heat in the steel, melting and freezing (checked against Rosenthal's moving-source answer);
  2. the rod burning off by the amps, which you feed in to hold the arc; the arc's length, volts and aim; droplets, short circuits and sticking;
  3. the liquid metal: gravity by position, surface tension, arc pressure, wetting only where the steel melted;
  4. the root gap: keyhole, penetration, drip-through, icicles, holes;
  5. chemistry from the coating: the gas shield, gas in the puddle and porosity; slag floating or trapped;
  6. shrinking: the gap pulling closed ahead of you, distortion;
  7. sparks, smoke and the coating's flame as physical particles;
  8. the look through the lens from real brightness: every cell glowing by its temperature, the liquid mirroring the arc.
- **PC first, for Steam (Shad, 19 Dec).** One setting, Weld detail (Low, Medium, High, Ultra), scales the cell size (0.4 to 0.1 mm), the steps, the sparks and smoke, and the mesh. A gaming PC can crank it, and High and Ultra run the heat and liquid on the graphics card. A phone comes later at Low, as a scaled-down afterthought, only if it can work. The physics is the same at every level.
- Stages:
  - A. Real footage (found online by us, saved with its source in `research/ref/lens/`, listed in `research/lens_refs.md`) and the physics write-up (`research/weld_physics.md`).
  - B. The engine headless, with `tests/check_weldphys.js`, which checks physics, not looks.
  - C. A sandbox page (`concepts/site/lab/weld.html`, local only), graded through the lens first.
  - D. Into the game for all four passes, keeping the names other files read (PUDDLE, RUNROD's fields, BEADLOG).
  - Progress (19 Dec): Stage B steps 1 to 7 done (`node tests/check_weldphys.js`, 52 checks). Speed, part 1 done: the shortest ripples smoothed (shallow-water flow ran them far too fast and they set the step), sub-steps down 3 times, a Medium root frame 22.8 to 12.4 ms, Low 9.9 to 5.4, every check unchanged.
  - **Next: Shad's five steps for the look and feel (19 Dec, evening; they replace the two quick retries of C1, which stays parked at 6 until step 2 is graded).** His aim: mimic real welding as close to one-for-one as possible, a true physics engine, not stickers. One at a time, in this order, each graded as always: before, after and a real through-the-lens video frame side by side, a strict fresh judge, 8 passes, park after 4 tries under 8 (sent to Shad, onto the review page). Each try committed, its hash and grade noted.
    1. **Light from heat.** The arc's and the puddle's brightness worked out from the engine's real temperatures: each cell glows by its temperature and its emissivity (Planck, real units), the arc by its own light, all in high dynamic range; the arc far brighter than anything else. No hand-tuned glow. Why first: every later look (the lens, the drops, the smoke) is lit by it.
    2. **A real lens.** The shade number sets how much light gets through by the standard formula (shade = 1 + (7/3) log10(1/transmission), so each shade is about 2.7 times darker): shade 9 shows the joint, shade 13 little but the arc and the puddle. The puddle reads as a bright orange pool with an edge, ripples and slag. This is the old C1 goal done properly ("what the puddle looks like under a welding hood").
    3. **Metal transfer.** Drops seen travelling from the rod's tip into the joint (the engine's drops given a flight, not landing at once), with the spatter flying off them.
    4. **Sound.** The 6010's crackle made from the engine: each short, burst and drop, by the arc's current and length.
    5. **Smoke and slag from the heat.** The engine's smoke and the coating's flame (step 7) and its slag drawn, drifting past the lens.
    Why here: the engine's physics (steps 1 to 7) is in, and the lens view is the game's top visual target; this turns the physics into what a welder sees and hears.
    Steps 3 to 5 are now folded into Shad's digital twin below (metal transfer is M4, sound M6, smoke and slag M7 and M8).
  - **Next, right after the current lens step (step 2): Shad's digital twin of a 6010 stick arc (OK'd 19 Dec, evening).** His plan doc: https://claude.ai/artifact/TGHDKq6dC1ybgSZjPhF7tg (plain-text copy in `research/digital_twin_plan.md`: Part 1 the real thing with sources, Part 2 the eight modules, their inputs with real values, their number checks). Every real input goes in with true values (rod size and coating, polarity, amps, open-circuit voltage, the machine's constant-current slope and dig, the steel, the bevel, land and root gap, the welder's arc length, travel speed, angles and pressure, the lens shade and tint), and the arc, puddle, sound, smoke and slag come out of the simulation. If something looks wrong, the fix goes into a number or an equation, never a sprite or a hand-tuned glow.
    - Why it matters on the way to Steam: real welders, the players Shad most wants, judge the game in its first minute under the hood. "Good enough" (his doc): at shade 10 beside a real clip you can't tell at a glance which is which, and the arc reacts to your hands the way a real 6010 does.
    - Build order, foundations first (each passes its number checks, then the picture or sound grade):
      1. **M1 Electrical and arc state.** About 1,000 times a second: arc volts from arc length (about 16 V at the ends plus 1 to 2 V a mm), amps from the constant-current curve (about 1.6 A a volt) and dig (boost below about 20 V), the power, lit, shorted or out; the heat split (DCEP), arc blow from the ground clamp. Checks: 130 A set, 3 mm arc gives 24 to 30 V; 2 mm longer dips about 3 A; pushed in, it sticks unless dig is on. Nothing new on screen.
         - **DONE 19 Dec, evening (numbers, checked by `node tests/check_weldphys.js --only=rod`, all engine checks pass):** the machine now droops like a real one (TWI's 8 A for 5 V at 150 A; the dial's amps come at IEC 60974-1's load volts, 20 V + 0.04 V an amp), so 130 A and a 3 mm arc reads 29.1 V at 125 A, and 2 mm longer dips 9.9 A. The doc's "about 3 A" assumed 1 to 2 V a mm; a 6010 needs about 3.5 V a mm to reach its sourced working volts (28 to 32 V), so the dip follows TWI's slope instead. Dig now starts under 20 V (Miller), not 18 (a 6010's arc never got that low). Pushed 0.5 or 1 mm into the work and held: no dig sticks in 0.25 s, full dig burns free and relights. The arc's power is logged 2,000 times a second for M6's sound. The arc still goes out at 7.8 mm (the stated rule now counts from the machine's amps at its knee).
         - Left in M1: arc blow (the arc pushed off line by the ground clamp's side and at joint ends and tacks). It needs the pipe-scale current path, so it comes with the full root round the pipe (step 8).
      - **M2 with M5 (the arc and the pool as a mirror), 19 Dec, evening: PARKED at 5 after 4 tries (3, 4, 4, 5), commits afb9972, 6b68e1d, 931eedd; in RESUME_HERE "Waiting on Shad".** The arc mirrored whole in the liquid, Kirchhoff's reflectance, the eye at a welder's real 40 cm, and the arc's bell drawn as a glowing gas (it had been inside-out and never showed): one crescent hugging the rod tip. Left: thinner and crisper, cooler white, the pool's dotted rim.
      - **M4's numbers, 19 Dec, evening: DONE.** The 5/32 rod's burn-off fitted to ESAB's 4.0 mm figures (it had the 1/8's and burned 13% slow); a 5/32 at 130 A lasts 79 s (Lincoln about a minute, ESAB about 75); drops leave 30 to 150 a second; spatter against ESAB's measured loss. Its picture, the spatter, PARKED at 3 after 4 tries (3, 2, 3, 3; fbbbf4a, 9991a5a; in RESUME_HERE "Waiting on Shad"): the engine's drops drawn as streaks (the light kept, the eye's comet trail and depth of field) and stuck balls cooling into the steel; the judges read the streaks as scratches on the lens. 
      - **M6's sound, part 1, 19 Dec, night: DONE by the ruler.** `play/arcvoice.js` makes the root's sound from the engine's power (p ~ d(V I)/dt), the fry riding on the hanging drop, one fixed filter for the pipe, hood and air fitted to the real 8 inch root, and the pipe's two notes; `tests/twin_sound.py --check` passes against the real root's measures. Shad has two unlabelled clips to pick from. Part 2 DONE (b4b0846): a longer arc louder, hissier and more uneven. Part 3a DONE (502c5e4): the pipe's notes driven by the part of the arc that plays through an opening (`--keyhole` passes). Part 3b DONE (441db9d): about to stick (`--stick`: the shorts speed up, then the dead short and silence). The lab clips carry it (658a06a). **Shad's grade (19 Dec, night): 4 to 5**, "all of the above" (hiss not crackle, no pipe or tube sound, too even, wrong pitch): research real 6010 root sound and compare; reworked NOW, before M7. Try 1 (19 Dec, night, `research/sound_ear.md`): the ruler is now a real 8 inch root heard close (the old one was filmed from metres back); sharp pops, a bright tone, the pipe's ring and the tube's repeat, the crackle clumping with the coating's gas surges; all checks pass; sent to Shad for his grade.
      - **M5's keyhole (found 19 Dec, night, while wiring the roar): PARKED after three rounds of physics (19 Dec, night; findings in `research/weldphys_design.md`, "M5's keyhole"; in RESUME_HERE "Waiting on Shad").** Round 3: the lands melt 1 to 1.25 mm ahead of the tip (about right for a core-sized keyhole); the sheet rule (Taylor and Michael: a liquid sheet thinner than the opening beside it pulls back) opens the root (the arc's share through it 0.3 to 0.49) but never holds a keyhole: the gap ends open behind the arc or bridged solid. The engine's root is about 20% light on metal and has no inside bead. Next up instead: the lab clips' sound track, then M7 smoke. The engine's root opens no keyhole: its pool runs about 2.5 mm ahead of the arc and bridges the open gap, and a stronger arc only drips metal through. A real 6010 root keeps a hole about the core's size at the front of the puddle; it is how a welder reads penetration, it is the dark notch through the lens, and it is where the pipe's roar comes from. Why it matters on the way to Steam: a root with no keyhole can't look, sound or fail (lack of penetration, burn-through) like a real one. Found again by M8 job 3 (19 Dec, night): the good root's inside bead is 0.28 mm proud, a real 6010's about 0.8 to 1.6 mm; the underside is held only by the steel's weight and the arc's electric push, and the coating's gas jet (about 4 times that push, from its gas rate and the cup's exit speed) isn't in it. Done when the good root shows a keyhole about the core's size at the arc that closes behind into the root with its inside bead (about 1 mm proud), the engine's checks still pass, and `tests/twin_sound.py --keyhole` sings on the engine's own root.
      2. **M2 + M3 Arc light, lens and eye.** The arc a narrow column (about 1e8 cd/m2 at its core, white plus sodium yellow and hydrogen red); the crescent from blocking (the coating cup, its length from M4's burn-off, and the bevel walls), not drawing; the lens (shade, tint) and the eye from the current step. Target: thin crescent, white core, puddle readable at shade 10, the joint gone at shade 13.
      3. **M4 Metal transfer and spatter.** Burn-off (a 5/32 rod at 130 A lasts about a minute), 1 to 2 mm drops at 30 to 150 a second with gas bursts, shorts back into M1, spatter as orange streaks that cool and stick.
      4. **M5 The puddle.** The four pushes (arc pressure, magnetic stirring, Marangoni by the steel's sulphur, gravity by clock), the liquid mirroring the arc (the biggest missing piece of its look), emissivity changing smoothly as it freezes, a thin slag film carried to the trailing edge and toes. Checks: 6 to 10 mm wide at 130 A, keyhole about core size, ripples curving back.
      5. **M6 Sound.** Sound pressure from d(V·I)/dt of M1's and M4's spikes at audio rate (Cayo and Alfaro), no recorded loops. Shad's ear: bacon frying, a steady crackle, as if inside a tube; the keyhole open adds the hollow roar from inside the pipe (its pitch from the pipe size). Used as live feedback on arc length and the keyhole: a long arc thins to hiss and flutter, too hot rushes, about to stick speeds up then thuds. Checked against real 6010 root video.
      6. **M7 Smoke and fume.** Made at the burn-off rate, rising in a hot plume; no glow of its own, lit only by the arc (and the shop), so through the lens a faint orange-white haze close to the arc, gone further out.
      7. **M8 Slag, cooling and defects.** The bead's glow fading through the lens, heat colours from each spot's peak temperature, the slag crust from coating used, and defects from the engine's state (undercut, lack of fusion, wagon tracks, burn-through, porosity). Job 1, the bead cooling behind the arc through the lens: PARKED at 3 (19 Dec, night; 883b9a2): the slag now lies as a real film with a cooler top, the camera sees in its own colours; what's left is mostly the pool's look and the lens (parked M2 and M5, step 2). Job 2 DONE (793a794): the engine's inspector, `S.inspect` (burn-through, root faces not fused, cold lap, toe grooves, pores, slag), checked against good and bad hands. Job 3, the root's inside with the hood up: PARKED at 4 (19 Dec, night; 2, 3, 4, 4; 9d9a74c): the oxide film grown by the engine (Paidassi's rate; the inside flooded by the coating's reducing gas), the rust beside it reduced black, the bead's temper blue by thin-film interference, the far pipe end mirrored; it reads flat because the engine's inside bead is 0.28 mm proud against a real 1 mm (the keyhole's work, below). Job 4, the root's outside with the hood up: PARKED at 3 (19 Dec, night; 3, 3, 3, 3; 6a3f089): the slag from `S.sl` as cracked matte glass with glints, the heat bands from `S.oxT`, the smoke's dust, mill scale, ripples and the spatter, all lit by the shop; the judges want the bead raised and nearly flush as on the plate ruler, where a pipe root sits deep in its V (a groove ruler is found: BA_I2H5zUHg 6:53). Next: step 8, the full root round the pipe.
      8. **The full root round the pipe**, 12 to 6 o'clock both sides, amps, angle and speed changing as a real welder would. Plan and progress: `research/weldphys_design.md`, "Step 8". Job 1, gravity by clock: DONE (ce609dd, numbers: `node tests/full_root.js --check`). Job 2, a welder round the pipe: DONE (numbers: `play/pipewelder.js`, `node tests/full_root.js --check2`: a clean side 12 to 6, his speed 5.2 mm/s on top, 6.2 at 3, 4.1 underneath, the amps down by twos, a rod change that ties in fused; the 12 o'clock hand carried down leaves cold lap). Job 3, arc blow: DONE 20 Dec (6ad57a1, numbers: `node tests/check_weldphys.js --only=blow`; residual magnetism in the gap and the ground clamp bend the arc against its own stiffness: 20 G tilts a 3 mm arc 13.5 degrees, 40 G 27). Job 4, the tie-ins round the ring: DONE 20 Dec (numbers: `node tests/full_root.js --check4`; the engine's record is a ring shared by both sides, so side two meets side one's weld at 12 and 6, mirrored and cooled; feathered, the roots join with no seam). The clip, the whole root through the lens: PARKED at 3 (20 Dec, tries 3, 2, 3, 3; `research/parked_rootcause/full_root_clip.md`): the lab runs the round now (`lab/weld.html round=1`); what blocks it is the arc's own white spot at the rod's tip, the parked lens jobs' cause. Step 8 DONE.
      9. **Retry every parked job, root cause first (Shad, 19 Dec, night).** Placed right after step 8's job 2 (the step in hand) and before step 8's jobs 3 and 4 and its clip: the full root's clip would be graded on the very looks that are parked (the pool, the lens, the smoke, the cooling bead), so they come first. Shad's words: retry every parked job, graded just as strictly (8 to pass); before retrying each, work out on a deep level why it couldn't get past 8 (what's missing, what keeps going wrong, and whether the cause is the technique, the reference images, the judge's criteria, an engine limit or something else).
         - Why it matters on the way to Steam: a dozen looks sit at 3 to 7.5; the trailer and the first minute under the hood are made of them. Retrying blind repeats the same four failures, so each gets its cause named first.
         - The jobs (all in RESUME_HERE "Waiting on Shad"): the kneeling view at the bottom (6.5), Griff's ducked body at the bottom (6.5), the bottom of the pipe (5), the wire wheel on slag (7.5), the engine's root through the lens C1 (6), light from heat (6; Shad 6 to 7.5), a real lens (3), the arc and pool M2 and M5 (5), the spatter M4 (3), the keyhole M5 (physics, no picture), the sound's rework (Shad 4 to 5; try 1 waits on his grade), the smoke M7 (4), the bead cooling behind the arc M8 job 1 (3), the root's inside M8 job 3 (4), the root's outside M8 job 4 (3; Shad: the judges say the bead sits too deep, though real roots do sit deep).
         - Method: the standing "under 8, work it out backwards from the 8" rule (rule 10 above): define the 8 as measurable traits, the gap per trait and the biggest one, its root cause, research, the smallest change with a predicted score, and every retry a new approach.
         - How: first one cross-job root-cause pass, written in `research/parked_rootcause.md` (one short plain-English note per job: why it stalled, by cause: technique, reference, judge's criteria, engine limit, or other; shared causes named once). Then the jobs in the order the causes say (fix the shared cause once, regrade everything it touches). Each retry: before, after and a real reference in one picture, a fresh strict judge, 8 to pass, up to 4 new tries; the note gets what changed, the new score and the pictures. Still under 8 after that: say exactly what blocks it and what it would take.
         - Root-cause pass DONE (19 Dec, night): `research/parked_rootcause.md` (index, shared causes, the order) and `research/parked_rootcause/` (five notes). Order: 9a the reference and view regrades (the root's outside, the spatter, the smoke); 9b the wire wheel; 9c the camera model, regrading light from heat, the arc and pool with C1, the lens and the bead cooling; 9d the arc's column with a hard edge; 9e the sound's micro-bursts; 9f the engine (settings, the underside's pressure, the arc's push on the keyhole), regrading the root's inside; 9g the bottom of the pipe, the kneeling view and Griff (the body waits on Shad's answer).
         - 9a(1) the root's outside (M8 job 4): PARKED again at 4 (20 Dec; tries 3, 4, 3, 3; best kept: the slag as glass, the spatter fused flush into the hot bevel). Blocked by the engine's concave face (9f), the slag needing the engine's own slag layer, and the bevel walls' look; `research/parked_rootcause/finished_root.md`. Next: 9a(2) the spatter.
         - 9a(2) the spatter (M4): PARKED again at 4 (20 Dec; tries 3, 3, 4, 4). Try 3 put real physics in: drops burn in the air and a drop's carbon bursts it into fine pieces (hairlines now); try 4 found the real camera's white balance is warm (about 2,800 K), which overshot to grey-white uncalibrated. Blocked by the camera's colour (fit in 9c), the bursts coming too far out to show (the drops' oxygen from the arc), and the launch directions; `research/parked_rootcause/spatter_smoke.md`. Next: 9a(3) the smoke.
         - 9a(3) the smoke (M7): tries 1 to 3 (20 Dec; judged 3, 2, 2). A side-view ruler with the flame (SgLNm3KNdJI 1:10); the coating's orange flame built from physics (sodium's D lines, a laminar flame over Roper's length, Burke and Schumann's sheet). Root cause found: drawn parcel by parcel, the flame beads into balls; it needs drawing from the summed gas field (a 3D grid, ray-marched). Try 4 did that (one merged plume, no beads) and kept the gas out of the steel, judged 2: a solid bright pillar that never fades. PARKED again at 2 (tries 3, 2, 2, 2). Blocked by the flame's sheet staying at 2,400 K all the way up (the gas's radiated heat is missing), its length (Roper's laminar 47 to 55 mm against the real 25) and the camera (9c); `research/parked_rootcause/spatter_smoke.md`. Next: 9b the wire wheel.
         - 9b the wire wheel: PARKED again at 4 (20 Dec; tries 3, 4, 3, 3; d0e5b2e, 80db9be, 74b8e67). Found with a new probe (`tests/brush_shots.py --pick`): the white line beside the bead was the far bevel face in the sun and the bead read brown because brushed steel was drawn matte; now both are metal, the ripples shallow and irregular, the slag a smooth crust, the wires dark, a few sparks, against a pipe-groove ruler (WeldTube's cleaned hot pass). Blocked by the scene's warm low sun and blue sky against shop-lit rulers, the cutback's coarse canvas close up, the wheel's face and the bright groove wall; `research/parked_rootcause/game_bottom.md`. Next: 9c the camera model.
         - 9c the camera model (20 Dec, done, all four parked again): the camera's sensor clips hard with a short knee (the crescent's edge now crisp, 0.15 against the real 0.09 to 0.27), and it meters its own clipped picture so the pool's hot core clips as in the footage (white 1.3% of the frame, real 0.7 to 1.06%). Light from heat on the new downhill ruler (i7lxXL1ydFA 1:35): PARKED again at 3 (tries 3, 3, 3, 3; try 4 8fed377 took away the grey slab: the fume's fill now from young fume and only the arc's light that gets out of the groove). Blocked by the flare's shape (an even collar, the real small, lopsided and hard: 9d), the halo and cold bead behind, the symmetric view. The arc and pool with C1: PARKED again at 4 (tries 3, 3, 4, 3; best try 3, 8b3367e). Try 2 put in the arc's plasma leaving the cup from sourced gas numbers (it glows under a millimetre past the rim: not the crescent's cause); try 3 ran the reference's own weld (85 A, gap and land 3/32, the rod straight in, the whip's longer arc), which gave a crescent the real one's size; try 4 (the walls as bare metal) was worse and is off. Blocked by the crescent being even all round where the real bulges on one side (the whip itself in the hand), the walls too light against the meter, the pool's flat look. The lens against the shade table: PARKED again at 4 (tries 4, 4, 3, 4): the eye now adapts with each spot saturating, so the arc stays white and everything else dims each shade (the numbers pass, and every judge agreed on the behaviour); the judge gets the shade table, not camera frames. Blocked by the pool's own look (no edge, shine or keyhole: S3 and S4) and the rod's end covering the pool's front from every view tried; its 8 is Shad's memory of the hood. The bead cooling: PARKED again at 3 (tries 3, 3, 3, 3; 14ab1d3): the steel now shades the arc's light (the stamped crescents gone, the trail a smooth red fade) and the shot is the real frame's own view (the rod in from the side); blocked by the engine (9f): its pool runs 2 to 4 mm ahead of the arc under the rod at any drag and speed, and a 5/32 rod's coating (5.6 mm) can't fit the V where the lab holds it (a real one rides the bevels, burying the arc), so the camera sits at its limit and the walls and trail read about twice too bright. 9c done; next 9d. `research/parked_rootcause/light_lens_pool.md`, "Step 9c".
         - 9d the arc's column with a hard edge (20 Dec, done): the column drawn from its temperature (Elenbaas and Heller's channel: Ohm's law over it with sourced conductivities and the engine's field, the heat conducted out with hydrogen's sourced conductivity, the plasma's emission along each line of sight): a hard edge about the coated rod's width, moving 0.06 mm a doubling of the light (the old Gaussian 0.18); kept on (`colm=1`). Regraded: the arc and pool PARKED again at 3 (9d tries 3, 3, 3, 2; f116e42): its shot is now the reference's measured view (the rod 60 degrees off its axis, along the groove) and framing (18 mm), which gives the real's one-sided crescent with a crisp edge (0.16 against 0.17); blocked by the walls, lit by an arc that roots high on a bridged pool where the real one is hidden in its keyhole (the `rootdz` probe; the camera's warm white turns our arc-lit walls blue where the real's are red-brown). The lens 3 and the bead cooling 3 (each regraded once, almost identical); light from heat not regraded (its shot doesn't show the column). All four wait on 9f; next 9e. `research/parked_rootcause/light_lens_pool.md`, "Step 9d".
         - 9e the sound's micro-bursts (20 Dec): PARKED at 6 (tries 5, 6, 5, 6). Try 1 found and fixed a 60-a-second tick (the engine stepping the hand and the pool's spreading once a frame) and replaced the smooth hiss with separate micro-bursts ringing the pool's surface; try 3 found every render had clipped. Try 4 measured first: the floor was never louder than the real's; the big pops were dull thumps pointing one way, where a real root's stand out across the whole range either way. Its cause: a 6010's drop leaves by bursting and only the arc's slow change was heard; the gas rushing out is now its own crack (judged 6, every sound measure in range but the gaps' spread). Echoes off the bevel, glove and hood tried and left out. Blocked by the crackle swelling with the coating's gas surges, the engine's drops bursting nearly by the clock (`burstRand`, which moves three engine checks: 9f) and a pop's 2 ms ring (the pool or arc after a big burst). Next: 9f. `research/parked_rootcause/sound.md`, "Step 9e".
         - 9f the engine (20 Dec, done; the root's inside PARKED again at 4, tries 3, 4, 4, 4): the keyhole now travels with the arc in the engine (81a00ac, switches off by default: the jet on the rod's axis, the sheet rule with the pool and the jet's pressures in it, no liquid in the plasma channel, the push down the hole on its walls, Marangoni from the sulphur, a tack to start, the rod riding the bevels), the root fusing both lands with no holes or drips. The inside bead stays 0.2 to 0.8 mm against a real 1 mm: the underside's own surface tension from the pipe's scale (Blecher 2015) and a hotter root lift it only so far before icicles; the missing piece is the metal driven through the keyhole onto the underside behind it. The look: the scorch fading softly, the bead smoothed along its length, a satin skin (lab switches `bsm`, `bsoft`, `brough`). `research/parked_rootcause/finished_root.md` "Step 9's regrade"; `research/weldphys_design.md` "9f". `burstRand` still waits (it moves three engine checks).
         - 9g the bottom of the pipe (20 Dec, done; PARKED at 4, tries 3, 3, 3, 4; e2adbc3): the coating's fire at 6 o'clock as two torn lobes along the groove (a ceiling jet; `play/hood.js` `M.lobe`), blue arc-lit fume close to the arc, the arc never a speck, the smoke veil mostly gone. Found: the glove can never show on an upright phone (the view 7 cm across), and the game's bottom view is the real hood view turned 90 degrees, so the lobes stand up and read as a candle; Shad asked (keep the layout, turn the view, or pull back). Griff's body waits on his kneel-or-lie answer. `research/parked_rootcause/game_bottom.md`, "Step 9g". Step 9 is done; next: step 8's jobs 3 (arc blow) and 4 (the tie-ins) and the full root's clip.
         - The usual rules hold: one window, every heavy step through the shared heat and memory lock, the weekly usage wind-down at about 90%, every picture to Shad's phone and the review page.
    - **Three fixes for the parked light from heat (judged 6, Shad 6 to 7.5), done in their modules:** (a) M2: the coating cup and the bevel walls hide most of the arc, so the white is a thin crescent, not a splash; (b) M5: a real puddle reads mostly by reflecting the arc, brightest under it and fading smoothly, no bright rim (with Shad's "lock it in" and "more of the liquidness"); (c) M7: smoke glows orange only where the arc lights it (the grey haze beside the rod goes).
    - Grading as always (before, after, real through-the-lens 6010 at the same shade and a similar angle; 8 passes; park after 4; Shad's grade beats the judge's both ways), with the doc's two cautions: a camera sees about 1,000 to 1 and the eye about a million to 1, so grade shape and behaviour against video and brightness against Shad's memory of the hood; and behaviour counts as much as the still (change one input and it moves as a real arc does).
  - Then speed, part 2 (the heat's conduction, 3.8 ms at Medium; the engine in its own thread beside the drawing; High and Ultra on the graphics card), then Stage D (into the game).
- Levels: the physics is the same on every level. Apprentice gets helpers (Griff feeds and holds the angle, hints, a shorter rod), never different metal.
- Grading as always: before, after and real footage side by side, judged strictly; 8 passes; park after 4 tries under 8, flag it and send it to Shad. The view through the lens is graded first.

**Job 4: real grinders and discs (Shad, 19 Dec).** Placed right after the arc and puddle, before the slag; the wire wheel's work on slag gets checked again once the slag job has made the slag itself real.
- Why it matters on the way to Steam: grinding, cutting and wire-wheeling are half a helper's day and the whole of the helper's role, and they're in the store page's pictures and clips. A grinder that doesn't look or sound like it's biting the steel breaks the real-pipeline feel the game is sold on.
- What's wrong now: the grinders don't look like real angle grinders; the buffing wheels don't look like real wire wheels; and they don't look like they're really grinding or taking slag off.
- The three a welder carries: one with a zip-cut disc, one with a grinding disc, one with a wire buffing wheel (knotted wire wheel).
- Study real angle grinders from the big makers (photos and footage), but the game's stay unbranded: no real names or logos, the house rule.
- Get right how each looks:
  - off;
  - powering up;
  - running at speed: the disc's blur, the wire wheel's look, the sparks.
- Get right how each works on the steel:
  - the wire wheel taking slag off;
  - the grinding disc taking metal off;
  - the zip-cut disc cutting.
- Grading, aggressive: before, after and real photos or footage side by side for each grinder, reworked until each reaches 8; park after 4 tries under 8, flag it and send it to Shad.

**Done when:** before and after pictures of each, the checks pass (`check_controls`, `check_feel`, `check_ownrods`, `check_gamepad`, `check_version7`), committed, and Shad's next playtest rates Stage 1 8 or more (don't wait for it to start Chapter 2).

## Chapter 2: real weld physics (PLAN Stage 2)

**Goal:** a live puddle model where every result comes from a real cause: heat in and out, gravity by position, the keyhole, and defects from how you ran it (never from dice).

**Work:** new `play/puddle.js` feeding `runrod.js`, `beadlog.js`, `hood.js` and `arcsound.js`; keep the names other files read (`RR.k`, `RR.kh`, `RR.sag`); root first.

**Done when:** each defect in the PLAN table can be made on purpose and shows on the film; the checks pass (`check_runrod`, `check_ownrods`, `check_version7`); committed.

## Chapter 3: the root looks and sounds like 6010 (PLAN Stage 3)

**Goal:** the droplet on the rod tip, the puddle, sparks, flame, smoke and bead look like the real footage, and the arc sounds like bacon down a paper towel tube.

**Done when:** still pictures beside real footage judged closer; for sound, three unlabelled clips for Shad to pick from (the one place he has to choose, since Claude can't hear); committed. This is the big rating stop in PLAN: Shad plays the root.

## Chapter 4: hot pass, fill and cap (PLAN Stage 4)

**Goal:** each pass has its own hand motion, puddle, sound, rod angle and body position: the hot pass whips and pauses, the fill wets the walls, the cap ripples evenly.

**Done when:** before and after clips per pass judged better, `check_runrod --pass=hot|fill|cap` passes, committed.

## Chapter 5: bodies, gear and rods (PLAN Stage 5)

**Goal:** Griff and the helper move like real pipeliners: hands locked to their tools, feet planted, real collision, knee pads and a leather sleeve, stances fixed from reference.

**Done when:** `check_pose`, `check_arms` and `check_anatomy` pass, and pictures from three sides at 12, 3 and 6 are judged right; committed.

## Chapter 6: the grind and the wire brush (PLAN Stage 6)

**Goal:** grinding and brushing look and feel real, the helper does them by default, and the five-minute hot pass clock really cools the pipe.

**Done when:** pictures and clips judged better; the grind is winnable in about three minutes; checks pass; committed.

## Chapter 7: the tools (PLAN Stage 7)

**Goal:** the grinder, the wire wheel, the cup brush and the flap disc look like the real ones, full detail on PC and lighter on phones.

**Done when:** stills beside product photos judged closer; committed.

## Chapter 8: calling your amps (PLAN Stage 8)

**Goal:** the helper has his own name and lines; before the root you settle "what do you want, fives?"; calls add up; the helper repeats and turns.

**Done when:** a check plays recorded calls over the arc sound and the amps land right; committed.

## Chapter 9: the X-ray, and fixing it (PLAN Stage 9)

**Goal:** the film reads the new physics, and every flaw says where and why. The inspector marks the pipe, and you grind out and reweld, or cut out and start again.

**Done when:** a weld with planted flaws shows each one on the film at the right spot with the right reason; repairs and cut-outs play through; committed.

## Chapter 10: menus, HUD and polish (PLAN Stage 10)

**Goal:** it feels like a paid game: Continue and saving, tabbed settings, a proper loading screen, every menu on a controller, readable text, a real ending screen, and accessibility settings (subtitle size, colour-blind safe zones, less flashing).

**Done when:** every row in the PLAN Stage 10 table is done, with a before and after picture; committed.

## Chapter 11: one last look-over (PLAN Stage 11)

**Goal:** every rod, tool, hand and body in every job, from three sides, at 12, 3 and 6: joints bend the right way, hands wrap handles, feet touch the ground, nothing passes through anything.

**Done when:** the picture sheet is clean and anything found is fixed and committed.

## Chapter 12: more welding (PLAN "Later, after 5G downhill is great")

**Goal:** upright pipe (2G) and 45 degrees (6G); uphill with 7018; a second welder on the far side with bigger pipe; lying on your back for low pipe; the Crew day jobs brought up to the new standard.

**Done when:** each one plays start to finish, with pictures and checks; committed.

## Chapter 12b: left-handed or right-handed welder (Shad, 19 Dec: a later idea, after voice, rod angles and slag; needed before Steam)

**Goal:** a Settings choice, Left-handed or Right-handed, that mirrors the whole job for a left-handed welder.

**Work:**
- Mirror the grinder stand and the remote (which side of the joint they sit on), and which side of the pipe you start and cross on.
- Mirror the welding position and body: the stinger in the left hand, the free hand, the stances and the side changes.
- Mirror the layout: the remote, the angle pad and the buttons swap sides on the phone and PC, and the rod leans to the other side of the picture.
- Flip the view: the rolling and kneeling hood views, the thumb's line and the tip-above-thumb gap, so it feels the same from the other side.

**Done when:** a left-handed run plays start to finish with everything on the other side, judged against pictures of a real left-handed pipe welder; check_feel, check_ownrods and check_pose pass both ways; committed.

## Chapter 13: career mode, the pipeline welder's life (PLAN "Later phase A")

**Goal:** you get your ticket, get hired onto a spread and work up the line. You earn money, your truck earns a rig rate, and you upgrade it piece by piece.

**Work:**
- A day on a spread: a dark early start, the drive out, the tailgate safety meeting, the lineup, lunch in the truck, X-rays back the next morning, weather days at 40 below, moving camp.
- Money: clean X-rays pay; repairs, cut-outs, fuel and truck repairs cost you.
- Your welding truck: you start with a used one-ton, a small engine-drive welder on a flat deck and a couple of boxes. Upgrades show on the truck: a bigger, smoother welder; a welding bed with side boxes and a headache rack; lead reels; a rod oven; bottle racks; a grinder rack; work lights; a heater.
- Gear changes how the work feels and never welds for you.
- Start from what worked in the first game's career mode (`NOTES.md`, "Round 2").
- **How the trucks get built:** in code, off photos of real welding rigs, the way Griff's red one-ton is built today (`parts/truck.js`). Slices across the real truck at measured spots are joined smoothly into panels; the wheels are spun from one profile like a lathe part; dirt, road salt and snow are painted on where they really build up. Every truck is a kit of pieces on one frame (cab and chassis, deck, welder, boxes, racks, reels, lights), so an upgrade swaps or adds one piece. A piece that needs more detail than code can give gets modelled once in Blender (free) and loaded as a small file. No badges or brand names.

**Done when:** a new player can be hired, work a week, get paid, buy an upgrade and see it on the truck; each truck piece has a picture beside a real photo; saving works; committed.

## Chapter 14: music and voices

**Goal:** music on the title and menus only (none while welding), a truck radio, and the crew's lines recorded by real people, with swearing on by default and a clean setting.

**Work:** a credits and licence list for every sound, texture, font and song (`CREDITS.md`). Real voices need Shad to pick and agree with the people, so ask him before recording or using anyone's voice or name.

**Done when:** every line has a voice or a deliberate text-only choice, licences are written down, and Shad has heard and okayed it; committed.

## Chapter 15: graphics polish and speed

**Goal:** the whole game holds up at its best on a PC and runs smoothly on a mid phone: lighting, snow, pipe, crew and trucks all at the quality of the weld.

**Done when:** a picture of every scene beside the before, judged better; frame rate measured on Shad's phone (`tests/serve_phone.py` logs it) and on the PC; committed.

## Chapter 16: the Windows app

**Goal:** a real Windows app, not a browser tab. It plays with no internet, saves properly, and works with mouse and keyboard, a controller and the Steam Deck.

**Work:**
- Wrap the game in a desktop shell. Electron is the safe pick: it has a tested Steamworks hookup. Tauri is smaller. Decide when we get here.
- Bundle every file inside the app: Three.js (today it comes off the internet), fonts, textures, sounds. Nothing downloads at play time.
- Saves and settings go in the player's own folder. Window size and full screen go in settings. Every screen works on a controller (Chapter 10).
- The Steamworks hookup: the overlay, achievements and cloud saves.
- Measure the lowest PC it runs well on, and write the system requirements from those measurements.
- Steam Deck: test it through Proton.

**Done when:**
- a clean Windows PC with no internet plays it from start to a career week, on keyboard and mouse and on a controller;
- it runs on a Steam Deck;
- the system requirements are written from real measurements;
- committed.

## Chapter 17: ready to sell on Steam (the end of the story)

**Goal:** the game (Welder's Helper or its final name) is for sale on Steam. Every step that's public or costs money waits for Shad's yes.

**Work, in order:**
1. **The name.** Shad decides. Check that nobody else already sells a game by that name.
2. **Permissions.**
   - A written okay to use the Top Gunn Welding name and logo, or take them out.
   - A written okay from Griff and Dylan to use their names, or rename them.
   - Every sound, texture, font, song and model cleared for a paid game, listed in `CREDITS.md`.
3. **Steamworks account** (Shad's):
   - Shad signs up as a Steam partner and fills in his own identity, tax and bank details.
   - **The $100 USD Steam Direct fee** for the game: ask Shad first. Valve pays it back once the game earns $1,000; check the current terms.
   - Valve's waiting times, to check on the current Steamworks pages when we get here: a new account waits a while before its first release, the store page has to be up as "Coming Soon" for a couple of weeks before launch, and the store page and the build each get a review of a few days.
4. **The store page:**
   - the short description, the full "About" (real pipeline welding is the pitch), tags, languages, and the system requirements from Chapter 16;
   - content descriptors: frequent strong language, on by default with a clean setting;
   - the age rating questionnaire.
5. **AI disclosure.** Steam's content survey asks how AI was used to make the game. Answer it honestly:
   - the game's code was written with Claude, an AI;
   - list any art, text or sound that was AI-made;
   - nothing is generated by AI while you play.
   Check Valve's wording at the time. Shad reads it before it goes in.
6. **Pictures for the store:**
   - the capsule images in every size Valve asks for (header, small, main, vertical, the library images, logo, icon), all made from the game's own scenes;
   - at least five screenshots at 1920 x 1080 from the real game;
   - nothing from other games.
7. **The trailer.** 30 to 90 seconds of real play: the arc through the hood, the lineup, the X-ray, the truck. Shad's yes before it goes up.
8. **The price.** Compare similar sims and suggest a price range to Shad; he picks it, and any launch discount. Valve's regional prices are a starting point.
9. **The build on Steam:**
   - upload the Windows app (Chapter 16) through Steam's upload tool;
   - set the launch options;
   - test on a clean PC;
   - open a beta branch for a few testers.
10. **Wishlists.** The "Coming Soon" page goes up as early as Shad wants, with short posts as the work goes on. A demo for Steam Next Fest is optional, Shad's call.
11. **Launch.** Set the date with Shad, press release with his yes, and watch the first reviews and crash reports.

**Done when:** the game is live on Steam and can be bought. Shad said yes to the name, every permission, the fee, the store page, the AI disclosure, the trailer, the price and the launch date.
