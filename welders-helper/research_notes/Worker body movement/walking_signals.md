# Walking, waiting and signalling: how a winter pipeline crew moves off the tool

Written 2026-12-10 for the crew rig in `concepts/site/parts/crew.js` (Quaternius UAL skeleton: only four clips loaded, which are
Idle_Loop, Walk_Loop, Crouch_Idle_Loop and Idle_Talking_Loop) and the player's signal arm in `concepts/site/play/lineup.js`.
Tags: **[Source]** with a link, **[Field]** for common practice on Canadian winter pipeline and construction sites (no single
written source), **[Guess]** for an animator's estimate with numbers you can tune.

---

## 1. Findings

### 1.1 Walking on packed snow and ice

- **[Source]** The "penguin walk": short steps, feet flat the whole time, knees slightly bent, a slight forward bend with the body
  centred over the feet, toes pointed slightly out, and hands out of the pockets. People also spread their feet a little wider.
  https://www.kent.edu/facilitiesplanning/walk-penguin and
  https://www.scientificamerican.com/article/how-to-walk-safely-when-sidewalks-turn-icy/ (Utah State extension: bend the arms and
  keep the hands free so the forearms can catch a fall).
- **[Source]** Alberta Health: walk slowly, take small steps, point the toes out slightly, keep the head up and don't lean forward,
  keep the hands out of the pockets, and don't carry anything heavy or bulky that upsets balance.
  https://myhealth.alberta.ca/alberta/Pages/winter-walking-tips.aspx
- **[Source]** People only change how they walk when they know the ground is slick. In a lab test with an unexpected soapy floor, step
  length (about 66 cm) and speed (about 1.25 m/s) did not change. https://pmc.ncbi.nlm.nih.gov/articles/PMC2895264
  So a crew that knows the ground is icy walks the careful way all shift, every step.
- **[Field]** Crews on a packed ROW don't walk the textbook penguin walk all the time. On packed snow they walk short and
  flat-footed with a slight toe-out. They only waddle with their arms out on bare ice: polished truck tracks, the frozen
  puddle by the welding rig, or the frost on top of coated pipe.
- **[Field]** Heavy insulated coveralls or bibs and a parka keep the arms away from the body and stiffen the shoulders. The arms swing
  less, hang a little out from the sides, and the elbows stay slightly bent. The legs swing from the hip in stiff fabric, so the knees
  lift less. Steel-toe winter pac boots (Kamik/Baffin type, about 1.5 to 2 kg each) make the foot land heavily and flat, with almost
  no push off the toes.
- **[Field]** Head: in falling snow, wind or lamp glare the chin goes down and the eyes stay about 2 to 3 m ahead on the ground.
  The hard hat brim and the liner mean people turn the head and shoulders together, with very little neck turn.
- **[Guess] Numbers to drive an overlay on Walk_Loop**
  | What | Normal clip (approx.) | Packed snow | Bare ice |
  |---|---|---|---|
  | Walking speed | 1.3 m/s | 0.9 to 1.0 m/s | 0.6 to 0.7 m/s |
  | Stride (two steps) | 1.4 m | 1.0 to 1.1 m | 0.8 m |
  | Step width | 8 to 10 cm | 14 to 18 cm | 18 to 22 cm |
  | Toes turned out | 5 deg | 10 to 12 deg | 15 to 20 deg |
  | Knee bend when the foot lands | 5 deg | 12 to 15 deg | 18 to 22 deg |
  | Ankle: heel strike up / toe-off down | about 10 / 15 deg | about 4 / 6 deg | about 2 / 3 deg (flat foot) |
  | Pelvis height | 0 | 2 cm lower | 3 to 4 cm lower |
  | Forward lean of the trunk | 3 deg | 6 to 8 deg | 8 to 10 deg |
  | Arm swing at the shoulder | about 30 deg | about 15 deg | 5 to 10 deg, arms held out 15 to 25 deg |
  | Upper arm away from the side | 5 deg | 12 to 15 deg (coveralls) | 20 to 25 deg |
  | Elbow bend | 10 to 15 deg | 25 to 30 deg | 35 to 45 deg |
  | Side-to-side sway of the pelvis | 2 to 3 cm | 4 to 5 cm | 5 to 6 cm (the waddle) |
