# Build brief: the real pipeline weld (Shad, 15 Dec 2026)

## The goal
Welder's Helper is a phone game about a winter pipeline crew. Rebuild its welding so that running a joint feels like really welding pipe, on the pipeline, on the 12 inch pipe already in the game. A working pipeline welder should watch it and recognise every step, every hand movement and every sound, and someone who has never welded should come away having learned how a joint goes in.

Shad's words: "It doesn't really feel like that... a real welding simulator where you're actually feeling like you're welding, you're learning and you're grinding out the slag... so a welder would watch it and see all the attention to detail." And: "I don't want it to be a welding test."

All four of these are wrong today, and he picked all four: the arc and puddle look fake, the hands and rod look wrong, there's nothing to do or learn, and the joint itself doesn't look like a real pipe joint.

## Start in plan mode
Change nothing until Shad accepts the plan. Before you write it:
1. Run ListAgents. If another session is working on Welder's Helper, stop and tell Shad.
2. Read `RESUME_HERE.md` (top entries, "Before touching anything", "How Shad wants to work", "Testing").
3. Read `research/real_weld_technique.md`. It's the video study of how each pass is run and what it looks like. Open `research/yt/real_weld/real.jpg` (real welding) beside `game.png` (the game now). The full talk from each video is in the .txt files there.
4. Read `reports/Pipeline girth weld step by step.md`, steps 10 to 19, and `research/welding_ref.md` for amps, times, sparks and sounds. Lines tagged [Guess] are not facts.
5. Read the welding code in `concepts/site/play/`: `weld.js`, `runrod.js`, `hotpass.js`, `fillcap.js`, `rootgrind.js`, `capjobs.js`, `weldcard.js`.
6. Look at more real footage where the notes are thin. `yt-dlp` and `ffmpeg` are installed: pull captions, then frames close together in time, because whip and weave only show up across several frames. Still missing: a real 5G cap going round the bottom, power brushing between passes, and Canadian winter footage. Say what you saw in frames and what you only read.

Then give Shad the plan in plain English: what he'll see and do in each pass, the build order, and what could go wrong. If a decision is really his, ask one multiple-choice question at a time, with an everyday comparison for each option. The answers below are settled, so don't ask them again.

