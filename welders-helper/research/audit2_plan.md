# Welder's Helper: audit 2 — ready for the crew

## Context
(Approved plan for audit 2, 2026-12-11. Moved here from the session plan file on 2026-12-11 when the 'play as the welder' plan replaced it.)

Shad rated the public game 3/10 on 2026-12-11. The first audit (findings and phases 0–4 in `welders-helper/research/audit_2026-12-11.md`) fixed these, all committed locally:
- dead ends;
- the touch layer;
- tools following the thumb;
- the real cage clamp with a lever lock and hi-lo screws;
- captions and panels overlapping.

The test player now plays every job by hand, upright, with real touches. Proof so far:
- runs 11–14 of the 10-in-a-row upright proof are clean;
- the full checks pass upright and sideways on a phone.

**None of this is public yet.** The site still serves the Dec 10 build Shad rated 3/10.

Shad now wants it ready for coworkers to play on their own phones: no glitches, tools under the thumb, and **natural arm and body poses** (they look weird and awkward). He also wants the crew to **talk like an Alberta pipeline crew**. Dylan becomes a young maniac foreman whose mood swings with how well you work. Below are his 45 answers (2026-12-11) in short. The goal is 8/10 or better from Shad on his own phone before anyone else gets the link.

## Shad's answers that drive the plan
- **Arms**
  - Every character's arms get fixed: yours, Griff's, the crew's.
  - The main fault: elbows flare out or flip, and arms lock dead straight.
  - Long reaches: the body leans and steps in, so the arm keeps a bend.
  - Your own arms in job views: hands and forearms only.
  - Griff: a real pipeliner stance at the joint.
  - Crew between jobs: relaxed, arms down.
  - Shad OKs a before-and-after picture sheet before I move on.
- **Phones**
  - A mix of iPhone and Android, held upright and sideways.
  - Quality drops automatically on a slow phone.
- **Play**
  - **Length:** keep 10–15 minutes.
  - **Saving:** Continue from your last job.
  - **Difficulty:** easy to finish, hard to ace, with one score out of 100 on the end screen.
  - **Ending:** stops after the hot pass and brush, with "fill and cap coming".
  - **Sound:** the game works fully with sound off.
  - **Walking:** keep it, plus a one-tap walk when the next job is far.
  - **Learning:** by doing; a hand demo the first time each kind of control appears.
  - **Thumb tools:** stay right under the thumb, and every tool gets measured.
  - **Mistakes:** the crew calls it, you fix it, it costs score, and there's never a dead end.
  - **Lost players:** a crew nudge at 10 s, and a "Show me" button at 30 s.
- **Looks**
  - **Root grind view:** the root shows, the grinder stays small.
  - **Lever view:** looking down on the clamp top, well lit, nobody in the way.
  - **Night shift:** a work light on the job.
  - **Crew gags:** two or three per playthrough, never during a job or over the button or card.
  - **Text:** about 15% bigger, one short line per card and caption.
- **Sharing**
  - A link plus "Add to Home Screen".
  - Works offline after the first load.
  - Updates itself on the title screen, never mid-job.
  - Bug reports: coworkers text Shad a screenshot. The pause menu shows the version and job number. Nothing is collected from their phones.
  - **Pause menu:** Resume, Restart this job, Back to title, sound on/off.
- **Controls**
  - **Amps dial:** turn it with your thumb, plus the +/- buttons.
  - **Rods:** drag or tap-tap; a bigger glove target, and the can always on screen.
- **Crew voice (added after Q38)**
  - The crew should talk like an Alberta pipeline crew: stereotypical Alberta slang and accent, in fun.
  - **Griff** says "dialled" a lot ("she's dialled", "you're dialled, bud") and "give'r".
  - **Swearing:** real crew talk, f-words included.
  - **Each crew member has their own voice:**
    - Griff: dialled, give'r, proud of his welds;
    - Kurt: the fitter (clamp, hi-lo and gap calls); calm, practical, few words;
    - Smitty: dry, few words.
  - **Dylan is the foreman:** young, a complete maniac, who goes from 0 to 100 fast.
    - If you're dialled, he leaves you alone and is your best friend, poking at you in a friendly way.
    - If you suck, he rides you: he mocks you, teases you, swears more and more, freaks out, and finally fires you.
    - Firing is a gag: a full freak-out with "You're FIRED!", then a few seconds later he takes it back ("...Get back to work. Last chance.") and you play on. Firings are counted on the end screen.
    - No mood meter: you read his mood from his lines and how he acts. Good jobs cool him off.
  - **Cards and hints stay plain English.** The slang lives only in what the crew says.
  - **How often:** a crew line every job or two, rotating, so a second playthrough doesn't repeat every one.
  - **Griff and Dylan** are happy to be in the game, so no sign-off is needed.
  - **Still holds:** work gags only, with no drug, divorce, sex or personal-life jokes.