- **[Field]** Hands in pockets while walking happens, mostly on a short walk on flat packed snow from the truck. Nobody walks over
  rough ground, skids or cables with their hands in their pockets. In a game, put the hands in pockets only on the flat path between
  the trucks and the joint.

### 1.2 Pipe on skids: stepping over and going around

- **[Source]** Stringing practice: "Gaps shall be provided in the piping at appropriate intervals to permit the movement of equipment
  and access of personnel to the trench and other work areas" (INGAA CS-R-10, section 7.3.2). Pipe sits on skids with a skid crotch
  that stops it rolling. Ground crew "must avoid placing themselves under the suspended load or within potential pinch areas" (6.3).
  https://ingaa.org/wp-content/uploads/2020/05/CS-R-10_Pipe-Hauling-and-Stringing_rev1.pdf
- **[Field]** In this game the pipe centre sits at 0.66 m and its top at about 0.82 m (NPS 12 on skids), which is waist height. People
  **do not step over that**. They walk around the open end or through a gap, or, rarely, sit on it and swing the legs over. The pipe
  coating is frosty and as slick as glass. Stepping over is only normal at about knee height or lower, for example a pup on low skids
  or a single cable or hose.
- **[Field] Stepping over a low obstacle** (a cable, a hose, a skid timber) in winter gear: stop, half a step closer, look down, put
  one gloved hand on something solid if there is one, lift the near leg high, with the knee up to about hip height and the foot
  flat, then the trailing leg. The trunk leans back slightly, not forward. It takes about 1.2 to 1.6 s for a 0.3 to 0.4 m obstacle.
  Coming down, the foot lands flat and the weight goes on it slowly. **[Guess]** for the timing.
- **[Field] Crossing at waist height** (only if forced): back up to the pipe, sit on it with the hands either side of the hips, swing
  both legs over together, then slide off. It takes 3 to 4 s. Better: make the crew walk around the end, which is what they'd do.

### 1.3 Standing and waiting in the cold

- **[Source]** WorkSafeBC: "feeling cold is the most important warning sign", and the symptoms run from shivering up to loss of
  consciousness. Wind and wet clothing pull heat away. https://worksafebc.com/en/health-safety/hazards-exposures/cold-stress
- **[Field]** What people do while waiting at -20 C (mix these, never in sync):
  - **Shoulders up and forward**: the clavicles lift 3 to 5 deg and the shoulders roll in. The head drops 5 to 10 deg into the collar.
  - **Hands tucked**: crossed arms with the gloved hands jammed into the armpits (the most common), or hands in the coat or
    coverall chest or hip pockets, or hands clasped behind at the small of the back. Every 30 to 60 s or so the hands come out:
    clapping twice, rubbing the palms together for 1 to 2 s, or blowing into cupped hands (which is rare with gloves on).
  - **Stamping**: 2 to 4 quick stamps, alternating feet, about 2 to 3 per second, with the foot lifted 5 to 10 cm, every 20 to
    40 s. Or rising up on the toes and dropping back on the heels twice.
  - **Weight shift**: from foot to foot every 4 to 8 s, more often than in a warm idle.
  - **Turning the back to the wind**: the whole body turns, not just the head.
  - **Breath fog**: one puff per exhale, about every 4 to 5 s at rest and every 2 to 2.5 s after walking or a lift. Talking puts
    out short puffs in time with the words.
  - **Wiping**: a gloved hand wipes the nose or the safety glasses every few minutes.
- **[Field]** Standing stance: feet shoulder width or wider, toes out, knees soft, never locked (ice). People lean on things a lot: a
  hip against the tailgate, a forearm on the pipe, a boot up on a skid timber.

### 1.4 Crane and sideboom hand signals

