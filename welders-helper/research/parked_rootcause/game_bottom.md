# Parked jobs, root causes: the game's view and bodies at the bottom of the pipe, and the wire wheel

Step 9 (Shad, 19 Dec, night): each parked job worked out from the real thing first, before any retry. No code changed, nothing rendered for this.
Pictures looked at: `reports/before_after/pairs/` (bottom_of_pipe_try1-4, bottom_view_thumb_path, bottom_kneel_blend/try3/try4, griff_kneel_try1-4, wire_wheel_slag).
Real footage looked at: the Taylor Welding bottom clip (`research/ref/lens/root/-3vcGBhvxYQ_1252_clip/`, 61 frames), the PWA trench tie-in storyboards (`research/yt/sb_07flDYQs1uU_*.jpg`) and transcript (`research/yt/tx_07flDYQs1uU.txt`), WeldTube's pipeline frames (`research/ref/lens/pipeline/qMQc4ZIM-oY_*.jpg`).

---

## 1. The bottom of the pipe through the hood (parked at 5: tries 6, 4, 5, 5)

### The 8 (traits)
From the Taylor clip (12:52 to 12:54, camera in the hood at 6 o'clock) and WeldTube qMQc4ZIM-oY at 1:55 and 2:00 (rod from the side into an upright joint, like our upright phone):
- Exposure: black everywhere the arc doesn't light. The pipe is a dark shape. The joint barely shows.
- Arc: a small blue-white point at the rod tip, with a faint violet haze round it. About a rod's width, not a quarter of the screen.
- Flame (the coating burning): a torn, see-through orange plume, 3 to 6 rod widths long. At the bottom it spreads both ways along the joint and curls. Its shape changes every frame.
- Rod: dark, lit along one edge.
- Glove and stinger: in view at the frame's edge (Taylor: the glove's dark bulk lower left).
- Sparks: many small dots falling toward you (Taylor), or short streaks (WeldTube).
- Smoke: a little blue-violet near the arc only.

### The gaps (biggest named)
- Exposure: ours lights the pipe grey-blue and lays a teal veil over the frame. Moderate.
- Arc: ours is a white glare disc about 5 to 10 times the real core's width, washing over the joint. Big.
- Flame: ours is one flat orange fan off one side, the same shape frame to frame. Big.
- Glove and stinger: missing on the upright phone. Moderate.
- Sparks: a few long straight lines. Small to moderate.
- Speckle up close (hood up between rods): blocky dark specks on the pipe. Small.
- **Biggest: the arc and flame read as a white blob with a flat flame card stuck on.**

### Why
- Why did the grade not move (5, 5) over tries 3 and 4? The tries changed the remote's place, the view between rods, and the sideways phone's zoom. The welding panels the judge looked at were almost the same picture each time.
- Why did the judge grade the flame and glare? Because the real frames beside it show the arc and flame, so that's what it compared. Before real frames were added, the same view (f6570c5) was judged 7 for its framing.
- Why is the flame flat? In `play/hood.js` it is a camera-facing card (`bb(FLM)`) stretched along an "up" direction. At the bottom, up points into the pipe, so the code pushes it out of the pipe and back along the bead. From the low eye that direction points nearly at you, so the card's long side shrinks and a wide flat fan is left.
- Why a card at all? The game's hood view is still the hand-drawn `hood.js` look. The physics look (the twin's `weldfx.js`) lives only in the lab, and its own arc, lens and smoke are parked (M2/M5 at 5, M3 at 3, M7 at 4; the flame isn't drawn there yet either).
- Cause categories: **the judge measuring another job's work** (the scope was framing and controls; the score was the arc's look), and **a rendering approach limit** (a 2D card for a 3D flame). Technique too: four tries polished what the judge wasn't grading.

### The real thing
- Taylor Welding, "Master Pipe Welding: Secrets for Perfect Bottom Welds", https://www.youtube.com/watch?v=-3vcGBhvxYQ at 12:52 (6010 root, bottom, through the lens).
- WeldTube, 24 in downhill pipeline, https://www.youtube.com/watch?v=qMQc4ZIM-oY at 1:55, 2:00, 9:50, 9:55.
- PWA trench tie-in, https://www.youtube.com/watch?v=07flDYQs1uU, storyboard sheet 10 top row: a hood camera, the welder's own glove and stinger lower left, a spray of sparks.
- At 6 o'clock the pool is overhead: gravity pulls it out of the joint, and the rod is held about 5 to 10 degrees off straight up (Machinery's Handbook, as summarised by a web search; not read in full).
- Sparks rain down on the welder at the bottom: "my legs on fire ... like I'm in a bunch of bumblebees ... never sit crisscross applesauce on the bottom of a pipe" (07flDYQs1uU, 5:19 to 5:33).

