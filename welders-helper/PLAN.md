# Welder's Helper: make it weld like the real thing (playtest of 17 Dec 2026)

Repo `C:\Users\SHADHUNTER\AlbertanCoder\welders-helper`, game code in `concepts/site/`. Status file: `RESUME_HERE.md`.

**Status: Shad approved this on 17 Dec, then added three notes the same evening (references, the pipeline lineup, the era). This version has them and is waiting on his approval.** Nothing in the game has changed.

## Context

Shad playtested the root pass and the grind and sent a list of problems, then raised the target: real physics, all four passes studied against real videos, real sound, bodies that move like people, and a paid Steam release first. The goal is that a working welder sits down, gets it right away and sees nothing wrong.

## Where it stands now

Shad says about 7 out of 10. My score is **5 to 6**, going by still pictures and the code. I can't hear it or feel it in the hand, so his number counts for those.

| Part | Score | Why |
|---|---|---|
| Weld view | 6 | Good dark lens and glow. But the puddle is a flat white patch with no detail, the fire is big and blurry, and the rod covers the keyhole |
| Weld physics | 5 | Heat is mostly one number (amps against speed). Sagging and dripping are timers, not metal with weight |
| Difference between passes | 4 | The puddle, rod and fire look nearly the same on all four. The hot pass is a straight drag, and a real one is a whip and pause |
| Sound | ? | Built from measured videos, but the pipe echo is tuned for 12-inch pipe and this one is 8 |
| Grinding | 3 | Flies round the pipe, wheel stuck to one spot on screen |
| Menus and polish | 4 | Clean and readable, but it's a phone web page: a logo, three stacked buttons over a blurred view, one long settings list |
| Bodies, rods, tools | 4 | Kinked rods, odd stances, simple grinder, undersized wire wheel |

## What was found

| Problem | Cause |
|---|---|
| Keyhole can't be seen | The rod covers 91% of the hole near 12, 46% at 3, 87% at 4:30, 60% near 6. Fire is drawn over it too |
| Rod angle at 6 is confusing | The drawn rod depends on the camera and how much rod is left. Near 12 it's drawn at 66° when the judge has 12°. Near 6 it's drawn 8° the wrong way |
| Tilt pad feels backwards | Slide left and the rod on screen swings right. On Apprentice the pad is hidden |
| Grind flies round the pipe | No stop at 6 or 12. A lap took 9 s, and the body moved 90 cm in one frame |
| Grinder doesn't follow the finger | The wheel is pinned on screen and the world turns. The finger was 122 px away on average |
| View black near 8 | The camera is inside the helper, who is left standing there. At 6 it's also 12 cm below the ground |
| Rods bent halfway | Every rod below 3 o'clock gets a sharp kink 10 cm from the tip (23° to 77°). It slides up the rod as it burns, then pops straight |
| Wire wheel too small | It was drawn at 4 inches, then shrunk with the grinder to about 2.7. The guard is 5 inches across |
| A failed weld can't be fixed | The X-ray says Repair or Cut out, but the only button is Play again. Undercut is mentioned in the results but never counts and isn't on the film |
| Hot pass clock is just a timer | At five minutes one crack is added, always at 6 o'clock. At 4:59 nothing happens |
| People walk through things | Only the player is stopped by solid things, from a short list. The grinder stand isn't on it |
| Grinder looks dated | One flat body colour, few details, made to be small on a phone |
| Weld view isn't clean | The lens blurs everything away from the rod tip, and adds dust spots, scratches and a ghost of the arc |

## Shad's decisions

- **Pipe first everywhere.** All-position stick welding on pipe. Pipe is the benchmark. All-position CWB plate is a good reference for sound, look and gravity on the puddle.
- **Who's who:** you're the welder. Griff is the old hand who teaches you and watches over your shoulder. Your helper is a separate person with his own name, who grinds and turns your amps.
- **Keyhole:** lean the rod to the side and thin the fire in front. The rod stays solid.
- **Angle:** the drawn rod matches the judged angle. On Apprentice, Griff has it first, with the pad visible and a green zone. Tap to take over.
- **Droplet:** the tiny molten bead on the end of the rod, real size and speed, a touch clearer than real life.
- **Grind:** one side to a bit past halfway, step around, then the other side. The step around plays, with a tap to skip. Grinding a side in one go stays.
- **Rods:** straight. A bend only near the tip, and only in a really tight spot.
- **Bodies:** stance is the worst of it. Nothing anatomically wrong anywhere.
- **Body setup:** joints bend only the way real ones do, hands lock to the tool, real collision with the pipe, the stand and each other.
- **Gear:** knee pads, and a leather arm guard for leaning on the hot pipe.
- **Before and after:** at every milestone, same shot, same angle, side by side.
- **Tools:** a detailed grinder with a made-up brand, Rigwolf. The wire wheel fits it and fills most of the guard.
- **Amps:** agree on a step size with your helper before the root, then call up or down, out loud or with a button.
- **Amps are a guide, not a limit.** You can choose to run hot. It might fail you, or you might pull it off.
- **Mic:** listens whenever the arc's on, once you've turned it on in settings.
- **UI:** menus, HUD, title, settings and transitions should feel like a Steam game people would pay for. Menus live on the jobsite: a real scene behind the title, a clipboard for settings, a weld log for history.
- **Defects:** porosity, undercut and cold lap come from how you ran it. The X-ray shows where and why, then you redo it: one or two spots get ground out and rewelded, three or more or any crack and the whole joint is cut out.
- **Hot pass clock:** it goes in right after the root, before it cools and cracks. The grind is a race, and being late costs you.
- **Career mode:** later, after the core welding and helper fixes.
- **Era:** current, 2026. Kept simple.
- **The lineup:** like a real pipeline spread, with bead hands on the root, a hot pass welder, and fill and cap welders behind. For now you weld all four passes on your own joint while the lineup works around you. In career mode you get hired onto the line and work your way up.
- **X-ray cross-section at the end stays.**
- **Steam first, mobile maybe.** On PC: mouse moves the rod, left hand on the keyboard tilts and pushes (W and S, Shift, Ctrl).

## Order of work

**The order from 18 Dec night on is `ROADMAP.md`:** tonight's playtest fixes first (its Chapter 0), then the stages below as its Chapters 1 to 11, then more welding, career mode, music and voices, graphics polish, the Windows build and Steam. Every session reads RESUME_HERE.md and ROADMAP.md, finishes the current chapter, and moves on by itself (Shad, 18 Dec night).