**Which chart applies.** A sideboom (pipelayer) is covered by **ASME B30.14 (Side Boom Tractors)**, which has its own chart.
OSHA 1926.1440 brings it in for the US. The chart isn't free online. The free sources below give the standard mobile-crane
signals (ASME B30.5, OSHA Subpart CC Appendix A, and CCOHS for Canada). **Key point: a sideboom cannot swing.** The boom is pinned to
the side of the tractor. The load moves **in and out by booming up or down**, **up and down on the hook**, and **along the line by
travelling the tractor**. So the signals a sideboom actually uses are **hoist, lower, boom up, boom down, travel, stop, emergency
stop, move slowly and dog everything**.
- **[Source]** Side-boom course: hoist up "forearm vertical, forefinger pointing up, rotate hand". Lower load "arm extended down,
  forefinger pointing down, rotate hand". Boom up "arm extended, fingers closed, thumb pointing up". Boom down "arm extended, fingers
  closed, thumb pointing down". Stop "arm extended, palm down, move arm back and forth". Emergency stop "both arms extended, palms
  down, move rapidly". Only one person signals, but anyone can give an emergency stop. Never carry loads over people.
  https://alilms-com.pages.dev/courses/side-boom-tractor-basics/lesson-07-operations
- **[Source]** OSHA 1926 Subpart CC Appendix A (the US standard method):
  https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926SubpartCCAppA
  - HOIST: upper arm out to the side, forearm and index finger pointing straight up, the hand and finger make small circles.
  - LOWER: arm and index finger pointing down, the hand makes small circles.
  - RAISE BOOM: arm extended horizontally to the side, thumb up, other fingers closed.
  - LOWER BOOM: arm extended horizontally to the side, thumb down, other fingers closed.
  - RAISE BOOM AND LOWER LOAD: arm out with the thumb up, opening and closing the fingers for as long as the load should move.
    LOWER BOOM AND RAISE LOAD is the same with the thumb down. These are useful for a sideboom, which booms and hooks together.
  - SWING: arm extended horizontally, index finger pointing the way the boom should swing (not used on a sideboom).
  - STOP: arm extended horizontally to the side, palm down, arm swung back and forth.
  - EMERGENCY STOP: both arms extended horizontally to the sides, palms down, swung back and forth.
  - TRAVEL: all fingers up, arm extended horizontally, pushed out and back toward the direction of travel.
  - MOVE SLOWLY: one hand held still in front of the hand giving the signal.
  - DOG EVERYTHING: hands held together at waist level.
  - USE MAIN HOIST: tap the top of the head, then give the signal.
- **[Source]** CCOHS (the Canadian chart, matching CSA Z150 and the Alberta OHS Code s.71 / s.191 practice):
  https://www.ccohs.ca/oshanswers/safety_haz/materials_handling/signals.html
  - Hoist: "With forearm vertical, forefinger pointing up, move the hand in a small horizontal circle."
  - Lower: "With an arm extended downward, forefinger pointing down, move the hand in small horizontal circles."
  - Raise boom / lower boom: "Arm extended, fingers closed, thumb pointing upward" or "downward".
  - **Stop: "Arm extended, palm down, hold the position rigidly."** (Canada: stop is held still, not waved.)
  - **Emergency stop: "Arm extended, palm down, move the hand rapidly right and left."**
  - Dog everything: "Clasp hands in front of the body" (meaning pause).
  - Move slowly: the other hand held still in front of the signalling hand.
  - Rules: the operator takes signals from one signaller only, **except STOP, which he obeys from anyone**. The signaller wears
    hi-vis, stays in the operator's clear view, keeps a clear view of the load, keeps people out of the area and **does no other
    work while signalling**.
- **[Source]** Alberta OHS Code Part 6: one designated signaller at a time, and the operator must take a STOP from anyone.
  https://search-ohs-laws.alberta.ca/legislation/occupational-health-and-safety-code/part-6-cranes-hoists-and-lifting-devices/
