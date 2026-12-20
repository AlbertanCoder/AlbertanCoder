# Step 9: the parked jobs, root cause first (19 Dec, night)

Shad's step (ROADMAP Chapter 1 job 3, step 9) and his standing rule (CLAUDE.md, "Under 8: work it out backwards from the 8"). Five read-only investigators, one per group, wrote the full notes, each following the rule: the 8 as traits, the gaps, the why-chain, the real thing, are these the right questions, the smallest change with a predicted score, how to test it:
- `parked_rootcause/light_lens_pool.md`: light from heat, a real lens, the arc and pool (M2 and M5), the engine's root through the lens (C1), the bead cooling (M8 job 1)
- `parked_rootcause/spatter_smoke.md`: the spatter (M4), the smoke (M7)
- `parked_rootcause/finished_root.md`: the root's outside (M8 job 4), its inside (M8 job 3), the keyhole (M5)
- `parked_rootcause/game_bottom.md`: the bottom of the pipe, the kneeling view, Griff's ducked body, the wire wheel
- `parked_rootcause/sound.md`: the arc's sound (M6)
- Their measuring probes: `parked_rootcause/tools/` (README says which is which).

The scores below are the investigators' predictions, not yet tried. Each retry checks its prediction and writes it into the job's note: the questions asked, the cause found, what changed and why, predicted and judged scores, the pictures.

## The shared causes (fix once, regrade everything they touch)
1. **References that don't show the thing graded, or show a different thing.** The outside was graded against a flush root on thin plate; a pipe root really sits 2.6 to 3.5 mm deep in this wall (Shad was right). The spatter's real panel had four frames with no streaks in them; full-size frames from the same video do show streaks matching ours in length and brightness. The lens job's "shades 9 to 13" were one video's camera exposure changing. The main lens reference is probably an uphill 6G root; the game welds downhill (i7lxXL1ydFA at 80 and 95 s is downhill). Three of the four bottom-of-pipe jobs had no real picture beside them at all.
2. **Our pictures aren't a camera's, and every reference is.** The exposure is metered before the clipping, so the arc drags the frame dark and nothing clips white; the final curve is a film curve, reaching full white only at about 12 times white; the lab's camera sits 35 mm from the arc with a 30 degree lens (a hood camera is 300 to 400 mm back on a narrow lens); several tries graded an eye render against camera footage.
3. **The wrong view.** The smoke was seen from straight down the plume (a veil); the bead cooling from where the rod hides the pool.
4. **The arc's physics is borrowed from TIG.** Its light is a hand-tuned Gaussian (soft-edged, wider than the rod, wrapping round it: a long C with tails, not a crescent); its push is 100 to 300 Pa over 1.46 mm and acts only on top surfaces. A 6010's is about 2 to 2.5 mN over about 0.7 mm and pushes on the keyhole's back wall. With the underside held only by the liquid's weight (about 230 Pa), the inside bead stands 0.2 to 0.35 mm (real about 1 mm) and no keyhole opens.
5. **The sound's in-between is smooth noise.** Real roots crackle even between the big pops (the 6010's coating gas bursting the drops: the bacon); ours is hiss there. The measures checked colour, not texture.
6. **Technique:** every parked job's four tries polished the same knob. Every retry now has to change the approach.

