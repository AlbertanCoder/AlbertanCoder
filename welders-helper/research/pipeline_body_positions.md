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