## What Shad decided
- **Who you are:** Griff's helper, learning to weld. Griff hands you the stinger on a real joint, stays beside you, gives tips and runs the amps remote. You do all of it yourself: weld both sides, grind, brush. This replaces the choice between welder and helper for the weld itself.
- **Teaching:** before each pass Griff runs a few inches and says what to watch for, then you take over. It can be skipped.
- **Hood down:** you look through the welder's own lens, from inside the hood (Shad: "have the view be through a welder's lens when he puts his hood down"). You see the hood nod down over your eyes and the daylight cut out. Before the arc lights you see almost nothing, which is why you line the rod up first. Strike, and the arc lights up the puddle, the rod tip and a few centimetres of bevel. Break the arc and it goes black except the bead fading from red. Flip the hood up and the daylight and the finished bead come back. Dark like a real lens, only slightly brighter so the bevel edges near the arc can be made out on a phone. The inside of the hood frames the view, but the weld stays big enough to work on with the phone upright. This is the main welding view, and Griff's demo is seen through it too. `weld.js` already has a hood view (`G.lens`) to start from.
- **Hood up:** the world stays in the comic style. The joint gets real metal: black glassy slag, silver bevels, blue and brown heat marks, tight ripples.
- **Rod motion:** your thumb makes the real move of each pass. One thumb, no second control.
- **Feedback:** Apprentice has the heat bar and short tips ("keyhole's opening, speed up"). Journeyman has no bar: you read the keyhole, the puddle and the sound.
- **Rod time:** 25 to 30 seconds a rod (now 15, real is about 60).
- **Blowing out:** the keyhole visibly and audibly grows first and you get a moment to save it. Miss it, it blows through, and you grind it out and reweld it.
- **Cleaning:** you do all of it, every pass. Slag you miss is really buried in the weld.
- **Restarts:** the full restart. Jab to leave a keyhole, dump the stub, new rod, feather the stop on the root, strike about an inch back on the bead, warm it, drop into the keyhole. Rushing gives a cold tie-in.
- **Amps:** set at the truck before each pass, then tap Up 5 or Down 5 while welding and Griff turns the remote.
- **Round the pipe:** the top, the side (about 2 to 4 o'clock, where it runs away from you) and the bottom (where it drips) each behave differently, and your body moves from standing over it to down under it.
- **Sound:** it follows your weld live: crackle, keyhole, arc length, cold splutter, the fire inside the pipe. The grinder bogs when pushed.
- **Judging:** Griff looks over the cap, then an X-ray film shows your own mistakes at the clock positions where you made them.
- **Getting there:** a "Weld now" button on the title goes straight to the fitted, preheated joint. The whole day stays playable.
- **B test booth:** take it out of the game. It was never published. First keep anything the pipeline weld can use, such as the chip and brush work in `btchip.js`. Its hooks run through `weld.js`, `runrod.js`, `fillcap.js`, `scene.js`, `play.html` and `tests/check_runrod.py`, so the pipeline tests have to pass the same before and after.

## The joint, in order
Root, grind the root, hot pass, brush, fill, brush, cap, final buff. The wall is 1/4 inch, so one fill is right. The hot pass has to start within 5 minutes of the root.

| Step | What your hand does | What goes wrong |
|---|---|---|
| Root | Steady drag, rod jammed in the gap and pointed at the pipe's centre, arc buried so the fire is inside | Keyhole grows and blows out, closes up and goes cold, or the puddle climbs one bevel |
| Grind the root | Take down the hump at each start, open the two slag lines (wagon tracks) | Too little leaves slag, too much goes thin and the hot pass falls through |
| Hot pass | Quick whip ahead, back into the puddle, pause; one ripple each time; burn out both toes | Long whip blows through, missing the puddle traps slag |
| Fill | Small horseshoes wall to wall, finish a hair below the surface | Cold lap at the wall, low spots, bevel edges lost |
| Cap | Edge to edge, staying in the puddle, whip out and back at the bottom | Undercut, dropped puddle, too tall, a drip at 6 o'clock |

Between passes the slag comes off with the power brush and the 12 o'clock start gets ground down.

Sources disagree on hot pass amps: Lincoln's guide says 160 to 200, and the welders in the videos run 130 to 135 on a 5/32 rod and say "turn it down and slow down". The game uses 180. Put your pick and the reason in the plan.

## Build order
Root first, alone: the hood view, the arc, the puddle and keyhole, the rod burning down, the hands, Griff's demo, restarts, live amps, saving a blow-out, the bead it leaves, and the sound. Give Shad a link to play it on his iPhone over home Wi-Fi, then stop and wait for his rating. He wants 8 out of 10 or better. Once he's happy, carry on with the grind, hot pass, fill, cap, the X-ray film and Weld now. Where the booth removal fits is up to you.

## Limits
- It has to run smoothly on an iPhone held upright. That's how Shad plays. Measure the frame rate while welding, before and after.
- Never weld a bad gap: 1/16 to 3/32 inch at every strike. Shad has corrected this once already.
- Griff and Dylan are real people who agreed to be in the game: work jokes only. No real brand names or logos in the game.
- Don't copy video footage, pictures or sound into the game. They're for reference. Sounds need a licence that allows it, listed in `CREDITS.txt`.
- Save with local commits. Don't push or publish until Shad says so.
- This laptop is short on memory. Check free memory before long browser tests.
- Keep messages to Shad short and in plain English.

## Done means
- For each pass, real frames and the game's own frames side by side, and you've looked at them and fixed what doesn't match.
- The pass has been played with real touches at iPhone size, not only by the test bot: a good run, a slow one, a fast one, a saved keyhole and a blow-out. Each one leaves the weld a welder would expect.
- The existing full-game tests still pass.
- `RESUME_HERE.md` says where things stand. Include `research/real_weld_technique.md` and this file in your first commit.
- Shad has played it and rated it. If the real Griff can play it too, his corrections beat every source here.