1. **Set-up, right after approval:** the Desktop shortcut, the plan copied into the project, the private backup, the before shots. No game changes.
2. **Stage 0:** study the real thing.
3. **Stages 1 to 4:** the weld. Root first, then hot pass, fill and cap.
4. **Stages 5 to 7:** bodies, the grind, the tools.
5. **Stages 8 to 11:** amp calls, the X-ray and repairs, menus and polish, the last look-over.
6. **Later:** career mode, then Steam.

Every stage ends with before and after pictures and a stop for Shad's rating. A stage isn't done under an 8.

**Changed 18 Dec night (Shad, answers 52 to 57), after the one rod at 12 o'clock was called good.** Next, in this order:
- **A. Every pass looks real.** The look of the hot pass, fill and cap, done the same way as the root: real beside ours, one change at a time, Shad's rating on each (hot pass, then fill, then cap). This is the look part of Stage 4, moved up. Their physics (whip and pause, weave) stay in Stage 4.
- **B. Voice and tilt test page, alongside A.** `concepts/site/phonetest/` gets the steering tilt and the private word listener, tried on Shad's phone with the arc sound playing. Only that folder goes to the public repo.
- **C. Easier controls in the game.** PC: the mouse wheel sets the rod angle. Phone: turn it like a steering wheel. Both: call your amps out loud, and the helper repeats and turns it. One card before your first weld asks for the mic and tilt. The buttons and the pad are the fallbacks. This moves the voice part of Stage 8 up.
- Then the rest of Stage 1: the green fan behind the rod on screen, cutting the hand wobble, head and hood, striking and rod changes, learning it, and picking the HUD look.

## Stage 0: study the real thing (no game changes)

- Study real videos of each pass: 6010 root first, then hot pass, fill and cap. At least five good ones a pass, downhill on pipe where possible. Start with the 49 already studied in `research/real_weld_study_2.md` and `real_weld_technique.md`.
- For each pass, write down: puddle shape, size and brightness, how fast it freezes, the bead behind it, slag, sparks, flame, smoke, hand motion, rod angle and size, body position, sound, and what changes at 12, 3 and 6.
- **Through-the-lens close-ups** (Shad, 17 Dec). Pipe first and mostly. All-position plate helps with the look, the sound and what gravity does to the puddle. Go frame by frame on three things:
  - **The arc:** shape, size, colour from the middle out, how it flickers and wanders, how it changes with a tight or long arc.
  - **The sparks:** how many, how thick, how long they last, which way they go, how they split and die.
  - **The puddle:** its edge, how it ripples and swirls, how slag slides off it, how it freezes into each ripple.