- **[Field / Guess] Animator detail for each signal** (right arm unless noted; either arm is legal, and most use the dominant arm):
  | Signal | Upper arm | Forearm and hand | Fingers | Motion | Held or repeated |
  |---|---|---|---|---|---|
  | Hoist | Out to the side about 60 to 80 deg from the body, elbow at or just below shoulder height | Forearm vertical, hand 25 to 35 cm above the shoulder and 25 to 35 cm out to the side | Index straight up, the rest in a fist | The hand draws horizontal circles 8 to 12 cm across at about 1.5 to 2 per second, mostly from the wrist and forearm | Repeated for as long as the load should go up. Bigger and faster circles mean faster |
  | Lower | Straight down and 15 to 25 deg out from the side, a little forward | Straight elbow | Index pointing at the ground | The same small horizontal circles at the hand | Repeated |
  | Boom up (load comes in toward the tractor) | Straight out to the side at shoulder height, horizontal | Straight elbow | Fist, thumb up | None. The arm stays still (some signallers pump the thumb a little to say "keep going") | Held |
  | Boom down (load goes out) | The same | The same | Fist, thumb down | None | Held |
  | Stop (Canada) | Straight out to the side, horizontal | Straight elbow, palm down | Flat hand, fingers together | **Held rigid** | Held. Snap into it quickly, in about 0.2 s |
  | Stop (US/ASME) | The same | The same | The same | The whole arm swings slowly forward and back about 30 deg about the shoulder, about 1 per second | Repeated |
  | Emergency stop | Canada: one arm, palm down, the hand flaps fast side to side (about 3 to 4 per second). US: both arms out to the sides, palms down, swept fast | | Flat hands | Fast and large | Repeated until it stops |
  | Travel (the tractor creeps along the line) | Out horizontally toward the direction to go | The hand pushes out and back about 20 to 30 cm, palm facing the way to go, fingers up | Open hand | About 1 per second | Repeated |
  | Move slowly | The other hand held flat and still, a few cm in front of the signalling hand (for example, palm over the hoist finger) | | | | Held with the other signal |
  | Dog everything | Both hands clasped in front at belt height | | | | Held |
  Gloves: with thick winter gloves the shape has to be **exaggerated**: the index finger fully straight, the thumb fully out, the
  arm fully straight. Signals are given **facing the operator**, standing still, and big enough to read from 15 to 30 m. Between
  signals the arm drops to the side or the hand rests on the thigh. Signallers don't keep the arm half up.
- **[Field]** Timing: the operator reacts about 0.3 to 0.7 s after the signal changes (the game uses LAG 0.3, which is fine). A
  signaller usually goes straight to STOP for a beat between opposite movements (hoist, then stop, then lower), and does not flip
  directly from one to the other.

### 1.5 The sideboom operator in the cab

- **[Source]** Cat PL72/PL83/PL87: the boom, hook and counterweight are all on **one right-hand joystick**: forward lowers the hook,
  back raises the hook, left lowers the boom, right raises the boom, and a thumb rocker works the counterweight. Steering and
  transmission are on the left (a single tiller), with two brake pedals.
  https://www.zeppelin-cat.de/content/dam/zeppelin/baumaschinen/downloads/datenblaetter/dozer,-grader/cat-rohrverleger/Datenblatt_Cat_PL87-Englisch.pdf
  (via the search summary), https://www.equipmentworld.com/caterpillar-intros-pl72-pl83-pl87-pipelayers-with-more-lifting-power-stability-and-a-refreshed-cab-photos/
- **[Field]** Older sideboom tractors (Cat 572/583/594 types, still common on Alberta spreads) have a row of upright levers for the
  boom and hook winches plus brakes. The operator works them with the right hand and sometimes the left. Either way the
  movements are **small**: 2 to 6 cm at the knob, eased in and out, never banged. The forearm rests on the armrest and the wrist
  does the work.
- **[Field]** The boom is on the left side on Cat pipelayers, so the operator's head is turned toward the boom side and the
  signaller nearly all the time, about 60 to 90 deg. He often leans toward that window, with the left shoulder down and the
  door open in mild weather. His eyes switch between the signaller and the hook. On a long lift he sits still, with almost no body
  movement apart from the head.

### 1.6 Carrying tools

- **[Source]** OSHA hand and power tools: "Never carry a tool by the cord or hose", keep cords away from sharp edges, and disconnect
  the tool when it isn't in use. https://www.osha.gov/sites/default/files/publications/osha3080.pdf
- **[Field] Grinder (4.5 in or 7 in)**: carried by the body or the side handle in the dominant hand, disc pointing down and
  outward, away from the leg, with the arm almost straight. The cord is either trailing back to the welding rig (plugged into the rig's
  power), or coiled in 3 or 4 loops of about 40 cm hung over the other forearm or shoulder. While grinding at the joint, helpers
  throw the cord **over the shoulder** behind them so it stays off the bevel and out of the disc.
