# Welder's Helper: pick up here

Read this first, then `NOTES.md` (the full build notes; the "Look and realism (owner decisions)" section is the current plan).
The Desktop button "Welder's Helper - Pick Up Where I Left Off.bat" opens a fresh Claude window that reads this file.

**Last saved:** 2026-12-09 (evening re-check: all free roam checks pass). All five look steps done and published. Shad answered on 2026-12-09: the clamp **stays red**, and the new look is **good, move on**. Now on Round 3, camera cuts (see the list at the bottom). Dylan's pickup, the hoe swing cut and the arc strike cut are done and published. Nothing marked CURRENT: waiting for Shad to play them (step 4). The session updates this file after every step.

## Before touching anything

1. Run `ListAgents`. If a session named **"Helper simulator"** is still busy, it is the overnight session. Don't edit the same files at the same time: read this file and wait, or message it.
2. `git status` in `C:\Users\SHADHUNTER\AlbertanCoder`. The branch is `claude/focused-newton-16v91f`. Saves are local commits. **Never push.**
3. Exact resume of the long conversation, if ever needed: from `C:\Users\SHADHUNTER\AlbertanCoder` run `claude --resume c6a95f53-0757-4bbd-8844-3e1790de5207`.

## Where it stands

The game is `welders-helper/index.html` (one file, Three.js r149). It is published privately at https://claude.ai/artifact/F2psoQvk6A8HVoSyUATWX8, slug `71a13087-08c8-4b1d-a5f8-f806b3933be7`. Get the live version with `get_artifact`, run `list_files`, then `publish_files`.

Shad picked **concept 1, "Night tie-in in the hoarding"** (`concepts/look_1_night.png`). Build order, one step at a time, each checked on screen:

- [x] 1. Shelter: white pop-up canopy, orange tarps, heater and duct (done 2026-12-08, published).
- [x] 2a. Arc shadow only: Griff's shadow on the tarps while he welds; tarps glow (done 2026-12-08, published).
- [x] 2b. Line-up clamp: rebuilt as a real external cage clamp after Shad said the old one looked nothing like a real clamp (done 2026-12-08 night, published). Research: YouTube maker and field videos (ids nUqAbJvQgVA, wP-iL_8TxL0, LQIzm5N7Czg, B_6iGc6TS_s, nQK776sWEPA). Picture: `tests/clamp_compare.png` (not in git). Shad confirmed 2026-12-09: his crew's clamps are **red**, so it stays as built.
- [x] 3. Griff's rig: red crew-cab dually with a flat deck, ranch bumper, tow mirrors, headache rack with work lights, underbody toolboxes, the blue welder (same spot), two lead reels side by side at the back with the leads coming off them, rod oven, oxygen and propane bottles in a rack by the cab, vise, Top Gunn on the doors, hood and rack (done 2026-12-08 night, published). Picture: `tests/rig_sheet.png`.
- [x] 4. People's gear (done 2026-12-08 night, published). Griff: leather welding sleeves with a yoke round the shoulders, long tan gauntlets (toque and brown taped coveralls were already there). Helper: frosted black balaclava, safety glasses, hard hat covered in stickers (plus the Top Gunn one), long tan gauntlets, clear face shield that is down while buffing or grinding and flipped up the rest of the time. Kurt and Tanner got stickers and glasses too. Pictures: `tests/crew_sheet.png`, `tests/crew_griff.png`.
- [x] 5a. Pipe markings (done 2026-12-08 night): lighter coating green with handling scuffs, yellow and red mill bands near one end of every length, and the mill stencil along the pipe (`API 5L X52 PSL2   <size> OD x 0.250" WT   FBE   HEAT 4471`), all one shared texture. Bare ends were already there. No per-joint numbers yet (would need one texture per length).
- [x] 5b. Right-of-way (done 2026-12-08 night, published): snow-capped spoil pile in front of the old windrow, orange snow fence on green T-posts at the far edge (gap where the rig came in), a parked yellow sideboom with its boom over the line and hook block hanging, and a light tower behind the hoarding whose lamps glow at night (glow sprites, no extra real light). Picture: `tests/row_sheet.png`.

## Round 3: camera cuts (Shad said "good, move on" to the look, 2026-12-09)