## Each job: cause, smallest change, predicted score
- **Wire wheel (7.5).** Missing reference and guessed speeds: flakes drawn as crisp slow sprites (a real rim runs 45 to 59 m/s), dust as round specks, the bead a flat bright stripe. Change: flakes as streaks at 8 to 30 m/s, dust as soft puffs, ripple bumps on the bead and less brightness, against a real frame (`research/yt_watch.py`). Predicted 8 to 8.5.
- **Root's outside, M8 job 4 (3). Retried 20 Dec (9a): 3, 4, 3, 3, parked again at 4; blockers in `parked_rootcause/finished_root.md`.** Wrong reference. Change: a pipe-groove reference (BA_I2H5zUHg_0413, or a frame from WeldTube's 6 inch root) with the camera matched to its view; no code. Predicted 5; flattened spatter 6. An 8 needs about three more jobs: a flat or crowned face (ours is 1.3 mm concave), bright ground bevel walls, glassy slag.
- **Spatter, M4 (3).** Wrong reference, judge measuring the wrong thing. Change: regrade try 4 against full-size frames that show streaks. Predicted 5; streaks starting pale (the arc mirrored in each drop) 6; bursts and forks from the pool's edge 7. An 8 needs the crescent and pool (shared 2 and 4), or a crop that leaves them out.
- **Smoke, M7 (4). Retried 20 Dec (9a): 3, 2, 2, 2, parked again at 2; the flame now one merged plume, blocked by its missing heat loss, its length and the camera (`parked_rootcause/spatter_smoke.md`, "Try 4").** Wrong view. Change: settings only, the reference's side view (`el=`, `az=`) and `spat=0`. Predicted 5; parcels lit without the warm flame share, threads along the flow, 6. An 8 needs the crescent and pool, or a wide view with the coating's orange flame (not built).
- **Light from heat (6; Shad 6 to 7.5).** The arc's soft Gaussian column and the film curve. Change: the camera model (shared 2), then a column with a steep edge (shared 4). Predicted judge 7, Shad about 8; "liquidness" needs glints, graded as a clip.
- **A real lens and eye (3).** The judge measuring the wrong thing (one video's exposure taken as shades), and the arc wrongly setting the eye's adjustment (it is tiny; it saturates its own spot). Change: judge against the doc's shade table; let the arc count as at most white when the eye adjusts. Predicted 7; an 8 only from Shad's memory of his hood.
- **The arc and pool, M2 and M5 (5), with C1 (6) merged into it.** The column wider than the rod, the arc reflected in grid-sized facets, slag cells as dots, an eye graded against a camera. Change: three lab renders with existing switches to find what draws the tails, then shared 2 and 4. Predicted 6.5 to 7; an 8 once the pool shows small moving glints, and C1 needs the keyhole notch.
- **The bead cooling, M8 job 1 (3).** Wrong view first, then the camera model and grid limits. Change: the reference's view (rod tip just ahead of the pool), the camera model, the strip's hard edges darkened. Predicted 5 to 6; the hot slag as one smooth film 7; an 8 needs the pool's look above.
- **The sound, M6 (Shad 4 to 5; try 1 waits on his grade).** Wrong model (bursts turned into smooth noise), let through by the measures. Change: in `arcvoice.js` only, separate micro-bursts of widely spread sizes with about a 1 ms body; four texture measures in `tests/sound_ear.py` (sizzle 1.1 to 2.3, medium pops 190 to 295 a second, body 1.1 to 2 ms, the roar's spikiness -0.3 to 0.2). Predicted 6 to 7. An 8 needs the steady gas roar through the keyhole and the tone set by Shad. Test: unlabelled clips at matched loudness, two real roots hidden among them, on earbuds.
- **Root's inside, M8 job 3 (4).** Wrong physics (the underside held only by the liquid's weight). Change: the settings (bridge on, wetting only melted steel, a real root's 2 mm/s), the pool's own surface pressure on the underside (once the top is flat or crowned), then the arc push below. Predicted 4 to 5; 6 to 7 and then 8 need the keyhole.
- **The keyhole, M5.** Wrong model and an engine limit (columns have no side faces to push on). Change: one switch for a 6010-sized push on the keyhole's back wall, with the bridge and sheet switches and melted-only wetting, at 2 mm/s; first test with a hole already open (`tests/keyhole_trace.js`), then from cold. Predicted: a flickering keyhole 1.5 to 2.5 mm long, through-share 0.15 to 0.4; about even odds.
- **The bottom of the pipe (5).** The judge graded the arc's look while tries 2 to 4 changed the remote and the views; the flame is a flat card. Change: a torn two-lobed flame lying along the joint, the glare core cut to a rod's width, glove and stinger shown. Predicted 6.5 to 7; an 8 needs the twin's look in the game.
- **The kneeling view (6.5).** Overtaken by f6570c5; merge into the bottom of the pipe. Change: glove and stinger at any rod length (`hood.js` hides them until 20 cm of rod is left). Predicted 7 to 7.5; an 8 needs Shad's answer below.
- **Griff's ducked body (6.5).** Wrong model: the kneel is a crouch clip whose chest faces about 80 degrees down, so no head turn can look up. Change: an on-his-back pose (the library's unused Death01 last frame: head 0.17 m, face 64 degrees up). Predicted about 8; waits on Shad's answer below.

## The retry order
- 9a. Reference and view regrades, no engine code: the root's outside, the spatter, the smoke.
- 9b. The wire wheel.
- 9c. The camera model (shared 2); regrade light from heat, the arc and pool (with C1), the lens (against the shade table) and the bead cooling (in the reference's view).
- 9d. The arc's column with a hard edge (shared 4); regrade the same.
- 9e. The sound's micro-bursts and texture measures; unlabelled clips for Shad.
- 9f. The engine: settings, the underside's pressure, the arc's push on the keyhole; then regrade the root's inside.
- 9g. The bottom of the pipe, the kneeling view and Griff: glove and stinger now; the body once Shad answers.
Each job gets up to 4 new tries, judged as strictly. Still under 8: the note says exactly what blocks it and what it would take.

## For Shad in the morning
1. Under the pipe: how high is the pipe's bottom off the snow, and at 6 o'clock does the welder kneel with his head under it or lie on his back?
2. The lens: should the look through the hood match a hood camera (every reference is one) or his own eye's memory?
3. Still open: his grade of the sound's try 1 (`concepts/site/out/sound/sound_rework_try1.mp4`).