- **Before release**
  - **Realism:** a sheet of every crew line, number and the job order for Shad to mark up.
  - **Done means:**
    - all my runs are clean;
    - it goes to the public site (with Shad's OK);
    - Shad plays it on his phone and rates it 8 or better;
    - then the crew get the link.
  - **Order:** glitches and arms first, then views, then features.
  - Shad gets pictures at the big checkpoints only.

## Phases (one at a time; each ends with checks, a local commit, and the audit file and RESUME_HERE.md updated; never push)

### Phase A: finish the proof on what's built
- **Upright proof:**
  - let the running upright batch (seeds 11–20) finish;
  - any hiccup means log it, fix it, add a check for it, and restart the count at zero.
- **Then, all must be clean:**
  - 3 sideways runs (`--mode=phone`);
  - 2 computer runs (`--mode=desktop`);
  - 2 runs at an Android size (new `--mode=android`, 412x915 upright).
- **Sheets:** review every run's contact sheet by eye.
- **Old item:** chase the intermittent amps read-back error in `tests/check_play_hands.py` (the check now records the dial state when it happens).

### Phase B: arms and bodies (Shad's main ask)
Root cause, in the shared arm solver `parts/crew.js` `ik2()`:
- it bends each elbow toward wherever the elbow already was, so elbows drift, flare and flip;
- it allows reaching to 99.9% of the arm's length, so arms lock straight;
- the shoulders and torso never move.

**Fixes:**
- **`ik2()` takes an elbow direction.** The default is down, slightly out to the side and a little back, from the character's own body frame.
  - The arm is capped at about 92% of full reach, so it always keeps a bend.
  - Past that, the torso leans in (spine bones, shared helper `lean(P,target)`) before the arm straightens.
  - The clavicle lifts and rolls slightly toward high or far targets.
  - The wrist is limited to about 60° off the forearm line, so the hand never folds back.
- **`parts/hands.js` `HANDS.grip()`** passes the elbow direction through. Each tool can override it (grinder: elbows out a bit, as a real two-hand grinder hold; rod hand-off: elbow down).
- **Your own view arms:**
  - Only the forearms and gloves show, coming in from the lower corners.
  - The upper arm is hidden, or faded with the existing see-through arm fade from buff/rootgrind, when it would be on screen.
  - Applies to buff, land, rootgrind/brush, fitup carry and aim, weld rod hand-off and hotpass.
- **Griff (weld.js / hotpass.js):**
  - Pipeliner stance: kneeling or crouched at the joint, the hood down.
  - The stinger hand at the rod, the other hand braced on the pipe or on his stinger wrist, elbows tucked in.
  - He moves round the clock with the weld; no arm across the camera.
- **Crew idle (`crew.js` / `crew_jobs.js`):** relaxed poses with arms hanging, hands on hips or in pockets, and a small sway. Pointing and signalling use the same elbow-down solver.
- **Check:**
  - New `tests/check_arms.py` renders each job's arms (you, Griff, the crew), upright and sideways.
  - It measures every elbow: the angle is never above 170° (no straight-lock), the elbow is never above the shoulder unless the target is overhead, and the wrist is within the limit.
  - It also measures how much of your own view the sleeves cover (under a quarter).
- **Before and after sheet** goes to Shad. **Wait for his OK** before Phase C.

### Phase C: views, light, text
- **Root grind and brush:** the camera looks at the root over the grinder; only the wheel's edge and the glove show. Tune `CAMK` in `play/rootgrind.js`.
- **Lever lock:** the camera looks down on the clamp top (lever, eye-bolt, both halves); Kurt is moved off the line. `play/fitup.js` lever view.
- **Work light:** a spot light on each job's target in night shift (one shared helper in `play/play.js`, aimed per job like `GUIDE.spot`).
- **Text:**
  - about 15% bigger;
  - one short line per card and caption (`play/ui.js` `JOBDEF` and per-job hints);
  - the placement rules in `placeSay()` and the upright panel placement under the card are kept.
- **Crew gags:** the random gags are capped at three per run, only between jobs, never over the card or button (`play/crew_jobs.js`). Dylan's mood lines in Phase C2 replace his random firing gag.
- **Sound off:** every sound-only cue (Kurt's "snug", the lever clank, the stub tink or thunk, the welder click) gets an on-screen cue too.
- **Check:** the human player's screen read-out flags any target smaller than its minimum or covered. View sheets go to Shad as a checkpoint.

### Phase C2: crew voice (Alberta pipeline talk)
- **Research (running now: two researchers on the web)**
  - Alberta pipeline and oilpatch slang: a glossary with meanings and example lines.
  - How Alberta crews talk: speech habits, instructions, praise, chewing out, and work-only banter themes.
  - Both saved to `welders-helper/research/alberta_crew_talk.md` with sources. Terms used once only, or unconfirmed, are marked and not used.
- **Voice sheet per character** (in the same file):
  - Griff (dialled, give'r, beauty, proud of his welds);
  - Kurt (fitter, calm, practical);
  - Dylan (young maniac foreman: lines for each mood band, from best friend to fired and the take-back);
  - Smitty (dry).
  - Each gets a word list and 5–10 sample lines.
- **Dylan's mood** (new, small, in `play/crew_jobs.js`)
  - One heat value from 0 to 100, driven by the results each job already records:
    - it rises with misses, bevel hits, bangs, a hi-lo or gap left out of spec, slow jobs, and Dylan's existing "fired" triggers;
    - it falls with clean, quick jobs.
  - Lines by band:
    - 0–30: best friend, friendly ribbing;
    - 30–60: snippy;
    - 60–85: riding you, swearing;
    - 85+: freak-out, "FIRED!", then the take-back a few seconds later, which drops the heat to about 60.
  - His animation matches the band (calm stance, arms-out rant, stomping); it uses the Phase B pose solver.
  - He only speaks between jobs or after a result. He never speaks during hands-on work, and never covers the card or button.
  - The firings count goes on the end screen and into the score.
- **Rewrite every crew line** in the game in those voices: `say(...)` calls in `play/*.js`, the `crew_jobs.js` gags, and Griff's calls in `weld.js` and `hotpass.js`.
  - **Swearing:** real crew talk, f-words included.
  - **Rotation:** each spot gets 2–3 variants picked at random (seeded), so repeat plays differ.
  - **Unchanged:** cards and hints stay plain. Instructions inside crew lines stay clear ("Tight at 2, wedge 'er there" keeps the clock position).
- **Checks:**
  - A script lists every crew line by character into the realism sheet (Phase E) so Shad can mark any that sound fake.
  - The human player's caption-overlap and length checks still pass; captions stay at two lines or fewer upright.

### Phase D: features, one at a time, each re-proved with 3 clean upright runs
1. **Pause menu:** Resume, Restart this job, Back to title, sound; the version and job number shown.
2. **Continue:** progress saved on the phone (localStorage); the title screen shows "Continue from job N".
3. **Lost-player help:** a crew nudge after 10 s with no useful action (reusing the stuck timer idea from the human player), the arrow pulses, then a "Show me" button at 30 s that runs that step's demo once.
4. **First-time hand demos:** a ghost thumb shows each new kind of control the first time it appears (circle the rim, drag the lever, swipe the wedge, drag a rod). Not shown again once done.
5. **One-tap walk:** when the next spot is far (truck, skid, other side), the orange button walks you there.
6. **Score out of 100:**
   - built from the results each job already records (`PLAY.job.*`: time, hi-lo, bangs, misses, slag, root tracks);
   - one line per job on the end screen;
   - mistakes cost points and never stop you.
7. **Slow phones:** watch the frame rate and step down shadows, snow, pixel ratio and crew detail.
8. **Rods:** a bigger glove target; the can kept on screen in the root and hot-pass views.
9. **Offline, home screen and updates:**
   - check the existing `sw.js`, `manifest.webmanifest` and `version.json` flow in the public build;
   - updates apply only on the title screen;
   - an "Add to Home Screen" tip shows once.

### Phase E: sheets for Shad, then release
- **Realism sheet:** every crew line, number (amps, gap, land, hi-lo), and the job order, in one document for Shad to mark up.
- **Full proof again**, with any hiccup restarting the count:
  - 10 upright;
  - 3 sideways;
  - 2 computer;
  - 2 Android.
- **With Shad's OK:** `concepts/site/play/deploy.py` to the public site (the only push), then 3 clean upright runs against the live site.
- **Shad plays it on his phone and rates it.** At 8 or better, the crew get the link. Anything he finds becomes a new hiccup rule, and the count starts over.

## Critical files
- **Arms:**
  - `concepts/site/parts/crew.js` (`ik2`, `rotTo`, idle poses);
  - `concepts/site/parts/hands.js` (`HANDS.grip`, `place`);
  - the job pose code in `play/buff.js`, `land.js`, `rootgrind.js`, `fitup.js` (`carryHands`, `handsVis`), `weld.js`, `hotpass.js`.
- **Game:** `play/play.js` (touch, ACTS, work light, walk), `play/ui.js` (cards, captions, pause, score, continue), `play/guide.js` (spots for the light, nudges and the walk), `play/crew_jobs.js`.
- **Tests:**
  - `tests/check_play_human.py` (add the android mode and the target-size checks);
  - new `tests/check_arms.py`;
  - `tests/check_thumb.py` (extend to the lever, screws, nut, grinder, brush, rod and stub);
  - existing `check_play_full`, `check_play_hands`, `check_play_ui`, `check_play_lineup`, `check_play_buff` must keep passing.
- **Notes:** `research/audit_2026-12-11.md` gets an "Audit 2" section with every item above as a checkbox, plus `RESUME_HERE.md`.

## Verification
- Every phase:
  - `node --check` on each edited JS file (a mid-line `//` swallowed code three times; use `/* */` mid-line);
  - the phase's own check;
  - `check_play_full --mode=upright` and `--mode=phone`;
  - 3 clean human-player runs.
- **Phase A and E proofs:** `python -I tests/check_play_human.py --mode=<mode> --seed=N` in a stop-at-first-hiccup loop; contact sheets reviewed by eye.
- **Arms:** `tests/check_arms.py` numbers plus the before-and-after sheet, OK'd by Shad.
- **Live site:** 3 upright runs against the public URL after deploy.
- Before long batches: free RAM over 4 GB, and only one browser test at a time (render lock).