- [x] 1. Dylan's pickup (done 2026-12-09, published). Shad picked a **white half-ton crew cab**: amber light bar that flashes, orange whip flag, road salt up the sides, snow on the roof and hood in winter. When Dylan visits, the camera cuts to the truck sliding to a stop down the travel lane (snow spray, dirt in summer), Dylan hops out at the driver door, then it cuts to him striding into the hoarding and yelling. When he leaves he walks back and the truck backs out down the ROW (the hoe blocks the lane ahead). Check: `tests/check_dytruck.py index.html <prefix>`. Pictures: `tests/dyt_*.png` (night), `tests/dyd_*.png` (day), `tests/dys_*.png` (summer).
- [x] 2. Hoe swing cut (done 2026-12-09, published). When signalling starts, the camera cuts to a shot from up the travel lane: the hoe in front, boom and slings, the next joint lifting off its skids (the skids now stay on the ground), swinging over and coming down to where the helper takes over, the crew waiting in the hoarding behind. Then it cuts back to the helper. It takes 2.6 s every joint; the arrow buttons wait for it, but the "where do you stand" question can be answered while it plays. Check: `tests/check_swing.py index.html <prefix>`. Pictures: `tests/sw_*.png`.
- [x] 3. Arc strike cut (done 2026-12-09, published; Shad also said keep the 2.6 s hoe swing on every joint). When the root starts, the camera cuts to a close-up from in front of the pipe: Griff behind the joint and clamp with his hood up, stinger moving to 12 o'clock, he nods the hood down, strikes (a brighter first flash and a burst of sparks), the tarps light up orange, then about a second into the weld it cuts back to the joint view. Check: `tests/check_strike.py index.html <prefix>`. Pictures: `tests/st_*.png`.
- [x] 3b. Rod fix (done 2026-12-09, published). Shad asked why Griff's rod poked out of the pipe: the rod ran straight through it. Now the tip touches the arc, and the root is two downhill halves (Griff's side, then he goes round to the far side at half root; Shad's answer). Check: `tests/check_rod.py index.html`.
- [x] 4. Shad played it (2026-12-09): asked about the rod (fixed, 3b) and said the Day 1 orientation is lame, nothing like a sim's opening.

## Round 3: Day 1 orientation rebuild (Shad picked "real first day", 2026-12-09)

Today it's a normal joint with easy timers, no strikes and "How:" boxes. Rebuild it like a sim's opening, one step at a time:

- [x] O1. Ride in and meet the crew (done 2026-12-09, published). Day 1 now opens at 5:50 AM with Griff's red dually coming up the travel lane, headlights on, then one camera shot per person with a name card (top left) and a line: Griff, Kurt, Shayne (standing by the hoe), Rusty & Tanner, Dylan by his truck. Next or Skip intro in the panel, then the old tailgate screen. Check: `tests/check_intro.py index.html <prefix> [--size=844x390]`. Pictures: `tests/in_*.png`, `tests/inp_*.png` (phone).
- Shad said O1 is the right direction (2026-12-09): keep going.
- [x] O2. Dylan's safety talk (done 2026-12-09, published). After the crew intros, the Day 1 tailgate plays in 3D: the whole crew in a half circle at the back of Dylan's truck, Dylan's cold-stress topic, "New guy! Any questions?" with four picks and gag answers (bathroom, moose, lunch, no questions), Griff cutting in, everybody signs the FLHA, Griff sends you to the truck, then the first joint. Shots 7 to 14 of `tests/check_intro.py`.
- [x] O3. Griff's guided first joint (done 2026-12-09, published). On the orientation joint, before each step Griff shows it: camera on the thing, his explanation, the how-to text, then Let me try (or Skip the demos). While you try there's no clock (timer bar hidden, the hot pass never catches you) and Griff drops a coaching tip every 10 s. Check: `tests/check_guide.py index.html <prefix> [--size=844x390]`, pictures `tests/gd_*.png`.
- [x] Shad played Day 1 (2026-12-09): "It doesn't seem like a real good simulation." Main reason, his pick: **you don't do the work hands-on.** The steps are buttons in the side panel and the 3D just plays along.

