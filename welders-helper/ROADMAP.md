# Welder's Helper: the roadmap, from tonight to a finished Steam game

The whole story in chapters. `RESUME_HERE.md` says which chapter is current and exactly where it stopped. `PLAN.md` has the detail behind each stage and all of Shad's answers. This file is the order and the finish line.

## How every session works (Shad, 18 Dec 2026, night)

1. Read `RESUME_HERE.md` (the top section first), then this whole file, then the current chapter's stage in `PLAN.md`.
2. Say in a few plain lines where things stand, then carry on without waiting.
3. Work the current chapter one fix at a time. For each fix:
   - take a "before" picture of the thing, the same shot every time;
   - make the change;
   - take the "after" picture from the same spot and put the two side by side;
   - look at them yourself. If the after is a clear improvement, treat it as fixed and keep going. Don't wait for Shad's yes. He'll say later if it isn't really fixed, and his word goes to the top of the list;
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
7. Mind the laptop's heat (it hit about 90 C on 18 Dec). One picture or test run at a time, small windows (960 x 540 is plenty for a look), and never two game tests at once. For pictures, use the graphics card (`tests/still.py`, which uses `--use-angle=d3d11`) rather than the slow software drawing most checks use. Check free memory before long runs.
8. Before a long chat runs out of room, update `RESUME_HERE.md` so the next session can pick up mid-step.

Standing rules (all in `PLAN.md` and `CLAUDE.md`): plain English with Shad, never push this branch to `origin`, the free web game stays frozen, no real brand names or logos in the game, Griff and Dylan are real people (work gags only), leave the Dirt Sandbox alone.

---

## Chapter 0: tonight's playtest fixes (18 Dec, night): CURRENT

**Goal:** everything Shad hit on his 18 Dec night playtest is fixed and looks right in pictures.

**Work, in this order:**
1. **Straight rods.** No bends anywhere; the rod goes in the stinger straight (`play/weld.js` `rodBend` returns 0, stance `bend:0`). PLAN Stage 5f already called for this.
2. **The bottom of the pipe (6 o'clock).** The view was a camera under the pipe staring straight up, with the rod pointing at your eye, so the angle couldn't be read and the angle pad went haywire. Now any rod that runs into the bottom gets a kneeling welder's view: head low beside the pipe on his own side, a little along it, looking up and in, held still for the rod (`play/weld.js` `rodView`, `G.roll.fixed`). Then make Griff's body match from outside: kneeling with his head ducked under the pipe, stinger straight under the joint (PLAN 5e).
3. **Spoken heat calls.** "Up", "down", "up five", "down five" do nothing today, because the word listener was never put in the game (it waited on the iPhone test page). Build it: a small private word listener in the page that knows up, down and the numbers (the TensorFlow.js speech-commands model knows exactly those words), mic only while the arc is on, nothing leaves the device. Feed `play/voice.js` (words to amps, using the agreed step of 2, 5 or 10) into the same call queue as the buttons (`CALL` in `play/runrod.js`), so the helper repeats it and turns it. One card asks for the mic before your first weld (answer 56). If the mic is refused or the model won't load: the buttons, and one quiet line from the helper.
4. **Rods in a rod pail.** Today the rods sit in a little steel tube on top of the pipe (`kit()` CAN in `play/weld.js`, `placeCan`), and the helper walks round carrying it at his side (`play/weld.js` near line 650). Make it a pail on the snow by the joint with the rods standing butt up, the way most welders keep them. The helper carries the pail by its handle when he changes sides. The same pail replaces the standing `rodcan` tube in `parts/hoarding.js`.
5. **Crossing the pipe on the grinder side.** When the welder goes over the pipe to do the other half, he goes over on the grinder side of the joint (the grinder rack is on the pipe at `STAND.ZS`, +1.08 along it). Today he crosses a metre out on whichever end he's standing (`switchFrame`, `G.gz` in `play/weld.js`). The helper's crossing (`play/crewhand.js` `ZC`) follows the same rule. Don't climb through the rack itself.
6. **Floating arms while grinding.** Not fixed yet (no record of it anywhere). Find it in pictures: the helper grinding the root and brushing (`play/rootgrind.js`, `play/capjobs.js` `carry`), and your own arms when you grind. The hands have to sit on the grinder's grips and the arms reach them.
7. **Buffing slag out of the weld looks fake.** The wire wheel on the hot pass and between fill and cap (`play/rootgrind.js` brush mode, `play/capjobs.js`). Study real footage of a wire wheel on pipeline slag first: dark glassy slag that cracks and flicks off in chips and flakes, bright steel and fine brush marks underneath, a spray of fine sparks and dust, the wheel's knots a blur. Then rebuild it to match.

**Done when:** each of the seven has a before and after picture judged better, the checks pass (`tests/check_pose.py --photos` for the welder's body, `tests/check_ownrods.py` and `tests/check_controls.py` for the controls at the bottom, `tests/check_runrod.py`, a new check for the voice words, `tests/check_feel.py`), all committed with hashes in `RESUME_HERE.md`, and the pairs are on the before and after page. Then a short note for Shad to play it (`python -I tests/serve_phone.py` serves it to his PC and phone on home Wi-Fi).

## Chapter 1: finish Stage 1, see it and control it

**Goal:** the controls are easy on phone and PC, and Stage 1 reaches Shad's 8 (he rated it 7 on 18 Dec).

**Work:**
- His four picks from the 7: the phone screen is crowded at the bottom while welding; the green fan is too loud; striking and the rod change feel fiddly; there's no way to lean in on a phone.
- PLAN Part C: steering the rod by tilting the phone (`play/rodtilt.js`), the one permission card for mic and tilt, settings for both, fallbacks. Tilt waits on Shad's result from the phone test page (albertancoder.github.io/welders-helper/phonetest/). If it hasn't come, skip tilt, do the rest, and remind him once.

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

**Goal:** upright pipe (2G) and 45 degrees (6G); uphill with 7018; a left-handed switch (needed before Steam); a second welder on the far side with bigger pipe; lying on your back for low pipe; the Crew day jobs brought up to the new standard.

**Done when:** each one plays start to finish, with pictures and checks; committed.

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

## Chapter 16: the Windows build

**Goal:** a real Windows app (not a browser tab): a window or full screen, saves in the right place, controller and Steam Deck friendly.

**Work:** wrap the game in a desktop shell (Electron or Tauri, picked then), local saves, settings for window size and full screen, controller everywhere.

**Done when:** a fresh Windows PC installs and plays it from start to a career week with no browser, keyboard and mouse or controller; committed.

## Chapter 17: the Steam page and launch (PLAN "Later phase B")

**Goal:** Welder's Helper (or its final name) is for sale on Steam.

**Work:**
- Shad decides the game's name.
- A written okay for the Top Gunn Welding name and logo, or take them out.
- Every licence checked for a paid game.
- Steamworks (the fee and the tax forms are Shad's), the store page with screenshots and a trailer, achievements, cloud saves, Steam Deck check, a beta for testers, then launch.

**Done when:** it's live on Steam with Shad's yes at every public step.