- **[Field] Preheat torch (rosebud or wand on a propane hose)**: wand in the right hand at about the balance point, nozzle pointing
  forward and down at about 45 deg, away from the body and boots. The hose goes over the left forearm in a loop or two, or trails
  back to the bottle. Short moves are made with it lit, nozzle down and pointed away from people. A long walk with it
  lit is unusual.
- **[Field] Rod can (portable electrode oven, about 5 to 8 kg with rods)**: carried by the top bail like a lunch pail, arm straight
  down at the side, with the body leaning 3 to 5 deg the other way. The welder's own can sits on the skid or ground by the joint, often
  plugged into the rig. Cans are also carried two at a time, one in each hand.
- **[Field] External line-up clamp (NPS 12 cage or chain type, about 20 to 35 kg)**: carried in front with both hands, close to the
  belly (hands on the bars, forearms tucked, elbows bent about 90 deg) and with a short, stiffer step. Or carried on one shoulder with
  the hand steadying it. On bigger pipe it is a two-man carry, or it gets hung on the sideboom. The body leans back slightly for a
  load carried in front.
- **[Field] General rule**: anything carried takes the arm swing away on that side. A heavy load on one side makes the person lean
  the other way and shortens the stride on that side.

### 1.7 Talking in a group

- **[Source]** Proxemics: personal distance is about 0.45 to 1.2 m and social distance about 1.2 to 3.7 m (Hall).
  https://en.wikipedia.org/wiki/Proxemics. Small standing groups form a ring or horseshoe that everyone faces into, which Kendon
  calls the "F-formation". https://en.wikipedia.org/wiki/F-formation
- **[Field]** On a noisy, cold site the ring closes up to **0.9 to 1.3 m** between people (generators and hoods), with the bodies
  angled 30 to 60 deg into a shared centre, not square face to face. In a ring of three or four, one side is usually left open toward
  the work or the foreman's truck. Shoulders are hunched and arms crossed or hands in pockets. The person talking frees one hand
  and gestures with it, pointing at the pipe or the sideboom with the whole arm or a chin jerk. Listeners nod, spit, stamp, and look
  away at the work every few seconds. Laughter makes the shoulders bounce and the head go back. Breath puffs show who is talking.
- **[Field]** When the foreman walks up, the group opens a space for him and turns about 30 deg toward him, and someone usually
  steps back half a step.

### 1.8 The foreman walking the line

- **[Field]** He spends most of the day in the pickup and gets out to walk short stretches (20 to 100 m). His walk is slower than the
  hands' (about 0.9 m/s), head up and turning, scanning the joint, the crew, the equipment and back down the line. He walks
  hands in the coat pockets or with one hand holding the radio at chest height. He stops often, and when he stops: weight on one
  leg, arms crossed or hands on the hips, chin up. He points with a whole straight arm or a two-finger point, and talks to the radio
  with his head tilted down to it. He walks the **work side** of the pipe, outside the swing of any lift, and never walks under a load.
- **[Guess]** For Dylan, who is a caricature: a faster, stiffer, heel-heavy stomp (stride 1.2 m, little knee bend, arms swinging
  hard and wide, chest forward), which plays as funny next to the careful flat-footed crew.

---

## 2. In the game now

Looked at: `scratchpad/all_{day,night}_844_*.png`, `all_night_390_*.png`, `prev_walkup.png`, `prev_side.png` and
`scratchpad/agents/crew/*.png`. I didn't run the game, so the motion itself wasn't seen, only stills plus the code.

### What it looks like now

1. **The signal pad says SWING, but a sideboom can't swing.** In `lineup.js` the left/right buttons move the hook along world x, which
   is toward and away from the tractor. `sideboom.js` even calls this "it moves (boom, hoist)". In the real job that is **BOOM UP / BOOM
   DOWN**, given with a **fist and thumb up or down, arm held straight out and still**. The player's arm currently points along world
   X (`new THREE.Vector3(dir*.58,.06,0)`), not relative to the body, so it can point forward or backward depending on which way you face.