## Round 4: hands-on steps (do the work yourself in 3D, no side-panel buttons)
One step at a time; Shad tries each before the next.
- [x] H1. Buffing hands-on (done 2026-12-09, published). Close-up of the open pipe end with brown rust and white frost blotches on the rim and the band behind it. Press and drag: a grinder rides the rim under your finger, sparks fly and the spot fades to bright metal while you hold it there. Lingering on clean metal costs time and Griff tells you off. The helper has a headlamp during close-ups. The side panel only has the instructions, a dirty spot count, then the land question (unchanged). Check: `tests/check_buff.py index.html <prefix> [--size=844x390]`, pictures `tests/hb_*.png`, `tests/hbp_*.png`.
- [ ] Shad tries hands-on buffing, then ask which step goes hands-on next.

## Round 5: realistic look (Shad, 2026-12-09: "make it very realistic looking", stick welding). Findings in NOTES "Realism reference".
- [x] R0. Shad picked the welding close-up first.
- [x] R1. Welding close-up (done 2026-12-09, published): small white arc core with a blue haze, sparks drawn as orange streaks that spray out and fall, rod smoke rising off the arc, a glowing tail just behind the arc, rippled silver-grey bead, open V-groove before the root, dull mill-scale steel at the pipe ends, sling scuffs on the coating near the ends, bare steel inside the pipe, copper stinger jaw and pinkish flux on the rod, no orange glow on the bevel at preheat. Checks: `tests/check_strike.py`, `tests/check_weld.py index.html <prefix>` (arc and close bead shots).
- [x] R2a. People reshaped (2026-12-09, published): one lathed torso (hips, waist, chest, sloped shoulders) instead of a barrel, reflective stripes that follow it, collar, zipper, chest pockets, shoulders pulled in, gloves with thumbs, boot toe caps and tops, jaw, eyebrows and mouth. Still clearly game figures.
- [x] R2b. Shad chose real 3D models (2026-12-09) and OK'd the download: Quaternius "Universal Base Characters[Standard].zip" (122 MB) and "Universal Animation Library[Standard].zip" (15 MB) from quaternius.itch.io, both CC0. They're in `_assets_src/` (git-ignored, extracted to `ubc/` and `ual/`). The free part has one male and one female body (1.82 m, 65-bone rig), hair, beards, eyebrows; the animation file has 43 clips on the same rig (Idle_Loop, Walk_Loop, Crouch_Idle_Loop, Fixing_Kneeling, Idle_Torch_Loop, Idle_Talking_Loop, Push_Loop, PickUp_Table...).
- [x] R2c. Prototype (`tests/proto_crew.html?who=kurt|griff|dylan&clip=...`, needs `python -m http.server 8765` in welders-helper): coveralls painted into the body texture by each vertex's main bone, muscles smoothed out and the suit puffed out, stripes drawn in the shader, beard and eyebrows on the head bone, hard hat seated on the head. Picture: `tests/proto_compare.png` (old figure vs new Kurt and Griff).
- [x] R2d. Shad OK'd the models (2026-12-09). Whole crew now uses them in the game (`crew-model.js`, built by `tools/build_crew.py`); the old figures drive them, so every move and tool still works. Details in NOTES.md "Real crew models".
- [ ] R2e. **CURRENT: Shad looks at the crew in the game** (and checks a phone stays smooth). Then R3.
## Round 6 (replaced 2026-12-09): real job simulation. Full plan: ~/.claude/plans/concurrent-squishing-papert-*.md
Shad's answers and the research are in NOTES.md ("Shad's answers for the realism rebuild", "Pipeline spread research"). Page is PUBLIC; Shad OK'd publishing (shared_live "public" + title). Old step game stays until the new mode covers a whole joint.
- [x] H2 hands-on grinding published; hard hat ridge fixed (no line through faces).
- [x] S1.1 (done, not published yet; `tests/check_freeroam.py`) Free-roam controls: "Work a joint" mode, thumb stick + action button + drag to look (WASD/E/mouse on PC), third-person follow camera, simple bumping.
- [x] S1.2 (done, not published) Things you can use: grinder + amp remote on the deck's back corners, rod can + tiger torch on the snow by the back wheels; action button = nearest thing within 1.1 m; E/Space on PC. Things you can use: nearest-thing action button, carry one tool.
- [x] S1.3 (done 2026-12-09, published) One joint in real time: buff the open end, signal the joint in, Kurt clamps, ground clamp + preheat (hold the torch, then the temp stick), Griff's root (hand rods on "Rod!", amp remote on his calls, grind his stops), clamp off and the far side, wagon tracks in the close-up before Rusty, pull the ground, move up. Tests: check_roamjoint, check_roamroot (?rod=6), check_roamtracks.
- [x] S1.4 (done 2026-12-09, published) Scoring in the world: faults saved per joint for the X-ray (dinged bevel, ground through, wagon tracks/spots left, leftover stops, burn-through or lack of fusion from amps off >4 s, cold root when caught); Dylan's truck pulls up and yells while you keep working (caught by the hot pass, Griff waiting >9 s on rods in a joint, or >75 s getting him ready), three strikes = fired; patience 0 = sent to the truck; run-off ends the shift; joint 5 done = X-ray sheet and paystub. `tests/check_roamscore.py`.
- [ ] S1.5 **CURRENT: Shad plays a whole shift of "Work a joint" on his phone** (rod length 20 s, heat + temp stick, far side at the half, Dylan's strikes). Tests: check_freeroam, check_roamjoint, check_roamroot, check_roamtracks, check_roamscore.
  - 2026-12-09 evening re-check: live page matches local (version 1796860725-64ac). All five checks pass at 1280x720 and 844x390 after fixing two test timing bugs (check_roamroot waited a fixed 5.6 s for Kurt's clamp; check_roamscore fired Dylan's next visit before the last one ended). Now they wait for the game state instead. No game change. Still waiting on Shad's play.
- [ ] S2 Look real: line + crib stacks, red 2016 dually + welder in the box, sideboom, shack, crews behind (ask fill crew names), welds by pass, gear.
- [ ] S3 People move like people (clips, kneel/crouch, collar specks).
- [ ] S4 Full shift and variety.
- Later ideas still open: sound pass; audio folder for Griff's real voice clips.

## Round 7: the 9-out-of-10 rebuild (Shad, 2026-12-09 evening)
Shad rates the game **3-4 out of 10**; 8 is a pass, he wants **9**. He asked: compare with other simulators, ask multiple-choice questions, show concepts and animations, then a plan (plan mode). S1.5 and S2-S4 are on hold until this plan is agreed.
Research on other sims is in NOTES.md ("What top job sims have").
Answers so far:
- Biggest drag: **looks fake** (not the controls, not the job steps, not the reading).
- Camera: **first-person** the whole time (your gloves and tool in front of you), like PowerWash / Car Mechanic Simulator. Replaces the third-person choice.
- Screen: built for **iPhone sideways**; a PC just gets it sharper.
- OK'd downloading free photo-scanned textures and a few models (Poly Haven, ambientCG; CC0). Keep sources in git-ignored `_assets_src/`.
- [x] P1a. First-person concept built (2026-12-09 night): `concepts/fp/index.html`, three shots (buff the bevel, Griff's root while you hold out a rod, tiger torch preheat). Real photo textures, colour handled properly (the game has none: no tone mapping, no colour conversion, which is a big part of why it looks flat), bloom, film tone mapping, falling snow, breath, sparks, painted tarps, frost that melts, flap disc cleaning rust live, Griff = crew model bent over with hood and toque. Published privately: https://claude.ai/artifact/JQDtHksMPSdqExjqQK4woS (slug 8ce96776-cd4a-4937-a673-f1e639695915). Not yet checked on the live site (Chrome extension was offline). Rebuild assets: `python -I concepts/fp/assets.py`; pictures: `python -I concepts/fp/render.py buff@2.2 root@3 heat@2.5 [--size=844x390] [--video=4] [--cam=x,y,z,tx,ty,tz] [--js=...]` into `concepts/fp/out/` (git-ignored).
- [x] P1b. Shad rated the concept **5-6** (2026-12-09 night): better, not there. Still off, all four: **Griff looks fake** (mannequin body, bare-looking arms, helmet hood), **gloves and tools look toy-ish**, **site too empty** (no truck, welder, crew, sideboom, light tower, pipe stacks), **too clean** (needs grime, slag, steam off hot pipe, smoke haze, dirty snow, wear).
- Shad OK'd (2026-12-09 night): **free 3D models that need a credit line** (CC-BY, credits screen in the menu; strip logos), downloaded to this PC; and **real recorded sound effects** (CC0 or credit) that react to what you do. Griff's own voice not now.
- [x] Grit added to the concept: spatter by the weld, rod stubs and slag on the snow, trampled dirty snow, steam off warm pipe, smoke haze.
- Helper agents launched 2026-12-09 night (Shad asked for more agents). Each writes only its own place, no commits; the main session reviews and commits:
  - models search (report only), sound search (report only)
  - textures: `_assets_src/tex2/` + `sheet.png`
  - site night concept: `concepts/site/` (renders in `concepts/site/out/`)
  - body positions: `concepts/poses/` (`poses.json`, renders + `out/sheet.png`)
  - welding research: `research/welding_ref.md` + frames in `research/yt/`
  - pipeline research: `research/pipeline_ref.md` + frames
  If this session died, check those folders before redoing anything.
- Shad chose (2026-12-09 night): **I build the hood, dually, sideboom, tiger torch and 7" grinder myself** with the new photo textures, plus the free no-login Poly Haven models (in `_assets_src/models/`). No Sketchfab, nothing paid.
- Agent results in: textures (19 CC0 sets, `_assets_src/tex2/sheet.png`), sounds (list in NOTES), poses (10 poses, `concepts/poses/out/sheet.png`, `poses.json`), `research/welding_ref.md`, `research/pipeline_ref.md`. Site night concept done: `concepts/site/` (render with `python -I concepts/site/render.py`; best shots `out/final_site_*.png`, `out/final_rig_*.png`). Box-built truck and sideboom, stiff tarps, black sky still read fake. All seven agents finished. **Shad rated the site night concept 6-7/10** (2026-12-09 night; up from 5-6 for the first-person close-up).
- Shad says all four hold the site back from an 8: stiff fake crew, boxy truck and sideboom, wrong-looking tarps, night and snow feel off. Five builder agents work on these in parallel, each only in its own `concepts/site/parts/<name>.js` (truck, sideboom, crew, hoarding, night), swapped in through `PARTS`/`STEPS` hooks in `concepts/site/index.html`; `render.py` takes a lock so only one browser renders at a time. Main session reviews, then commits.
- [x] All five site builders done and committed (truck, sideboom, crew, hoarding, night). Combined renders: `concepts/site/out/all_*.png`. **Shad rated round 2 at 7-8** (2026-12-10). Still off, all four picked: faces and gloves up close; truck and welder; snow, trees, ground; needs motion and sound (a moving clip with real sounds). **Shad, later (2026-12-10): "at worst 6.5-7.5", looks really good, but wants a 9: spend more time and research it. What he really wants: a hands-on simulation, first person with a switch to third person, where you experience being a welder's helper on a pipeline first-hand.** Shad's answers (2026-12-10): **first playable = one whole joint start to finish** (buff bevels, guide joint in on the sideboom, clamp, preheat with tiger torch, hand rods and grind stops through the root, grind the root, move the hoarding to the next joint); **controls = drag the tool with your thumb** (left thumb walks, right thumb looks; up close the right thumb moves the grinder/torch/rod on the steel, pressure and angle matter); **third person = a button to switch any time** (first person by default). Research on hands-on sim mechanics running -> `research/handson_ref.md`. So the next concept must be PLAYABLE (walk the site, do the helper jobs with your own hands), not just stills. Round 3: four builders again (crew.js, truck.js, night.js, new sound.js + clip maker).
## Round 8: the playable joint (plan approved by Shad 2026-12-10, full plan in `PLAN_PLAYABLE.md`)
New page `play/index.html` = site-concept looks + the live game's rules (free-roam phases, scoring, dialogue, career). Live `index.html` untouched until the new one beats it. Shad plays each step on his phone before the next.
- [x] Step 0. Tidy up: crew round-3 saved; washed-out hoarding fixed by eyes adjusting (exposure drops inside, in play.js); clip crewman left (clip only).
- [x] Step 1. **Shad rated walking 8+ from screenshots (2026-12-10), move on.** Built: `concepts/site/play.html` + `play/play.js` (scene code moved to `concepts/site/scene.js`, shared with the stills page). Test: `python -I tests/check_play_walk.py [--size=844x390]` (12 checks pass at both sizes). Publish: `python -I concepts/site/play/build.py` makes `out/play_index.html` + `out/play_files.json`; publish_files needs Windows backslash paths and batches of about 11-15 files; CREDITS.txt was refused, left out. Private page: https://claude.ai/artifact/NZLnF15Dz9ZW4CADXtP9Uq (slug ae93e701-e6d3-4318-9641-3675f48f884e, version 1796897352-1ee3). Ask Shad: rating for walking, the fps number top-left, anything off. Then Step 1 was on the phone (stick, look, context button, camera button, first-person gauntlets/boots, third-person body, sound, phone quality setting, fps on iPhone). Checkpoint: Shad rates walking.
- [x] Step 2. **Shad rated buffing v2 8+ (2026-12-10), on to Step 3.** History: Shad rated the first buffing 6 or less (hands looked fake, view confusing). Redone: your own crouched body's arms grip a rebuilt grinder (crew.js PLAY.bodyFx IK, crouch clip, full grip), fixed camera in front of the end at chest height, zoom 38. Published version 1796904754-7ec6, waiting for his rating.** First version notes: `concepts/site/play/buff.js`: open end inside the hoarding (scene hooks ARC_OFF, NEXT_DZ, OPEN_END, GRIFF_WAIT), tap Buff the bevel, circle the right thumb round the end, the grinder follows with weight, shine comes from 180 clean bins through a pitting pattern, sitting on clean steel heats it (straw, blue) and rounds the land, Griff judges with clock positions. View leans toward the side you're grinding. Test: `python -I tests/check_play_buff.py` (13 checks, about 10 min). Known weak spot: gauntlets with no arms (sleeves hidden, `?sleeves` shows them). Thumb-is-the-tool + buffing. Checkpoint: Shad rates the feel (make or break).
- [ ] Step 3. **CURRENT:** Guide the joint in (drawn crane signals, swing, clamp, gap).
- [ ] Step 4. Preheat (heat painting, temp stick, wind/tarps).
- [ ] Step 5. The root (Griff's poses, rod handoff + stub catch, amps by ear, grind stops).
- [ ] Step 6. Grind the root + leapfrog.
- [ ] Step 7. Whole joint, end card, X-ray, pay stub, credits. Checkpoint: Shad rates; 9 = it becomes the game.

(Older, superseded:) - [ ] P1c. **CURRENT: build the models** (7" grinder, gauntlets, pipeliner hood, tiger torch, then dually and sideboom) with the tex2 textures and fold them plus poses and sounds into concept 2. Was: pick models (a search for realistic CC0/CC-BY welder, gauntlets, hood, grinder, torch, dually, engine-drive welder, sideboom, light tower is running), then concept 2, then the plan in plan mode.
- Known concept weak spots: Griff's leather sleeves still read as bare arms, skin shows through the top of his toque, gauntlet fingers are blobby, no sound, no truck/light tower in view.

## How Shad wants to work

- Ask multiple-choice questions **one at a time**, recommended answer first.
- Plain English, short answers, no jargon. Never print big files in the terminal.
- Griff and Dylan are real people who agreed to be in the game: work gags only, no drug, divorce or personal-life jokes. Keep the phone number off the Top Gunn logo. No real brand names or logos.

## Testing (scripts are in `welders-helper/tests/`; run with `python -I`, from `welders-helper/`)

- `tests/smoke.py index.html`: loads at three screen sizes, fails on script errors.
- `tests/shot.py index.html "<js>" name`: screenshots plus a check that the step's panel fits.
- `tests/views.py index.html <prefix> joint wide grind ... [--js=enterRoot()] [--drag=520]`: 3D views at 1280x720.
- `tests/fps.py <html>...`: frame rate idle and while welding (software rendering, so only compare versions against each other).
- `tests/check_grind.py`, `tests/bot_joint.py`, `tests/check_clamp.py`: step checks. `check_grind` can overshoot on a slow run; rerun before trusting a fail.
- Research: `research/yt_search.py "<query>"`, `research/yt_story.py <id>` (timeline preview frames and thumbnails into `research/yt/`).
