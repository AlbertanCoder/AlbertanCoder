# How a pipeline welder and helper hold themselves (audit 2, 2026-12-11)

Why: Shad saw Griff's hand and stinger go through his hood on the root, other side.
These are the rules the game now follows, and the check that holds them.

## Griff (stick welder, root and hot pass, downhill)
- Top (11 to 1 o'clock): standing, bent at the hips over the joint, hood about 30 cm above the arc.
  Off hand rests on the pipe top on his own side; it never crosses his body.
- Sides (2 to 4 o'clock): crouched on his hunkers beside the joint, leaning in less.
- Bottom (5 to 7 o'clock): sinks lower (hips drop), hood tipped up under the pipe,
  stinger held underhand. Off hand on his knee.
- He stands a little along the pipe from the joint, not square on it, so his arm reaches in from the side.
- The stinger holds the rod at an angle in its jaws; the handle slopes down and out toward his
  stinger hand, never back toward his face.
- If his head gets within about 36 cm of the stinger, he leans back; if over 50 cm, he leans in.
- Side 2: he walks round and welds the other half mirrored.

## The helper (you)
- Grinders are held with both hands: one on the back of the motor, one on the side handle.
- In first person you see gloves and forearms only, coming in from the lower corners.
- Buff: the grinder sits out at the rim's edge, motor pointing away from the pipe.
- Land: you step round to the side you're grinding, so no arm crosses the pipe end.
  Same for the file.
- On the root grind you work opposite Griff, with the guard toward you.
- Hot stubs get flicked into a stub can by the welder; catching one by hand is not real
  (the game's "catch his stub" may change later).

## Code
- Griff: play/weld.js (griffTo, stance, stingDir, placeSting, poseChange).
- Shared arm solver: parts/crew.js ik2 (elbows down and out, shoulder shrug on long reaches,
  auto lean when a hand is far, deeper squat via drop).
- Helper: play/buff.js and play/land.js (grinder direction, bodyAt, see-through test ignores
  arm parts behind the camera).

## Check
- `python -I tests/check_arms.py --label=<name>`: photos and numbers for every arm, and Griff
  followed through the whole root. Flags: arm locked straight, elbow winged up, folded across
  the chest, hand or stinger in the head.
- Last run (head9): closest Griff's hand came to his head was 14 cm (a forearm passing beside
  the hood at the side 2 start; looks fine in the photos). No stinger in the head.

## Research round 2 (2026-12-11, after Shad: "he should always be looking at the weld")
Two web studies (sources below). [S] = sourced, [E] = estimate from trade knowledge; forums mostly blocked, so posture is largely [E].
- Eyes: the line of sight always hits the puddle; hood lens 25-40 cm from the arc, a little to one side of the rod and the smoke. The #1 animation mistake is the head pointing at the ground. [E]
- Top: standing, bent 40-60 deg at the hips, hood 30-40 cm above, looking 60-80 deg down; free hand on the pipe or the stinger wrist. [E]
- 1:30-3: half to deep squat, eyes drop to weld height, free forearm on the pipe or elbow on the knee. [E]
- 4-5: deep squat or one knee, head down to about the weld, looking up and in 30-45 deg; stinger wrist rolls palm-up, rod goes to perpendicular. [E]
- Bottom (pipe bottom 0.5 m): kneel or deep squat right beside the pipe, head ducked sideways under its edge, face tipped up 60-90 deg, hood 20-30 cm off. Lying on a "mud board" (wood platform) or cardboard is for low clearance: tie-ins and bell holes. [S for the mud board, E for when]
- Stinger hand creeps in from about 40 cm to about 10 cm from the arc as the rod burns (about a minute a rod). [S rod burn rate (Lincoln), E hand]
- Rod changes: stays down, flicks the rod out, stub drops, new rod in about 3-8 s. [E]
- Lead: one wrap round the forearm or draped over the shoulder, weight on the shoulder. [S weldingtipsandtricks]
- Two welders usually run a 12" joint at once on opposite sides; a solo welder does one half, walks round, does the other. [S Lincoln, welding.com]
- Hood: a close pancake hood under a hard hat. [S Pipeliners Cloud]
Sources: Lincoln pipeline welding guide; welding.com "Precision counts on pipeline welds"; Local 798 "what our work consists of"; weldingtipsandtricks.com (downhill pipe, steady hand, stinger comfort); westernweldingacademy.com; pipelinerscloud.com hoods; Dictionary of Pipeliner's Terms (mud board).

## Gaze fix (round 2)
- parts/crew.js gaze(): after the body and arms are posed, chest, neck and head turn the face at the arc, limited from the chest
  (not the feet), with an eye correction. Measured face-to-arc error through the whole root: was 20-93 deg, now 0-4 deg.