2. **Signal hand shapes are missing.** `armSignal()` only moves the hand with IK. There is no pointing index for hoist and lower, no
   thumb for boom, and no flat palm-down hand for stop. With gloves on, the hand shape is half of what makes the signal readable.
3. **The hoist arm goes straight overhead** (target 0.5 m above the shoulder, only 0.08 m to the side). The standard has the
   **upper arm out to the side and the forearm vertical**. **Lower** points forward-down (0.30 m forward), when it should be straight down and a little to the side.
   **Stop** waves side to side at 9 rad/s with the arm forward. That is the Canadian **emergency stop**. The Canadian stop is held rigid.
4. **Moose (the stabber) folds right over the pipe** (`low_3c_lined.png`): the trunk is bent about 60 to 70 deg, the head is down at
   the pipe, and one foot is off the ground. In `high_3d_moose_close.png` his gloves are clasped across his belly instead of on the
   steel, which happens to be the **"dog everything" (pause)** signal. In `high_3b_signal_ov.png` he stands at the joint end right in
   the pinch zone between the hanging joint and the pipe end.
5. **The crew crowds the signaller**: in `all_day_844_4signal.png` and `low_3_signal_game.png` two people stand on either side of the
   camera and fill about 40% of the view during the lift. Real crews stand well back from a live lift (3 to 5 m), off to the side,
   and never between the signaller and the operator's line of sight. Only the stabber is at the joint.
6. **The walking is a summer walk.** It is Quaternius Walk_Loop at full stride, with heel-toe roll, full arm swing and the arms close to
   the body. Nothing in `jobFrame`/`walkFrame` adds the cold or ice. The waiting crew (`all_*_3crew.png`, `dylan_storm.png`) use the
   stock Idle_Loop: shoulders square, arms hanging straight, at ease. There is no stamping, no hands in armpits and no turning from the
   wind. `lifeFrame` adds breathing and a 0.05 rad clavicle hunch, which is too small to see at game distance.
7. **Shayne in the cab** (`cab_side.png`, `high_2b_cab.png`): almost black, so his hands can't be seen. In code both hands are on
   two levers 0.8 m apart (`stepShayne`), and the left one is labelled "swing". A modern pipelayer uses one right-hand joystick.
8. **Talkers** (`talk1`/`talk2`): two people 1.0 m apart in the stills, which is good. On the play page `rusty` stays in the talking
   clip alone.

### Fixes, most important first