- **The droplet under the rod** (Shad, 17 Dec; he first called it the eye, and it isn't a hole or the keyhole). A small, bright molten droplet, like a little bubble of glass, sitting just under the rod tip between the arc and the puddle. Find it in close-up and slow-motion footage. Write down its size beside the rod, its shape, colour and shine, how long it grows, how it lets go, how many a second, and how that changes with rod, amps, arc length and welding upside down. Shad confirms it from a real close-up frame before it's built. This is what tells a welder the game was made by people who looked.
- Put real frames beside ours in one picture sheet a pass, and list what's missing, worst first. Shad marks what he agrees with.
- The videos are reference only. Nothing from them goes in the game.
- Output: `research/four_passes_study.md`. It sets the targets for every stage after it.

First look at real close-ups beside ours (stills only, so nothing about timing yet, and mostly from plate until the pipe footage is in):

| Detail | Real | Ours now |
|---|---|---|
| Puddle (fill and cap) | Glossy oval behind the rod with a clear edge. White at the arc, going amber, with darker slag swirling on it | Solid white blob, no edge, no surface |
| Flame | A soft orange glow that fades out quickly | A tall orange column, up to half the screen |
| Sparks | A few long, thin, curved orange lines | Short fat blurry ones, or none |
| Steel around it | Lit up close to the arc: spatter dots, grind marks, the last bead's ripples | Nearly all black, with blurry circles floating in it |
| Droplet under the rod | A tiny bright bead hanging off the end of the rod, like a drip on a tap, that grows and drops in (Shad's pick, 17 Dec). It is not the bigger glassy bubble round the tip, which is the puddle and slag and gets drawn too. No clear frame of the bead yet: find slower, closer stick footage | Nothing there |

- **Pipe is the benchmark** (Shad, 17 Dec). The game is all-position stick welding on pipe. Angles, body positions, timing and the final "does it look right" are judged against pipe footage.
- **All-position CWB plate is a good reference for three things:** the sound, the look of the arc and puddle, and how gravity pulls on the puddle when it's flat, horizontal, vertical and overhead. Find some good ones in each position. Note which way each one travels, because uphill and downhill puddles act differently. Label everything learned from plate, then check it against pipe. If the two disagree, pipe wins.
- Pipe references: `r_XEsimCQ-o` (12-inch downhill root), `yPOjDCWl3bY` (a whole pipe joint), `DTU9xBlV27c`, `lKoNtZu-qL8` and `uBBJAus7vvs` (pipe roots), `mWji8Ckwh3A` (rolled pipe, for looks only), `5OHt3FoVXrw`, `_zYZolccmn0` and `jXr_N8T-vGs` (hot pass and cap). Several still need downloading.
- Plate references so far: `Y86yVcAP9fE` (the table above comes mostly from this one, so each row gets checked against pipe before it's used), `hggexjPar1s` (7018), `7RLMw9d0rqE` (6010).
- No published numbers found yet for droplet size or timing on 6010. Measure it frame by frame. Normal video only catches 30 to 60 pictures a second, so fast drops can be missed. Anything that can't be measured gets marked as a guess for Griff.
- YouTube limits how fast videos can be downloaded, so get them one at a time.

Missing already, from the earlier notes and today's pictures:

| Pass | Real | Ours now |
|---|---|---|
| Root | Small white crescent around a buried rod, keyhole leading, most of the fire inside the pipe, bead dull red and gone in a couple of cm | White patch, big orange flame back over the bead, hole hidden |
| Hot pass | Whip and pause, one ripple a stitch, melts out the slag lines on both sides | Same straight drag as the root |
| Fill | Wall to wall, pausing at the edges, kept a hair below the surface | Zigzag works, but the puddle doesn't wet into the walls |
| Cap | Tight even ripples about 1/16 past each edge, a bit cooler | Same puddle and rod as the fill |

## Stage 1: see it and control it (root pass)

**First, a small proof.** One rod at 12 o'clock with the new close camera, the rod leaned off the keyhole, a first version of the puddle, the droplet and the retuned sound. Shad rates that one rod before the rest of the root gets built. If it isn't clearly better than today, the approach changes there, cheaply, and not after weeks of work.

**Keyhole and rod** (`play/hood.js`)
- Build the drawn rod from the pipe, not the camera: straight out of the joint, plus the real drag angle, plus a fixed lean to the right of the screen (start near 28°). Rod length no longer changes it.
- Thin the fire ahead of the rod (`M.blow`) and start it past the hole. Give the hole's front edge a clear rim.

**Camera** (`play/hood.js`, `rodView` in `play/weld.js`)
- Move in closer and make it sharp. Take out the blur, dust, scratches and arc ghost around the weld. Keep the dark lens and a little glow.
- Show real detail up close: bevel grind marks, the edges of the gap, rough flux, the burning cup at the rod tip.
- The thumb and mouse still line up with the rod tip after the zoom.

**Angle** (`play/rodpad.js`)
- The pad's rod points the same way as the one on screen. Slide down to lay it down, up to stand it up, left to push in, right for a long arc.
- Apprentice gets a green zone at `RODPAD.ideal(clock)` plus or minus 6°, on the pad and faintly behind the rod. Journeyman gets no guide.
- **Phone: turn it like a steering wheel** (answer 53). Clockwise lays the rod down, anticlockwise stands it up, and the rod on screen turns the way you turn. About 20° each way covers it all, so the screen never flips. While it's on it owns the angle; the pad still draws the rod and still pushes in and pulls a long arc (`play/rodtilt.js`).
- Cut the random hand wobble so it can't hide the real angle.

**Your head and hood**
- The view follows the puddle, and you can lean in, out or sideways a bit to see past the rod (two keys on PC, shown on screen, or a stick; the wheel now sets the rod angle, answer 54). The rod tip stays under the mouse while you lean.
- You nod your hood down yourself with one quick key or button before you strike. Forget, and you flash yourself and see spots for a few seconds. The nod is already animated for Griff in `play/weld.js`.
- Lens shade 9 to 12 in settings. Lighter shows more pipe and more glare, darker shows the puddle and droplet better.

**Striking and rod changes**
- You strike the arc yourself with a quick scratch or tap. Too slow and it sticks. A strike outside the groove leaves a mark the inspector can find. Apprentice gets help with it.
- Rod change: flick the stub out, hold your hand out, your helper slaps a rod in bare end first, clamp and strike. A few seconds, no menus. A slow change lets the stop go cold.

**Learning it**
- Griff runs a short stretch while you watch through the hood and he says what to look at, then hands you the stinger. One new thing per rod.

**PC controls**
- The rod tip sits at the mouse, with no thumb gap. The mouse wheel tilts (toward you lays it down, about 2° a notch, answer 54), and so do W and S. Shift pushes in, Ctrl pulls a long arc. Controller: one stick for each hand.
- Words on screen match what you're playing with. Lay it out for 1920 x 1080 first, then the phone.

## Stage 2: real weld physics (new `play/puddle.js`, feeding `runrod.js`, `beadlog.js`, `hood.js`, `arcsound.js`)

A live model of the puddle, simple enough to run on a laptop, but with every result coming from a real cause:

- **Heat in:** amps, arc length and travel speed. **Heat out:** into the pipe wall, which warms up as you go and differs by pass. Thin spots and wide gaps overheat faster.
- **Puddle:** a real amount of metal with a width, depth, length and freezing time. 6010 freezes fast, and 8010 is tuned separately.
- **Gravity by position:** flat on top, running ahead of the rod from about 2 to 4, hanging underneath. Surface tension and the push of the arc hold it up until they can't.
- **What comes out of it:** keyhole size, blow-through, sagging, drips, suck-back, undercut, cold lap, trapped slag, gas pockets, a stuck rod.
- **Welder's real problems:** gap that changes round the pipe, slightly misaligned ends, arc blow (the arc wandering), wind, damp rods, a cold start. Off on Apprentice, added one at a time on Journeyman.
- **Weather counts on Journeyman:** wind can blow the gas shield off and cause porosity, and cold cools the pipe faster. Apprentice gets a calm day.
- **Rod time:** about a minute a rod on Journeyman, like real life. About twice as fast on Apprentice.
- **Amps are a guide.** Judge the weld, never the dial. Run hot and move faster with a tight arc, and it can come out good, with less room for error. Today a cold dial sticks the rod no matter what you do, so that changes too. Everyone hears advice, nobody gets failed for a number.
- **Defects come from the run, never from dice:**

| Defect | What causes it | What you see or hear first |
|---|---|---|
| Porosity | Long arc, wind, wet or dirty steel, a damp rod, a cold start | Arc gets loud and harsh, puddle bubbles |
| Undercut | Too hot, too long an arc, or rushing past the edge without a pause | A dark groove left along the edge |
| Cold lap | Too cold, too slow, or metal rolling over an edge that never melted | Puddle sits up on the edge and doesn't soak in |

- Porosity and cold lap already get logged, by simple timers. They move onto the puddle model, with each one saved with its place, size and reason.
- Sparks, slag, drips and dropped stubs all fall, bounce and cool properly.
- Use all-position plate footage to learn how gravity moves the puddle in each position, then tune the model to pipe.
- Numbers come from the study and the welding books notes. Where there's no source, mark it as a guess for Griff to check.

Build it for the root first. Keep the names other files read (`RR.k`, `RR.kh`, `RR.sag`), so the film, the cutaway and the tests keep working.

## Stage 3: make the root look and sound like 6010

**Look** (`play/hood.js`)
- **The droplet** on the rod tip: grows, wobbles, shines like molten glass, then drops into the puddle and sends a small ripple through it. Timed from the Stage 0 footage, and changing with arc length and amps. Real size and speed, with the glare turned down just enough that you catch it if you look (Shad's pick). Never blown up or slowed down.
- Puddle: a small bright crescent with a visible edge, moving metal, and slag sliding to the back. Bright, but not washed out.
- Sparks: many thin fast ones, instead of a few fat blurry ones. Flame: short, quick and torn, mostly going inside the pipe when you're penetrating. Smoke: thin and curling.
- Bead: dull red, darkening within a couple of cm, under thin slag.

**Sound** (`play/arcsound.js`)
- Target: bacon sizzling, heard down a paper towel tube. A crisp crackle on top, with a hollow, metallic ring off the pipe underneath.
- Retune the pipe echo for 8-inch pipe. Its main note should be near 970 Hz, and it's 620 now.
- That tube sound is how you know it's a good root. It's full when you're through, goes flat and loud on your side when you're not, and roars when the hole opens too far.
- Every pass gets its own sound, since there's no hole after the root.
- Measure against the real videos with `tests/arc_texture.py`. I can't hear, so Shad picks from three unlabelled clips.

Stop here. Shad plays the root and rates it. Nothing from Stage 4 on starts under an 8. This is also where we check whether web technology can look good enough, or whether moving to a bigger engine is worth talking about.

## Stage 4: hot pass, fill and cap

- **Hot pass:** whip and pause, as a real hand motion. Melts out the slag lines, can burn through a thin root.
- **Fill:** pause at the walls so it wets in. Leave it just under the surface, and keep the edges for the cap.
- **Cap:** slightly cooler, even ripples, undercut if you rush the edges.
- Each gets its own rod, amps, puddle, flame, sound, rod angle and body position from the study. Griff to check rod sizes for 8-inch.

## Stage 5: bodies, gear and rods (`parts/crew.js`, `play/weld.js`, `play/crewhand.js`, `play/play.js`)

**5a. Reference for every job.** Mostly online pictures and videos (Shad, 17 Dec, evening). Filming is only a last resort, for one or two things that can't be found any other way. Photos or video of welding at 12, 3 and 6, grinding, wire brushing and buffing, for the welder and the helper. Start from `research/pipeline_body_positions.md`, where much of the posture is marked as a guess. Output: one page with our pose beside the real one for each job. Shad marks what's off before any pose changes. Reference only, nothing copied into the game.

**5b. A proper body setup.**
- Build on what's there: `ik2` and `hinges()` already fold elbows and knees one way with a limit, and `gaze()` aims the face. Add limits for wrists, shoulders, hips, ankles, neck and spine, held while he moves and not only in the end pose.
- Hands lock to the tool. The tool leads, the hands stay on its grips, and the arms, shoulders and back follow. If a reach is too far, he moves his feet. His arm never stretches and his hand never slides off.
- Feet stay planted until he takes a real step.

**5c. The movement test.** A plain page with the pipe, the stand and two simple bodies, no game around it. It tries each move and shows the path from the side and above: changing sides (over the pipe where it's low enough, around the end where it's short or too high), kneeling down to weld underneath and getting back up, the two of them trading places, and walking around the stand. Copy real video where it exists, and use the test where it doesn't. Shad watches each move and says yes before it goes in the game.

**5d. Real collision.** Today only the player gets stopped, by a short list of boxes. The crew and the grinder stand need it too.
- Solid: the pipe, the stand, the truck, leads and tools on the ground (step over those), and each other. Hands, hoods and held tools count as well.
- He picks a path around things before he walks. If the stand is where someone needs to work, the helper slides it along the pipe first. Just passing by, they step around it.
- They give each other room, and one waits if the other is in the way.

**5e. Gear.**
- Knee pads on both of them: strapped over the coveralls, black, with a scuffed hard cap. They bend with the knee and touch the ground when he kneels.
- A long leather sleeve on the welder's free arm. That forearm or elbow really rests on the hot pipe and carries weight in the welding poses, at the spots where welders do it. The rod arm stays loose.
- The bottom, from about 4:30 to 6, is welded kneeling with his head ducked under the pipe. Lying on his back waits for lower pipe, later.
- Right-handed for now. Build poses so they can be mirrored, because a left-handed switch comes before release.

**5f. Stances and rods.**
- Fix the stances in `STN` and `rodStance`, and the helper's working spots, from 5a.
- Take out the rod bends (`rodBend`, `placeSting`). The rod clamps at an angle in the jaws, and the body gets down to where it needs to be. If a tight spot ever needs a bend: 2 to 4 cm from the tip, gentle, and it burns away.
- Fix the known flaw where Griff's free hand passes close to his face at one rod change.

## Stage 6: the grind and the wire brush (`play/rootgrind.js`, `play/capjobs.js`)

- **Who does it.** You're the welder, so your helper grinds and brushes by default while you watch, get your next rod ready, or tap to skip ahead. You can take the grinder and do it yourself.
- **Your helper is solid,** and better if you treat him right. Clear calls and a good setup make him quicker. Rushing him causes small slips, like a spot of slag left behind.
- **When you grind, it's through your own eyes:** gloves, grinder and bead up close.
- **The grind can go wrong both ways.** Too deep in one spot thins the root, so the hot pass can burn through there. Too little leaves slag lines that show on the X-ray.
- **Safety, lightly.** The crew shields their eyes and steps back from sparks. Flash your helper with his hood up and he's slower for a minute. No blood, no injury scenes.

- **One side, then step around.** Use the rule the helper already grinds by (`EDGE`, `inHalf`, `halfClean`), then `P.over` and the sequence in `switchFrame`. Tap or click skips it.
- **The grinder follows the finger or mouse,** using the same method as `line()` and `nearest()` in `runrod.js`. The view rolls slowly round like `rodView`.
- **No jumping.** He holds a stance for a stretch of pipe and moves at walking pace.
- **Weight in the hands.** The tilt eases with position, the wheel dips as it bites and slows when you lean on it. Sparks leave the same way in both views.
- **Camera** never under the ground, inside a person or in the pipe (`gcOk`, `blocked` in `weld.js`). The helper moves clear first.
- Wire brushing and buffing get all the same changes, since they share the code. Each uses its own reference from 5a, the locked hands from 5b, the moves from 5c and the collision from 5d.

**The hot pass clock** (`play/rootgrind.js`, `play/hotpass.js`)
- It starts when the root's last rod goes out. The guide is five minutes, from the Lincoln pipeline book. Journeyman gets the real five minutes and real cooling. Apprentice gets more time and louder warnings.
- The pipe really cools, quicker in cold and wind, slower if it was preheated well. The risk climbs as it cools, instead of jumping at 5:00.
- You feel it coming: the glow fades, your helper calls the time, then he starts to worry. One small clock on screen.
- **Late:** the root can crack where it's thinnest or strained the most. You might hear a tick, and it shows on the X-ray as the worst defect there is. A cracked weld gets cut out.
- **A way back:** if it got too cool but hasn't cracked, put the torch on and bring it back up. That costs you time.
- It has to be winnable: a steady grind on both sides, step around included, done in about three minutes.
- While you weld, your helper has the next tool and rods ready. When he does the grinding, he's the one racing, and he's quicker if you set him up well.

## Stage 7: the tools (`parts/tools.js`)

- **Grinder:** built from several reference photos. Two-tone body with rubber grip, panel lines, cast gear head, real vents, paddle switch, guard clamp, side handle, rating plate, worn edges. Brand: Rigwolf, charcoal grey with copper trim and a wolf head badge (Shad's pick). Check that no real tool company uses the name first.
- **Wire wheel:** 4-1/2 inch, twisted knots at real thickness, filling most of the guard. It blurs when spinning. Check the cup brush and flap disc for the same shrinking mistake.
- Keep grip points and mounts where they are, so hands still line up. Full detail on PC, lighter on phones.
- Shad sees stills and says yes before they go in.

## Stage 8: calling your amps (`play/runrod.js`, `play/voice.js`, `play/welder.js`)

- **Sort out the names first.** Today Griff's name is on the helper's lines ("Griff: 170. Dialled, bud."). Those move to the helper, who gets his own name and look. Griff keeps the teaching lines.
- **The talk first.** Before the root, you and your helper settle it: "What do you want, fives?" You pick 2, 5 or 10. It's remembered, and you can change it.
- **Calls add up.** With fives, "down, down, down, down" is down 20. He repeats it back and turns it a moment later. Your helper turns it, not Griff.
- **Out loud or by button.** The word part is done in `voice.js`, but it always counts a plain "down" as 5. It needs to use the agreed step.
- **Hearing you, phone and PC (moved up to C, answers 55 and 56):** a small private word listener inside the game that only knows up, down and numbers, so no voice leaves the device. It works in every browser and with no signal. One card before your first weld asks for the mic (and, on phones, tilt). One tap allows it, Skip keeps the buttons, and it can be changed in settings. It listens only while the arc's on. A call needs a clear up or down, so talk in the room rarely sets it off. Echo cancellation takes out the game's own arc sound, and headphones are suggested.
- It has to hear Shad over the arc on his phone (the test page, B) before it goes in the game.

## Stage 9: the X-ray, and fixing it (`play/film.js`, `play/cutaway.js`, `play/weldcard.js`)

- Keep the film and the cross-section. Going round the joint, show clearly where penetration was good and where it was poor.
- It reads the new physics, so what you saw, heard and did is what the film shows. Fix the known mix-up where a root drip at 6 reads as extra metal inside when it should read as sucked back.
- **Where and why.** Pick a flaw on the film and it jumps to that spot in the cross-section, with one plain line: "Gas pockets, 4 o'clock. You pulled a long arc for about two seconds." Journeyman finds the flaw first, then gets the reason.
- **Undercut** gets added to the film, and starts to count.
- **The inspector** looks the cap over by eye, reads the film, and marks the bad spots on the pipe with a paint stick.
- **Then you redo it**, instead of Play again. One or two bad spots: grind those out and reweld them. Three or more, or any crack: the whole joint gets cut out and you start over (Shad's pick; a crack only counts as one spot today, so that changes). Grinding out and rewelding a spot can reuse the blow-through repair already in the game (`G.repairs`, `featherDone`).
- It gets shot again after. How many repairs are allowed, and which flaws fail at what size, are game settings until Griff or an inspector checks them.
- **How strict:** Journeyman gets limits as close to the real code as Griff or an inspector can confirm. Apprentice passes small flaws but still shows them.
- **A cut-out** plays as a short scene of the weld being cut out. Then you're on a fresh joint at the root, with the fit-up already done.
- **How you did:** the film, the inspector's marks, what the crew says, and how long it took. No score out of 100. Your weld log keeps your best ones.

## Stage 10: menus, HUD and polish (`play/ui.js`, `play/weldcard.js`, loading screen in `play.html`)

What ours is missing. Checked against Valve's Steam Deck rules, reviews of PowerWash Simulator 1 and 2, and what paid PC games normally have:

| Area | Ours now | Needs |
|---|---|---|
| Title screen | Logo and stacked buttons over a blurred scene | A live scene worth looking at, its own sound, Continue as the first choice, version number, Quit |
| Saving | Settings only. Quitting loses your weld | Auto-save after every pass, Continue, a history of your welds with their X-rays |
| Settings | One list: sound on or off, look speed, graphics on or off, a few more | Tabs for Game, Video, Sound, Controls and Accessibility. Separate volumes for arc, tools, voices and music. Window size, full screen, frame limit, graphics levels. Every key can be changed |
| Restarts | Changing shift, role or graphics reloads the whole page | A proper loading screen with a fade, no web page flash |
| Controller | None | Every menu and job works on a controller, with the right button pictures |
| Text | 10 to 13 px in places | Never under 12 px at 1280 x 800, plus a text size setting. Valve's floor is 9 and it recommends 12 |
| HUD | Cards, meter and buttons sized for a phone | Small and out of the way on a wide screen. Fades when you're doing fine, comes up when you need it, and can be turned off |
| Learning | One long How to Play page | Taught as you weld, one thing at a time. Keep the page as a reference |
| Finish | A list of results | A real ending: the cap cools, the film slides in, your result by pass, best weld so far, Weld another |
| Feel | Buttons just appear | Hover, click and back sounds, smooth fades, one set of icons, one font, a custom cursor |
| Accessibility | None | Subtitles with size and background, colours that work if you're colour-blind (the green and red zones), less flashing, less camera shake, hold or press choices |

- The arc flickers brightly, so add a flashing-light warning and a reduced-flash setting.
- **Out:** the comic book art style and its switch. Realistic only.
- **The HOT and COLD meter** is on for your first welds on Apprentice and fades as you get better. Never on Journeyman.
- **Crew talk** stays as text for now, and gets recorded by real people before release. Swearing is on by default, with a clean setting.
- **Music** on the title and menus only. None while welding.
- **The before and after page** gets its own Desktop shortcut.
- **The spread around you** (Shad, 17 Dec, evening). While you weld your joint, a real lineup is at work on the joints either side: bead hands ahead on the root, a hot pass welder behind them, fill and cap welders further back, each with a helper. You see their arcs flash, hear their grinders, and see them move up the line. Start from who's already in the game: Rusty the hot pass welder and Tanner his helper (`JOB_` in `parts/crew.js`, moved by `play/crew_jobs.js`). The facts are in `reports/Pipeline crew roles and duties.md`. Far-off people stay simple so the laptop holds 60 frames a second, and phones can leave them out as they do now.
- First, take pictures of the menus, HUD and results screens of five well-reviewed sims, starting with PowerWash Simulator 2. Reviews liked its cleaner UI, and that it highlights the last few spots left. One of them found its shop menus clumsy, so copy the good parts only.
- Then show Shad three still mock-ups of the title screen and the welding HUD. He picks one before any of it is built.
- The HUD look gets picked before Stage 1 is finished, so the new pad and meter are only drawn once.
- A welding sim called *Welding Simulator* already has a Steam page. Look at what it shows, and at what we'd do better. Real pipeline welding is our edge.

## Stage 11: one last look-over

- Every rod, tool, hand and body in every job, from three sides, at 12, 3 and 6. Joints bend the right way, hands wrap handles, feet touch the ground, nothing passes through anything.

## Later, after 5G downhill is great

- Upright pipe (2G) and 45 degrees (6G).
- Uphill with 7018.
- A left-handed switch (before the Steam release).
- A second welder on the far side, with bigger pipe.
- Lying on your back for low pipe. A truck radio. Recorded voices.
- The Crew day jobs brought up to the new standard, as the start of career mode.
- Phone controls tuned for thumbs.

## Later phase A: career mode

Only after Stages 1 to 9 are done and Shad is happy with the welding and the helper. It gets its own plan then.

- Earn money on each job. Clean X-rays pay, repairs and cut-outs cost you.
- Spend it on a better truck, a better welder, better grinders, tools and gear (Shad, 17 Dec).
- **Your welding truck, upgraded (Shad, 18 Dec night playtest).** You start with a used one-ton: a small engine-drive welder on a plain flat deck, a couple of boxes, your leads coiled on the deck. You buy upgrades one piece at a time, and each one shows on the truck: a bigger, smoother welder; a proper welding bed with side boxes and a headache rack; lead reels; a rod oven; bottle racks for oxy and propane; a grinder rack; work lights for the night shift; a heater and a better seat for lunch in the cab. The truck also earns: on a real spread the welder is paid his wage plus a rig rate for his truck, so a better rig gets you onto bigger jobs that pay more. Upgrades follow the gear rule below.
- **The whole pipeline welder's life (Shad, 18 Dec night).** Getting in: pass your welder's test (the B pressure test mode already in the game becomes it) and get hired onto a spread. A day runs like the real one: a dark, early start; the drive out to the right-of-way; the tailgate safety meeting; the lineup; lunch in the truck; X-ray results coming back the next morning; weather days at 40 below; moving camp when the spread moves on. Fuel and truck repairs come out of your pay, and your name with the crew rises or falls with your X-rays. You work up the line the way answer 51 says.
- **How the trucks get built, in plain words.** The same way Griff's red one-ton is built today (`parts/truck.js`), in code and off photos of real welding rigs, with no badges or brand names. The body is made from slices taken across the real truck at measured spots (the hood, the cab, the box) and joined smoothly into panels; the wheels are spun from one profile, like a part turned on a lathe; dirt, road salt and snow get painted on where they would really build up. Every truck is a kit of pieces on the same frame: cab and chassis, deck, welder, boxes, racks, reels and lights. An upgrade swaps or adds one piece, so the truck you see is always the one you've built. If one piece needs more detail than code can give (the welder's engine end, say), it's modelled once in a free 3D program (Blender) and loaded as a file, kept small enough to run on a phone. Each truck gets a before and after picture beside a real photo, like everything else.
- The rule for gear: it changes how the work feels, and never welds for you. A better welder gives a steadier arc. A better grinder cuts quicker and shakes less. A better truck carries more and gets you to bigger jobs. A good hood gives a clearer view.
- **The era is current, 2026** (Shad, 17 Dec, evening: "keep it simple and keep it current"). Today's trucks, welders, rods and gear. Other eras (the 2000s, 80s, 50s) are parked as an idea, with nothing planned or built for them.
- **A real lineup you work your way up.** You get hired onto the line and run one pass, joint after joint, while the game's welders run the others: fill and cap first, then hot pass, then bead hand. The line moves and you keep pace with it. The second welder on your joint (answer 41) comes in here.
- Move up: small pipe to big pipe, easy ground to hard, summer to 40 below, easy positions to tight spots.
- The first version of the game already had a career mode: money, a truck, days, an X-ray result that comes back later, and saving (`NOTES.md`, "Round 2: career mode"). Start from what worked there.
- Get ready for it now at no extra cost: save every weld's results in one tidy record, and don't build anything that only works at 8 inches.

## Later phase B: Steam, its own plan

The game's name gets decided here (it stays Welder's Helper until then). The Windows app, Steam page, achievements, cloud saves and controller approval. Before that, check the licence of every sound, texture and font for a paid game (`CREDITS.md`), and get a written okay to use the Top Gunn Welding name and logo.

## More from the playtest (add here)

| What Shad saw | Cause | Goes in stage |
|---|---|---|
| Arc, sparks and puddle need real close-up detail, including the molten droplet under the rod tip | We draw a flat white patch there | 0 (study), 3 (build), 4 (other passes) |
| Buy a better truck, welder, equipment and tools with money you make | Not in the game | Later phase A |
| Upgrade your welding truck piece by piece, and the whole pipeline welder's life (getting hired, the day on a spread, rig rate, camp, weather days) | Not in the game | Later phase A |
| A real pipeline lineup: bead hand, hot pass, fill and cap welders | Only Rusty and Tanner stand in for it, in the Crew day | 10 (around you), Later phase A (you on the line) |
| Other eras of pipeline construction (2000s, 80s, 50s) | Shad chose to keep it current | Parked, not planned |
| | | |

## Shad's answers (17 Dec)

All asked one at a time. Each one is worked into the stage it belongs to above.

| # | Question | Answer |
|---|---|---|
| 1 | Who are you in the main game? | The welder. Your helper grinds and gets things ready, and you can do the grinding yourself if you want |
| 2 | Where does the backup go? | A new private GitHub repo, updated after every finished step |
| 3 | What gets built first? | The weld, then the bodies |
| 4 | Which pipe positions? | Level fixed pipe (5G) first. Upright (2G) and 45 degrees (6G) come later, once 5G is great |
| 5 | Which way, which rods? | Pipeline downhill first: 6010 root and hot pass, 8010 fill and cap. Uphill with 7018 comes later |
| 6 | How long does a rod burn? | About a minute on Journeyman, like real life. About twice as fast on Apprentice |
| 7 | How does the hot pass clock run? | Real five minutes and real cooling on Journeyman. More time and louder warnings on Apprentice |
| 8 | How does the welder change sides? | Whatever is closest to real: over a low pipe, around the end if it is short or too high. The movement test and videos decide |
| 9 | How does he weld the bottom? | Kneeling on the knee pads with his head ducked under. Lying down waits for lower pipe, later |
| 10 | Which arm leans on the hot pipe? | The free arm, in a long leather sleeve. The rod arm stays loose |
| 11 | What kind of knee pads? | Strap-on over the coveralls, black with a scuffed hard cap |
| 12 | What if the grinder stand is in the way? | The helper slides it along the pipe if that spot is needed. Just passing by, people step around it |
| 13 | Where is the camera when you grind? | Your own eyes: gloves, grinder and bead up close |
| 14 | Right or left handed? | Right-handed first, with a left-handed switch before the Steam release |
| 15 | How does the crew talk? | Text for now. Real recorded people before release, once the lines stop changing |
| 16 | Swearing? | On by default, with a clean setting |
| 17 | Target PC? | Smooth 60 frames a second on Shad's laptop at medium. Stronger PCs get more sparks, smoke and shadows |
| 18 | Stay on web technology or switch engines? | Stay. Check again once the root is done, at the Stage 3 stop |
| 19 | How strict is the X-ray? | As close to the real code as Griff or an inspector can confirm on Journeyman. Apprentice passes small flaws but still shows them |
| 20 | What happens after a cut-out? | A short scene of it being cut out, then a fresh joint from the root with the fit-up already done |
| 21 | What about the older Crew day jobs? | Kept working as the second button, no new work until the weld is great. Later it becomes the start of career mode |
| 22 | Keep the comic book art style? | No. Realistic only, so the switch comes out of settings |
| 23 | Music? | On the title and menus only. None while welding. A truck radio can come later |
| 24 | The HOT and COLD meter? | On for your first welds on Apprentice, fading as you get better. Never on Journeyman |
| 25 | How does a new player learn? | Griff runs a short stretch while you watch through the hood, then hands you the stinger. One new thing per rod |
| 26 | How often do I stop for Shad? | At the end of each stage. Before and after pictures get sent as each step lands |
| 27 | Where do before and after pictures go? | Sent in the chat, and collected on one page on the PC with a Desktop shortcut, newest on top |
| 28 | What does the pick-up shortcut open? | A fresh Claude window that reads the plan and the progress file, says where things stand, then carries on |
| 29 | Where do body references come from? | Mostly online pictures and videos. Filming only as a last resort |
| 30 | How much do we ask Griff? | A short list of about five plain questions at the end of each stage, passed on by Shad |
| 31 | Who moves your head while welding? | The view follows the puddle, and you can lean in, out or sideways a bit to see past the rod |
| 32 | Pick your lens shade? | Yes, shades 9 to 12. Lighter shows more pipe and more glare, darker shows the puddle and droplet better |
| 33 | How do you start the arc? | You strike it yourself with a scratch or tap. Too slow and it sticks, and a strike outside the groove leaves a mark. Apprentice gets help |
| 34 | How good is your helper? | Solid. Clear calls and a good setup make him quicker. Rushing him causes small slips, like a spot of slag left behind |
| 35 | Can the grind be done wrong? | Yes. Too deep thins the root so the hot pass can burn through. Too little leaves slag lines for the X-ray |
| 36 | Rod changes? | Quick real motions: flick the stub, hand out, helper slaps a rod in bare end first, clamp and strike. A slow change lets the stop go cold |
| 37 | Does weather matter? | Yes on Journeyman: wind can cause porosity and cold tightens the hot pass clock. Apprentice gets a calm day |
| 38 | The game's name? | Stays Welder's Helper for now. Decided when the Steam page is made |
| 39 | The free web version during the build? | Left frozen as it is. New work stays on the PC and in the private backup until Shad says what goes public |
| 40 | The phone layout during the build? | Kept running and tested so nothing breaks it. Fine tuning for thumbs waits until the PC version is great |
| 41 | How many welders on the joint? | You alone for now. A second welder on the far side comes with bigger pipe in career mode |
| 42 | Is safety part of the game? | Small real consequences. Flash your helper and he is slower for a minute. No blood or injury scenes |
| 43 | How do you learn how you did? | The X-ray, the inspector's marks, what the crew says and how long it took. No score out of 100. The weld log keeps your best |
| 44 | Who tests it? | Shad rates each stage, Griff checks the trade details, then a few working welders and helpers once the root is great |
| 45 | The quality bar? | Every stage needs an 8 out of 10 from Shad before it counts as done |
| 46 | Who drops your hood? | You do, with one quick key or button. Forget and you flash yourself and see spots for a few seconds |
| 47 | Who is Griff? | The old hand who teaches you. Your helper is a separate person with his own name |
| 48 | Which era? | Current, 2026, kept simple. Shad first liked jobs from other eras, then chose to keep it current. Other eras are parked |
| 49 | When does money come in? | After Stages 1 to 9 have Shad's 8s. Until then each weld's result is saved in a tidy record, so money can be added without redoing anything |
| 50 | One rod as an early proof? | Yes. One rod at 12 o'clock gets rated by Shad before the rest of the root is built |
| 51 | Where do you fit in the lineup? | All four passes on your own joint for now, with a real lineup working around you. In career mode you get hired onto the line and work up: fill and cap, then hot pass, then bead hand |
| 52 | What comes after the one rod? (18 Dec night) | The look of the hot pass, fill and cap first, as real as the root, with a voice and tilt test page on the phone alongside |
| 53 | How does tilting the phone set the rod angle? | Turn it like a steering wheel: clockwise lays it down, the rod on screen turns the way you turn, about 20 degrees covers it all |
| 54 | What does the mouse wheel do while you weld? | Sets the rod angle, about 2 degrees a notch, toward you lays it down. W and S too. Leaning in moves to two keys |
| 55 | What listens for your amp calls? | A small private word listener inside the game, phone and PC. No voice leaves the device, every browser, no signal needed |
| 56 | When does the game ask for the mic and tilt? | One card before your first weld. One tap allows both, Skip keeps the buttons and pad, changeable in settings. Listens only while the arc is on |
| 57 | Where does the voice and tilt test page live? | The phone test page already online. Only that folder is pushed; the free game stays frozen |
| 58 | Which look do the welding and title screens get? | B, on the gear (18 Dec): no cards; amps on the remote in your other hand, the job in soapstone on the pipe, Griff in subtitles; the title is the live jobsite with a strip menu along the bottom (`reports/before_after/hud_pick_B.jpg`) |

## Before and after, at every milestone

- Before a stage starts, take the before shots from the released version or the last good one: fixed cameras, fixed clock positions, same light, same size. Save them with the camera numbers so the after shot is from exactly the same place.
- When a stage finishes, or something gets fixed or looks better, send Shad the pair side by side. Moving things get a short clip of each. Sound gets two clips.
- Each pair has to be a big step up in quality and graphics. I judge it first. If it isn't, I say so plainly and keep working. I don't call it done.
- Fixed set: the weld close-up on each pass at 12, 3 and 6, the keyhole, the welder and helper from the side at 12, 3 and 6, the grind, the wire brush, the grinder up close, the title screen, the HUD, the X-ray.
- Tool: a new `tests/before_after.py`, built on `tests/shots_passes.py`.
- Every pair goes to Shad in the chat, and onto one page on his PC with a Desktop shortcut, newest on top.

## Picking up where we left off

- **A shortcut on the Desktop**, `Welder's Helper - Pick Up Where I Left Off.bat`. It opens Claude in the project folder and tells it to read `RESUME_HERE.md` and this plan, then carry on from the first unfinished step. The old one with that name is gone from the Desktop. Made as the first step once the plan is approved, then tested by closing the window and clicking it.
- The plan gets copied into the project as `PLAN.md`, so it lives with the game and gets saved with it. This file stays as the original.
- **Save often:** after each finished step, and before anything long, update `RESUME_HERE.md` with what's done, what's half done, what's next and what's waiting on Shad. Then commit. At most one small step can be lost.
- The shortcut opens a fresh Claude window (Shad's pick). It reads the notes, says in a few lines where things stand, then carries on.
- `RESUME_HERE.md` gets a short top section, about 20 lines. The old history moves lower down, so a new window reads the right thing first.
- **Backup:** 197 commits are only on this laptop today. A new private GitHub repo gets made under Shad's account (signed in as AlbertanCoder) and updated after every finished step. It's separate from his public profile repo, which the project sits inside now, and from the public game site. Nothing public changes.

## Rules while building

Shad can keep adding notes after the plan is approved. They go in the playtest table and into the stage they belong to, without restarting anything.

- One change at a time, each with its own check and its own commit.
- I stop for Shad at the end of each stage. Before and after pictures go to him as each step lands.
- A stage is done when Shad rates it 8 or better. Under that, I keep working on it.
- The free web version stays frozen. Nothing goes public without his yes.
- The Crew day jobs keep working and keep passing their tests, with no new work on them.
- The phone layout keeps running and gets tested, so nothing breaks it. Fine tuning waits.
- Smooth 60 frames a second on Shad's laptop at medium. Stronger PCs get more sparks, smoke and shadows.
- One graphics test at a time. Check free memory first.
- Leave the Dirt Sandbox folder alone.
- Griff gets about five plain questions at the end of each stage, passed on by Shad. A few working welders and helpers try it once the root is great.
- Pipe is the benchmark for everything.

## How each stage gets proved

New `tests/check_playtest.py`, in the style of `check_feel.py`, at 1920 x 1080 with a mouse and at phone size with a finger:

- **The droplet:** there on every pass, between the rod tip and the puddle, sized and timed like the footage. Shad spots it without being told where to look.
- **Keyhole:** rod covers no more than 10% of the hole at six spots on each side, on a full rod and a short one.
- **Angle:** drawn drag within 2° of `RODPAD.ang` at all of them. Pad and screen agree within 10°.
- **Physics:** a table of runs (too hot, too cold, too fast, too slow, long arc) at 12, 3 and 6 on every pass, each ending the way a real one does. Hot and fast with a tight arc passes, hot at normal speed doesn't.
- **Sound:** inside the range measured from real roots, and the tube sound drops when penetration is lost.
- **Calls:** four "downs" at a step of five is 20, by voice and by button, with the arc sound playing.
- **Defects:** force each one on purpose at three spots. The film shows it within half an hour on the clock of where it happened, with the right reason. A clean run shows none. Fix it, shoot it again, and it passes.
- **Bodies:** every joint inside human limits on every frame of every job, hands within 1 cm of the grips, feet not sliding, knee pads touching when kneeling.
- **Collision:** run both people through every job and 200 random walks. Nobody goes through the pipe, the stand, a tool or each other, and nobody gets stuck.
- **Strike, hood and lean:** a slow strike sticks, a strike outside the groove leaves a mark on the film, striking with the hood up flashes you, and the rod tip stays under the mouse at every lean.
- **Grind too deep:** the root is thinner where the grinder sat, and a hot pass run over it at normal heat burns through there.
- **Speed:** 60 frames a second on Shad's laptop at medium on every pass, measured.
- **The spread:** the other welders' arcs, grinders and moves are there on every pass, nobody walks through anything, and it still holds 60 frames a second.
- **Old jobs and phone:** the Crew day checks and the phone-size checks still pass after every stage.
- **Pick up:** close the window partway through a step, click the shortcut, and it names the right next step.
- **Hot pass clock:** on time never cracks. Very late in the cold nearly always does. Reheating in time saves it.
- **Grind:** wheel within 25 px of the finger, body never moves more than 5 cm in a frame, one step around, one steady pass cleans a side. Camera stays clear at every half hour.
- **UI:** every screen reachable with mouse only, keyboard only and controller only. No text under 12 px at 1280 x 800. Quit after any pass and Continue picks it up.
- **Tools and rods:** wire wheel at least 85% of the guard's width. No bend on an ordinary rod.

Then rerun `check_feel.py`, `check_runrod.py`, `check_pose.py`, `check_arms.py`, `check_anatomy.py`, `check_cutaway.py`, `check_film.py`, `tests/check_words.js` and `check_weldsim.py`. The last word each time is Shad playing it, and Griff too if he's willing.