### Are these the right questions?
Partly not. "Does the bottom look real?" mixes three jobs: the framing and thumb path (done, judged 7), the weld's look (the twin's), and whether brightness follows a camera or Shad's eye (his call, already asked under M2/M5). Every real reference is camera footage, which crushes everything but the arc to black. A judge grading against it will always ask for a smaller arc and a darker frame, whatever the eye really sees.

### Smallest change and predicted score
At the bottom, draw the flame as two torn lobes lying along the joint (in the pipe's own surface, not facing the camera), changing shape every frame. Shrink the arc's glare core to about a rod's width. Show the glove and stinger (see job 2). Predicted 6.5 to 7. **It can't reach 8 on its own:** that needs the twin's arc, pool and lens look running in the game, and those are parked.

### How to test it
Same still: `tests/still.py` at 5:15, upright phone, quick bot. Beside it put only the Taylor frames (`-3vcGBhvxYQ_1252_clip/f0000.jpg`, `f0024`, `f0048`) and `qMQc4ZIM-oY_0115.jpg`. Drop the "PART 1" thumbnail and the shop shot from outside: neither is a through-the-hood view. Put one line on the picture: "graded: the arc, the flame, the glove".

---

## 2. The kneeling view at the bottom (parked at 6.5: tries 5, 6.5, 6.5, 6)

### The 8 (traits)
The same scene as job 1, so the same traits. Three matter most here:
- Where the rod comes from. In the Taylor clip the rod comes **straight up from the bottom of the frame**, with the joint running away up the screen.
- The welder's own glove and stinger at the lower edge: Taylor's glove lower left; 07flDYQs1uU's hood camera shows a yellow and black glove lower left.
- The pipe and joint nearly black, only lit close to the arc.

### The gaps (biggest named)
- The rod straight up from the bottom: **that is real** (Taylor). The judge marked it down with no real frame to look at.
- Glove and stinger: missing. This is what makes it feel like "looking up from under the pipe". Big.
- "The bead behind doesn't stand apart from the groove": in the real camera frame neither shows. Not a real gap for a camera. Maybe one for the eye (Shad's call).
- Glare drowning the joint: the same as job 1.
- **Biggest: no hand or stinger in view.**

### Why
- Why no glove or stinger? In `play/hood.js` the lens's glove and stinger model (`ST`) shows only when less than 20 cm of rod is left (`ST.visible=lead&&len>.004&&len<.2`). From 4:20 to 5:10 the rod is still long, so they are hidden. Griff's own body and stinger are hidden too in the close rod view (`bareView`).
- Why did the judge want the bead and groove? It had no real frame beside the pictures, so it graded how readable the game was, not how real.
- Why did the tries stall? Each one moved the eye (`KNEEL`: further along, lower) inside the same rule: the view must keep your thumb's path down the screen at a steady pace. At the bottom a real welder's view has the rod coming from below and the puddle moving **away** (up the screen). Keeping the thumb's path down the screen fights the real framing.
- This job has since been overtaken. f6570c5 swapped this view for one that keeps the rolling view's layout (rod from the right, joint down the screen). It is job 1's view now.
- Cause categories: **missing reference** (the judge graded readability), **the judge measuring the wrong thing** (it marked down a real trait), and **approach**: the camera was trimmed inside a fixed control layout.

### The real thing
Taylor -3vcGBhvxYQ at 12:52 (rod from below, glove lower left, flame both ways); 07flDYQs1uU storyboard sheet 10 (hood camera, own glove and stinger, sparks); WeldTube qMQc4ZIM-oY at 1:55 (rod from the side, the layout our game uses now).

### Are these the right questions?
The real question is Shad's: at the bottom, should the view (and your thumb) turn the way a real welder's head does, with the rod from below and the puddle moving away up the screen? Or does the game keep "thumb down the screen" everywhere and only borrow the real look? Two jobs (this and job 1) have been fixing one view. Merge them.

### Smallest change and predicted score
Show the glove and stinger at the rod's butt at any rod length, with the hand creeping toward the arc as the rod burns. With a long rod they will sit as a dark out-of-focus mass in the lower corner, as in Taylor's frame. Predicted 7 to 7.5. Add job 1's flame for about 7.5. To reach 8: Shad's answer on the framing, plus the twin's look in the game.

### How to test it
Merge it into job 1. Same still, same moments (4:20, 4:45, 5:10). Real panel: Taylor `f0000`, `f0024`, and a full-size still from 07flDYQs1uU's hood camera (grab with `research/yt_watch.py`; the storyboard is too small).

---

## 3. Griff's body at the bottom, head ducked under the pipe (parked at 6.5: tries 4, 6, 6.5, then try 4 worse)

### The 8 (traits)
From the 07flDYQs1uU trench tie-in (storyboard sheets 5, 7 and 10; transcript 5:19 to 6:25) and the helper video 9D1UpvFnp2w:
- At the bottom with low clearance, the welder **lies on his back** with his head under the joint, hood facing up, the stinger arm raised (sheet 5, sheet 10 bottom row). "I need to stay on my back until he stands up" (6:16).
- The partner on the far side sits on the ground leaning back, head tipped back under the pipe (sheet 7).
- Helpers say the same: "I know helpers ... five, ten years and I still lie down ... to get that bottom" (9D1UpvFnp2w, 5:36 to 5:45).
- Chest facing up or to the side, never down. Face 45 to 90 degrees up at the joint, hood 20 to 30 cm off.
- He never sits cross-legged under it: sparks and spatter rain down (5:26).

### The gaps (biggest named)
Measured on the animation library's own file (forward kinematics on `_assets_src/ual/.../UAL1_Standard.glb`; a rough measure, not checked by eye):
- The clip under him, `Crouch_Idle_Loop`: torso 53 degrees off upright, chest facing 80 degrees **down**, face 39 to 43 degrees down, head 0.84 m up. The real welder's chest faces up. **About 140 degrees off. The biggest gap.**
- Head height: the hood must be 20 to 30 cm from the joint, looking 60 to 90 degrees up, so his eye sits 0.2 to 0.3 m below the joint. With the pipe's bottom about 0.5 m off the snow, that's an eye 0.25 to 0.35 m off the snow. Ours: 0.65 m in the old pose, 0.42 to 0.59 m in the tries.
- The rod hard to see: small.

### Why
- Why does he read as bowed? His kneel is the crouch clip with one knee pushed down (`P.A.kneel=P.A.crouch` in `parts/crew.js`). That's a sneaking crouch, chest to the ground.
- Why didn't arching and tipping the head fix it? The look-at code (`gaze()`) turns the head left or right, then tips it up or down, measured from the chest. With the chest facing the snow, "up at the joint" is behind his back. No turn and tip from there reaches it. Turning the face up from a chest-down body takes rolling the whole trunk onto its side (dropping the shoulder) or lying down. No setting can do that.
- Why the crouch clip? `parts/crew_clips.json` was cut down to 4 clips on 9 Dec (Idle, Crouch_Idle, Walk, Idle_Talking). The full library in `_assets_src` has 43, including `Death01`, whose last frame is a man **on his back**: hips 0.06 m, head 0.17 m, chest 64 degrees up, face 64 degrees up. Also `Pistol_Aim_Up`: chest 26 degrees up, face 60 degrees up. `Fixing_Kneeling` is bowed as well (chest 83 degrees down), so it's no help.
- Why kneeling at all? PLAN answer 9 (Shad): "Kneeling on the knee pads with his head ducked under. Lying down waits for lower pipe." At our pipe height (bottom about 0.5 m), kneeling can't put an eye 0.3 m off the snow looking up, short of lying nearly flat. Either the real firing-line pipe sits higher than ours, or at this height the real answer is lying down.
- Why did the judges' advice wander? There was no real picture beside his. They graded against their own idea of the pose.
- Cause categories: **wrong model or approach** (a crouch clip trimmed instead of a new body shape) and **missing reference**. Possibly also **a misunderstanding of the real process**: the pipe height against Shad's kneeling answer.

### The real thing
- https://www.youtube.com/watch?v=07flDYQs1uU (PWA trench tie-in): lying on the back at the bottom, spark rain, the partner tie-in rules.
- https://www.youtube.com/watch?v=9D1UpvFnp2w (helper grinding the bead): "I still lie down".
- Clearance: one utility's welding spec asks for at least 16 in (0.4 m) clear all round the weld (KUB Section 15230, https://www.kub.org/uploads/15230_Gas_Steel_Pipeline_Welding_Procedures.PDF). That is a minimum, not the usual firing-line height. No source found for a typical skid height.

### Are these the right questions?
"How far can his neck tip back?" was the wrong question. The right ones: "What does a real welder's whole body do to see 6 o'clock at this pipe height?", and before that, "Is our pipe at the height Shad works at?" That is Shad's to answer, one question: "How high off the ground is the bottom of the pipe when you weld the bottom on the firing line: about knee high (0.5 m), mid-thigh (0.7 m), or waist high (0.9 m)? And at knee high, do you kneel or lie down?" His answer also sets the player's own view at the bottom (jobs 1 and 2).

### Smallest change and predicted score
Not more trims. A new body shape for 5:15 to 6:45, taken from the library:
- If Shad says lie down: bake `Death01`'s last frame into `crew_clips.json` as "on his back". Knees up, arm reach to the stinger, head under the joint. Predicted 8 (7.5 to 8.5).
- If he says kneel, and the pipe stays at 0.5 m: hand-pose "looking under a car". Both knees down, the near forearm on the snow, the trunk rolled 60 to 70 degrees onto its near shoulder, the face turned up. Predicted 7 to 7.5; it risks looking contorted.
- If the pipe goes up to about 0.75 m, the kneeling legs plus `Pistol_Aim_Up`'s upper body may do it. I measured that mix at head 1.03 to 1.10 m, face 36 to 44 degrees up, so it needs a deeper bow. Predicted 7.5.

### How to test it
`tests/pose_still.py` from the same three spots, at 5:30 and 6:00. Real panel: full-size stills from 07flDYQs1uU at its lying-down moments (grab with `research/yt_watch.py`; storyboard sheets 5, 7 and 10 show where). Add a firing-line bottom shot on skids if one turns up. Keep `check_pose`'s face and hood rules; the arm reach is the risk.

---

## 4. The wire wheel on the hot pass slag (parked at 7.5: tries 6, 7, 7, 7, 7.5)

### The 8 (traits)
- The wheel at speed: a see-through grey disc, denser at the hub, a frayed soft rim, no single knots. (Ours has this now.)
- What flies off: slag bits 0.2 to 2 mm leave along the wheel's rim at a good share of its speed. A 4 in wheel at 8,500 to 11,000 rpm has a rim speed of 45 to 59 m/s (pi x 0.102 m x rpm / 60). In one frame (1/30 to 1/60 s) a bit at 10 to 40 m/s moves 15 cm to over a metre. So in flight they are **streaks or nothing**, never crisp dots. Only bits lying on the pipe or snow are crisp.
- Dust: a soft grey-brown haze puffing off the contact and drifting, gone in a fraction of a second.
- Sparks: few, short, orange (the wire's tips), along the rim's line.
- The brushed hot pass: dull satin grey. Its ripples still show, shadowed in low sun. Dark slag left in the toes, a straw-to-blue heat tint at the edges. Bright only on the ripple crests.
- Slag ahead of the wheel: dark glassy grey-black, cracked. (Ours is fine.)

### The gaps (biggest named)
- Flakes: ours fly at 0.6 to 1.8 m/s (`chip()` in `play/rootgrind.js` and `play/capjobs.js`), as 4.2 mm sprites cut sharp (`alphaTest`). That's 25 to 50 times too slow and has no streak. **The biggest gap.**
- Dust: ours is opaque round specks, 1.9 mm, cut sharp (`dust()` in `play/weld.js`, `alphaTest .4`), at 0.3 to 1.6 m/s. Not a haze. Big.
- Bead: ours is a bright stripe texture (165 to 210 of 255) with no bumps (`hotMat` in `play/hotpass.js`), lit by the bright snow all round, so it reads as a glowing tube. Moderate.
- Sparks: fine.

### Why
- Why crisp dots? The bits are drawn as sharp-edged points moving at walking pace, so they hang in the air in every frame.
- Why walking pace? The speeds were picked by eye, with no real footage to check against.
- Why no footage? On 19 Dec early morning YouTube wouldn't play in the test browser ("Something went wrong": `research/yt/KYhGC7WauVs_*.png`). The judge only ever saw before and after. `research/yt_watch.py` has since been switched to the installed Chrome and does grab frames, so this blocker is gone.
- Why the neon bead? It's coloured stripes, not ripples: no surface relief for the low sun to shade.
- Cause categories: **missing reference** (judged without one), **misunderstanding of the real process** (flake and dust speeds), **approach** (sharp sprites in place of motion streaks).

### The real thing
- Stringer-bead (knotted) wheels are the usual hot-pass cleaner, narrow enough for the groove, and fast: notch with the pipeline wheel, brush, move on (Weiler: https://www.weilerabrasives.com/en/na-articles/pipeline-welding-jobsite-insight and https://weilerabrasives.com/Gaining-the-Best-Performance-When-Cleaning-Pipeline-Welds; MSC: https://www.mscdirect.com/knowledge-center/articles/tips-preparing-and-cleaning-pipeline-welds).
- Rated speeds: 6 in stringer-bead wheels to 12,500 rpm (Weiler Roughneck listing, https://www.walmart.com/ip/Weiler-Roughneck-Stringer-Bead-Wheel-6-in-D-x-5-16-W-023-in-Steel-Wire-12-500-rpm-1-EA-804-09386/19331571; Milwaukee, https://www.milwaukeetool.com/products/details/6-stringer-bead-wheel-carbon-steel/48-52-1715). A 7 in grinder runs about 8,500 rpm (estimate).
- "That hot pass slag's always a little bit tougher to get out of there" (Weld.com, https://www.youtube.com/watch?v=TwvLku46I7k, 8:34). "I should be able to take the wire wheel and just buff it" (Weld.com hot pass, https://www.youtube.com/watch?v=MM3CBFVfRwQ).
- Candidates to grab for the real panel (unchecked: confirm each shows a wheel on slag close up): TwvLku46I7k around 8:30 to 9:00; 07flDYQs1uU around 6:33 ("we need wire wheels now"); MM3CBFVfRwQ; 9D1UpvFnp2w.

### Are these the right questions?
"Does it look like a wire wheel?", asked with no real frame, leads to taste. The right ones: "At 1/30 s, what does a 30 m/s flake look like?" (a streak), and "What does a brushed hot pass look like in low sun?" (ripples with shadows, dark toes). Also check that the judge sees the motion. Three stills 1/30 s apart show streaks well, but a short clip may show the dust puff better.

### Smallest change and predicted score
1. Flakes in flight drawn as short streaks along their path (the sparks' streak code, `WELD.emit`'s length setting), at 8 to 30 m/s, dark grey with about one in five glinting. Only landed bits drawn as crisp specks.
2. Dust as soft, see-through, growing puffs (no `alphaTest`) at the contact.
3. The bead's ripples given bumps, and its brightness cut to about 0.4.

Predicted 8 to 8.5 with a real frame beside it. This is the one job in the group that can pass with a small change.

### How to test it
`tests/brush_shots.py` from the same four cameras, three frames 1/30 s apart, before against 342070a. Real panel: stills or a 1 to 2 s clip grabbed with `research/yt_watch.py` from one of the candidates above, saved in `research/ref/` and listed in `research/lens_refs.md`.

---

## Shared causes

1. **No real frame beside the after**, in three of four jobs (kneeling view, Griff, wire wheel). The judges graded readability and their own idea, and the tries chased that. The one job that had real frames (the bottom) was compared on something its tries never touched.
2. **The job's scope and the judge's measure didn't match.** The bottom job changed framing and controls; the judge graded the arc's look, which belongs to the twin (parked). Grades stuck at 5.
3. **Parts trimmed away early limit what any try can reach.** The animation library was cut to 4 clips, so every pose is a crouch or idle variant; a back-lying base (`Death01`) sat unused. The game's hood view is still hand-drawn cards (`hood.js`); the physics look exists only in the lab.
4. **One decision drives jobs 1, 2 and 3: how a welder gets under this pipe.** Griff's body, and the player's view at the bottom (rod from below, puddle moving away), both follow from it. So does whether the thumb's path can turn at the bottom. Ask Shad once (pipe height; kneel or lie down; the view's direction at the bottom).
5. **Technique: the tries nudged settings in a space that can't reach the target** (hood trim, lean, drop, the eye's position). After two tries under 8 with grades within 1 point, stop and ask what would have to be true for an 8.
6. **Camera footage against Shad's eye.** All the real through-the-lens frames are camera footage, which blacks out everything but the arc. Until Shad says whether the game shows what his eye sees or what a camera sees, judges will ask for a darker frame and a smaller arc. That question is already asked under M2/M5.

## Step 9b retries: the wire wheel, 20 Dec

**The real panel (first time it has one):** `research/ref/brush/real_wheel_and_brushed_bead.jpg`, Osborn's stringer-bead wheel clip (duGtsZ8ScaY at 0:20, the wheel at speed on a pipe weld; 0:22, a brushed bead close up). Sources in `research/lens_refs.md`, "Wire wheel". What it shows: the wheel a dark grey disc; one thin spark; nothing visible flying off; the brushed bead a raised lumpy crown, matte silver-grey satin, deep irregular ripples, a lighter brushed band beside it.

**Try 1: real speeds, soft dust, a dull rippled bead. Predicted 8 to 8.5 (the investigator's), judged 3 ("same" as before).**
- Questions asked: what does a slag bit leaving a 45 to 59 m/s rim look like on video? It leaves at 8 to 30 m/s and slows by drag; over a frame it crosses 15 to 50 cm, and a 1 mm flake covers each spot of that for under 1% of the frame, so it's a faint line or nothing (as the real frame: none in view). Only landed bits are crisp.
- Changed: `chip()` and `stepChips()` (same code in `play/rootgrind.js` and `play/capjobs.js`): 8 to 30 m/s, 0.5 to 2 mm, quadratic drag (k = 0.00096 / size per m), flying bits drawn as the streak over the frame at their size over its length, landed specks at 1.6 mm (were 4.2). Dust (`play/weld.js`): soft see-through puffs growing about 2 cm a second, thinning as the square of their first size over their size. The brushed hot pass (`hotMat` in `play/hotpass.js`): the stripe texture at 0.45 of its brightness and a bump map of rounded ripples every 2.75 mm, 0.25 mm high. `tests/check_version7.py` all good.
- Pair `reports/before_after/pairs/wire_wheel_9b_try1.jpg` (pictures `tests/brush_shots.py ww9b_before` and `ww9b_t1_after`). Judge: "the brushed bead is a flat, bright white stripe next to a striped brown band, like a painted strip of tape; nothing flies off but a few thin orange streaks". Biggest gap: the real bead is a raised lumpy crown, matte silver-grey satin, deep irregular ripples; ours has no height, no satin sheen, an even regular brown stripe, and a glossy white line beside it. Also: the orange sparks overdone for wire-wheeling.
- Why the old 7.5: graded with no real frame; against one it's a 3 (shared cause 1, the missing reference).
- Next, try 2: find what the glossy white line beside the bead is and why the bead reads brown (its colour under the low sun, or a tint multiplied in), then the crown's height and irregular ripples (from the bead's own geometry, not a texture), and fewer, shorter sparks (a wire's tips, not a disc).

**Try 2: steel drawn as a metal, a pipe-groove ruler, a few sparks. Predicted 5, judged 4.**
- Questions asked: what is the white line beside the bead, and why is the bead brown? Found with a new probe, `python -I tests/brush_shots.py <name> --pick` (prints what each spot along three rows of each view shows: the mesh, its material, its vertex colour, its height off the pipe and its z). The particles' instanced quads used to swallow the picks (a 1 m quad at z = 0); the probe skips them.
  - The white line is the far pipe's bevel face (`bevelNext()` in `play/rootgrind.js`: colour c2c5c9, metalness .3, plus LOOK.steel's "never in shadow" floor of 0.9 of its colour), facing the low sun: a matte light grey, blown to white.
  - The bead reads brown because brushed steel was drawn three quarters matte (`hotMat`, metalness .25, its stripes at 0.45 brightness): the matte part takes the low sun's warm colour. The cutback beside it (`play/buff.js`, metalness 1) reflects the blue sky. So the colours were the wrong way round: a silver pipe and a brown bead.
- Root cause: steel drawn as a matte (dielectric) surface. Steel is a metal: no matte colour of its own, only what it reflects, with a reflectance about 0.56; brushed, a satin blur of it. Same cause for both the brown bead and the white groove wall.
- Questioned the ruler: Osborn's bead (duGtsZ8ScaY 0:22) is a stringer on flat plate, so judges kept asking for a raised crown above the surface; a hot pass sits in its groove. New ruler `research/ref/brush/real_wheel_and_hotpass_groove.jpg`: Osborn's wheel at speed (0:20) over WeldTube's cleaned root and hot pass in its groove (7Q3MDgSZWyc 3:48, cropped 330 to 1920 by 300 to 760).
- Changed: `hotMat` (`play/hotpass.js`): metalness 1, roughness .55, the colour back to steel's reflectance; the ripples irregular (2 to 3.5 mm apart, each a low dome between creases, heights .55 to 1, bowed back up to 1.3 mm at the toes, low lumps), both textures spanning 44 mm (8 uv units: the bump map shares the colour map's repeat in three r147), crests brushed bright, creases darker, the bump map linear (not sRGB). The far bevel face metalness 1, roughness .5. The wire wheel's sparks 30 a second (was 210).
- Pair `reports/before_after/pairs/wire_wheel_9b_try2.jpg` (`tests/brush_shots.py ww9b_t2_after`, before `ww9b_before`). Seen before judging: the white line is now a grey steel wall, the bead silver with bright crests, but the creases still dark and the crests warm (the low sun's glint), the ripples still fairly even.
- Judge (try 2, 4): "the AFTER now shows ripples instead of the glowing white streak; but the bead is gold-bronze, the pipe clean glossy blue-white, the wheel a cartoon disc, and the bead ahead of the wheel shows ripples where it should be hidden under a dark slag crust." Biggest gap: "a row of separate gold-bronze blocks with deep black gaps, like a ladder; the real cleaned hot pass is one continuous dull silver-grey bead with shallow overlapping ripples that blend into the groove walls."
- Why the ladder: the bump was about 0.5 mm over a 1.2 mm half ripple (about 22 degrees) with near-vertical creases; the creases' normals reflect the dark below, the domes catch the low sun's warm glint. Real hot pass ripples are a tenth to two tenths of a millimetre deep, smooth, about 2 mm apart.
- Next, try 3: shallow smooth ripples (about 0.18 mm, no hard creases, 1.6 to 2.6 mm apart), a wider satin (roughness .6), and no ripples through the slag crust (the bump faded by the crust's dark vertex colour).

**Try 3: shallow smooth ripples, none through the slag. Predicted 5, judged 3.**
- Changed (`hotMat`, `play/hotpass.js`): ripples 1.6 to 2.6 mm apart, each a smooth wave (sin^1.2, no hard crease), about 0.12 mm deep plus 0.08 mm lumps (bumpScale 0.2 mm), roughness .6, crests a little brighter (160 to 205 of 255); the bump faded by the crust's dark vertex colour (`onBeforeCompile` on `normal_fragment_maps`, `dHdxy_fwd()*smoothstep(.1,.4,vColor.r)`), so the slag is a smooth crust. check_version7 passes.
- Pair `reports/before_after/pairs/wire_wheel_9b_try3.jpg`. Judge: "orange-gold striped bands on glossy blue-white CG pipe ... real footage shows dull grey-brown mill-scale pipe with a silver-grey rippled bead in its groove, and a wheel at speed that blurs into a dark disc." Biggest gap: "glowing orange-gold ribbing on a smooth chrome-like surface; should be a matte silver-grey bead with tight ripples, in a groove with dull bevel edges, on dark, scaly pipe."
- Kept: the black gaps (try 2's biggest gap) are gone and the crust is smooth; the one point down is within the judges' spread, and both tries' judges name the same two things: the gold glint and the chrome pipe.
- Why gold: the scene's sun is a low winter sun (12 degrees up, colour ffdcb0, intensity 15, `sun()` in `scene.js`); a metal bead's highlight is the sun's colour, and at roughness .6 the lobe covers most of the bead. Why chrome: the cutback beside the joint is the string end's painted canvas (`play/buff.js`) at metalness 1, roughness 1 everywhere, so even its rust and mill scale are drawn as tinted metal mirroring the blue sky, with no scratch relief.

**Try 4: satin, not chrome. Predicted 4, judged 3.**
- Questions asked: why do the judges read every steel surface as glossy CG? Because each was smoother than real ground or brushed steel: the buffed band beside the joint at roughness .27 (`play/buff.js`, nearly polished), the bead .6, the far bevel .5; and the spinning wires drawn light grey (`wireBlur()` in `parts/tools.js`), so the wheel at speed read as a pale disc where the real one is dark.
- Changed: the bead roughness .75, the far bevel .7, the buffed band metalness .84 and roughness .49 (was .59 and .27), the wires' blur at .55 of its brightness.
- Pair `reports/before_after/pairs/wire_wheel_9b_try4.jpg`. Seen before judging: the wheel a dark disc in the close views, the band duller; the bead still warm. Judge: "the pipe smooth, glossy blue-white CG instead of dull mill-scale or rusty steel; the bead behind orange-amber ripples, a real brushed hot pass is bright silver; the bead ahead a clean white band with no dark slag" (it read the far bevel wall as the bead and missed the crust beside it). Biggest gap: "the wire wheel looks like a grey plastic cap with white tick marks; the real one is a dark, dense, fuzzy blur of bristles around a grey hub."
- Kept: the bead's and the far bevel's satin and the dark wires. Taken back out: the buffed band's satin (`play/buff.js`): it changes the bevel-buffing job's own close-up, which nobody has looked at with it, and the judge didn't credit it.

**9b PARKED again at 4 (20 Dec; tries 3, 4, 3, 3; best: try 2, d0e5b2e; all kept but the buffed band).** What blocks it, by what all three judges of tries 2 to 4 said:
1. The light, not the metal: the scene's low warm sun (12 degrees up, ffdcb0, intensity 15) and the blue sky are what every metal surface shows; the real rulers are shop-lit. Either an outdoor real ruler (a pipeline hot pass brushed in daylight; none found yet) or a check that the sun's colour and strength match a real Alberta winter sun before tuning the steel again.
2. The near pipe's cutback is a 0.7 mm-a-texel canvas seen from 4 cm (14 times magnified): smooth blurred blocks, no grinding scratches. Close-ups need a fine scratch detail in the shader (a hash along the circumference, about 0.05 mm), not a bigger canvas.
3. The wheel seen from its face (the "wheel" camera): the light grey hub and the guard with dark slashes read as a plastic cap with tick marks; the real one is a dense dark fuzz of wire with a grey hub. The wheel's face needs the same dark wires and a fuzzy edge, and the slashes on the guard checked (what draws them).
4. The judges keep reading the bright far bevel wall as the bead: the groove's walls need to sit darker than the bead (a real groove's walls are in their own shade), which is LOOK.steel's "never in shadow" floor (0.9 of its colour) at work.

---

## Step 9g, 20 Dec: the bottom of the pipe (jobs 1 and 2 merged), the glove first

### The glove and stinger: the question was wrong
- The plan said the glove and stinger were hidden because `play/hood.js` draws them only under 20 cm of rod. Measured (`tests/still.py --clocks=4.33,4.75,5.17`, which now shoots as the arc passes set clock positions and prints the rod left; `HOOD.ST` exposed for probes): from 4:20 to 5:10 the quick bot's rod has only 12 to 7 cm left, so the stinger IS drawn (`ST.visible` true). It just isn't in the picture.
- Upright phone (390 x 844): the lens view is about 7 cm across (14 degrees wide, 30 tall) and the rod runs off the right edge; with 9 cm left the stinger lands at x 641 of 390. Even the 5.5 cm stub puts it at about x 460. **On an upright phone the glove can never show at the bottom**, whatever the 20 cm rule says. Leaning back (`LEAN.MIN` .72) widens it only 1.4 times; 2.3 times would be needed.
- PC (960 x 540, about 60 degrees wide): the glove and stinger already show from about 10 cm of rod left (4:45 and 5:10), lower right, partly behind the amps remote.
- The real (Taylor 12:52): the camera sees about 24 cm across (the rod about 2% of the frame's width; ours 9% upright), and the rod comes up from below, so the glove sits in the corner, nearer the eye than the arc and out of focus.
- Root cause: framing, not a hiding rule. The upright view's narrow side lies across the rod. Fixing it means either zooming out at the bottom (the weld about half the size; a speck was the old complaint) or turning the view so the rod comes from below (the thumb's path goes up the screen at the bottom). That is Shad's call; asked 20 Dec with `Desktop\Before-After\Welders-Helper\2026-12-20_QUESTION_bottom_framing.jpg`. PC comes first for Steam, and there the glove shows, so job 1 is graded on PC from here.

### Try 1: the flame as two lobes along the groove
- The 8 (Taylor, 8 frames over 2 s): the coating's flame lies in two big torn orange lobes either side of the rod, along the joint, each 4 to 8 rod widths long and 2 to 3 thick, wispy and curling, changing shape every frame; one often trails blue smoke. The arc a small white point at the tip with a blue glow.
- Ours before: one small orange blob, or nothing. Why: the root's fire is set to a wisp outside (`K.fatR` 0, Shad picked B beside a real root on 18 Dec: the fire goes inside through the keyhole), and at the bottom the card's "up" points into the pipe, so it was pushed out and back along the bead and seen end-on.
- Physics: at 6 o'clock the cup's gas comes out straight up into the pipe's underside. It is more than the keyhole takes, so it spreads along the steel as a ceiling jet; on a horizontal pipe the underside curves up both ways along the joint, so buoyancy carries it round the pipe both ways, hugging the steel, and away from 6 the lobe climbing round the pipe grows.
- Change (`play/hood.js`, `M.lobe`): from about 4 o'clock (whole by 5) the one flame card fades and two lobes take over, each along the groove (plus a little out off the steel), its width turned to face you, its own flicker and size (the same frame-to-frame swing as the fire), 4 to 8 rod widths long, sized by how much each lobe climbs (`1 + 1.4 s (up . travel)`, .45 to 1.7).
- Judged 3 (predicted 6.5 to 7 with the glare and glove; the flame alone 5): "a small, clean, upright cartoon flame; the real one a big turbulent plume streaming sideways". The lobes reused the old fire's shape, a candle tongue made for fire rising off the rod on the side of the pipe.

### Try 2: a shape of its own (judged 3, predicted 4 to 5)
- New shader `FLB` (the lobes only): a fan from a narrow root at the arc to a ragged end, its stuff streaming out and curling (domain-warped noise), and the flame front drawn as a thin folded sheet: it glows brightest where a fold lies edge-on to you, so bright threads over a dim, see-through body. Each lobe about 7 rod-widths at 4:45.
- Judge: "a tall vertical orange plume pointing up the frame; the real is a wide two-tone orange and blue tongue lying sideways off the arc; our arc point smaller and dimmer than the real glare".
- **Found:** the game's bottom view is the real hood view turned 90 degrees. To keep your thumb's path down the screen all the way round (f6570c5), the joint runs down our screen at the bottom; in a real hood at the bottom it runs across (Taylor: rod up from below, the flame lying left and right along the joint). Turn our frame a quarter turn clockwise and it is Taylor's layout: rod from below, joint across. So lobes that rightly lie along the joint stand up on our screen and read as candles. Every judge from here named "vertical, not sideways".

### Try 3: the blue (judged 3, predicted 4)
- The fume carried out with the gas, lit by the arc: fine particles scatter the arc's blue far more than its red, so close to the arc the smoke glows deep blue in threads, falling off with the square of the distance (Taylor's blue lobe of swirls beside the orange). The lobes shorter on the climbing side (1.35 times at most, was 1.7) and wider; nothing reaches the card's edge.
- Judge: "a tall wispy plume rising straight up; the real a thick, opaque, swept-back tongue; our arc a small speck, the scene hazy".

### Try 4: the arc and the scene, not the flame's shape (judged 4, predicted 4; kept)
- At the bottom the arc's white never shrinks to a speck (all eight Taylor frames show it at the tip, 1.5 to 2.5 rod-widths): the size swing's floor .3 to .75. The teal smoke veil two thirds less (at 6 the smoke rides off with the gas along the pipe's underside, away from your eye; the real frame is black but for blue swirls near the arc, which the lobes carry). The lobes' body denser (.30 to .65 against .10 to .35).
- Judge: "the right kind of thing, but a small upright tidy plume; the real a big ragged sheet blowing sideways; our arc a soft glow, the real a hard white point; no strong dark rod silhouette or clear glove".

### Parked at 4 (tries 3, 3, 3, 4), 20 Dec
- Kept: try 4 (`play/hood.js`: `M.lobe`, `FLB`, `spB`). `check_controls` ALL PASS.
- What blocks it: the frame's turn. With the joint down the screen the lobes will always stand up and read as a candle; the 8 needs the joint across the screen at the bottom (the rod up from below, your glove in the corner), which changes your thumb's or mouse's path there. Shad's call, asked 20 Dec (`2026-12-20_QUESTION_bottom_framing.jpg`; I recommended keeping today's layout before this finding; the flame finding now argues for turning it, at least on PC). Then: the arc's big frames still bloom into a soft white ball (the size swing's top, 1.9, measured on other footage; Taylor's never does); the rod reads grey, not a dark silhouette against the light; the glove sits behind the amps remote on PC.
- Prediction if the view turns at the bottom: 6 to 7 (the flame's direction right; the arc's top and the rod's silhouette left).