1. **Make the lateral signal BOOM, not SWING** (`lineup.js`). Rename the pad buttons to `BOOM UP` (the load comes in toward the tractor)
   and `BOOM DOWN` (the load goes out), and the operator chip to "BOOMING UP/DOWN". Arm: `_t = shoulder + side*0.62 + up*0.02` (the
   side axis is the body's own side, from `S.yaw`, never world X), held still with no wobble. Right hand in a fist, thumb straight
   up or down. Have `stepShayne` drive the boom from the same right joystick (right = boom up, left = boom down, forward/back = hook)
   and let the left hand rest on the tiller.
2. **Real signal hand shapes and arm geometry** (`armSignal`, plus a small `SIGHAND` table of finger quaternions built from the
   existing `P.grip` fist):
   - Hoist: elbow target = shoulder + side*0.28 (about at shoulder height); hand = shoulder + side*0.30 + up*0.32. Circle the hand target
     on the horizontal plane with radius 0.05 at about 10 rad/s (t*10). Fist with the index straight up.
   - Lower: hand = shoulder + side*0.18 + up*-0.58, the same circles, index pointing down.
   - Stop: hand = shoulder + side*0.62, palm down, all fingers straight, **no motion**. Ease in quickly (k = 1-exp(-dt*20)).
   - Emergency stop (new: a double-tap or long press on STOP): the same pose with the hand flapping ±0.10 at about 22 rad/s, or
     both arms out (US style).
   - Drop the arm to the side when nothing is held (this works already through `armW`).
3. **Fix Moose's stabbing posture and spot** (`crew_jobs.js stepMoose`, `crew.js handsFrame`): limit `lean` to 0.25 rad and take
   the bend mostly at the **pelvis/hips, with the knees bent 15 to 20 deg**, not in the spine. Keep the head up and looking at the gap
   (`lookAt` the joint end, not the ground). Hands: right glove on top of the joint about 0.6 m back from the bevel, left about 0.5 m
   behind that, so the hands are about 0.5 m apart **along the pipe**. Give the IK an elbow pole pointing out and down so the forearms can
   never cross. Keep his feet planted (repin before reaching). Stand him **beside** the joint, 0.6 to 0.8 m back from its end, never in
   line with the gap.
4. **Clear the crew out of the lift** (`crew_jobs.js enter('ready')`/`lineup`): while `__L.G.on`, send everyone except Moose (and
   Kurt only once the ends touch) to 3 to 5 m off to the side, on the side away from the boom, standing in a loose ring of two or three
   facing the joint. Check the camera: no crew within about 1.5 m of `STAND` (2.1, 1.0), and nobody on the straight line from the
   signaller to Shayne's cab. Moose's "Hold 'er there!" line is fine as chatter, but he shouldn't be seen giving signals.
5. **Winter walk overlay** (in `jobFrame` and `walkFrame` after `sample(A.walk,...)`, plus `meFrame` for the player's body):
   - Playback: the speed factor `P.wsp` stays tied to the clip, but scale the leg swing down so the stride is about 0.72× the clip's
     and the movement speed about 0.75× (about 0.95 m/s), so the feet still plant.
   - Per frame, with weight `wg`: thigh flexion ×0.75, extra knee flexion of 0.2 rad through the stance phase, ankle pitch toward the
     clip's value ×0.4 (flat foot), feet yawed outward 0.18 rad, foot targets pushed 0.04 m outward (a wider base), pelvis down 0.025 m,
     spine_01 tipped forward 0.1 rad, pelvis side sway ×1.6.
   - Arms: shoulder swing ×0.5, upperarm abduction +0.22 rad (coverall bulk), extra elbow bend 0.35 rad.
   - Head down 0.12 rad while walking (eyes on the ground ahead) and back up when he stops.
   - Optional "bare ice" patches (the rig puddle, truck tracks): the arms go out to 0.4 rad abduction and the stride drops to 0.55×.
6. **A cold idle layer** (in `lifeFrame`, applied when `still`): clavicle lift up to 0.08 rad and roll forward 0.06 rad, head down
   0.1 rad. A per-person state machine picks from: arms-crossed with the hands in the armpits (IK the hands to the opposite armpit:
   `spine_03` ± side*0.14, up 0.05, forward 0.12), hands in the hip pockets, or hands behind the back. Swap every 20 to 60 s.
   Stamp 3 times (the foot unpinned and lifted 0.07 m, 0.35 s each) every 20 to 40 s, and clap or rub the gloves every 30 to 60 s.
   The person holds their place (feet pinned) between these.
7. **Tools in hand** (when someone fetches a tool): the grinder in the right hand with the disc pointing down and out, a cord curve to
   the rig or 3 loops over the left forearm; the torch wand at 45 deg nozzle-down with the hose over the left forearm; the rod can by
   the bail with the arm straight and a 4 deg lean the other way; the clamp in a two-hand belly carry with the stride ×0.8. No arm swing
   on the side holding something.
8. **Dylan's walk**: keep it a caricature, but give it its own overlay (stride ×1.1, arm swing ×1.4, chest out 0.08 rad), so it plays
   against the crew's careful flat-footed walk. When he stops: arms crossed or hands on hips, weight on one leg.
9. **Nobody crosses the pipe in a straight line.** Any `go()` path that crosses x = 0 (the pipe line) inside the string should be
   sent around the open end, because the pipe top is at 0.82 m. Add a check in `P.go` that inserts the end-of-pipe point.
10. **Shayne**: light his face and hands a little (a dim cab light), turn his head to the signaller about 70 deg, and keep the right hand on one
    joystick with 2 to 4 cm moves. Left hand still on the tiller or on his knee.

### Bones touched by these fixes
`pelvis`, `spine_01..03`, `neck_01`, `Head`, `clavicle_l/r`, `upperarm_l/r`, `lowerarm_l/r`, `hand_l/r`, `thigh_l/r`, `calf_l/r`,
`foot_l/r`, finger chains `index/middle/ring/pinky/thumb_01..03_l/r`. All of these exist in the UAL rig used by `crew.js`.
