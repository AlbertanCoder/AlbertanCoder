# Welder's Helper: pick up here

Read this first, then `NOTES.md` (the full build notes; the "Look and realism (owner decisions)" section is the current plan).
The Desktop button "Welder's Helper - Pick Up Where I Left Off.bat" opens a fresh Claude window that reads this file.

**Last saved:** 2026-12-08, late evening (Shad went to bed; the session kept working and updates this file after every step).

## Before touching anything

1. Run `ListAgents`. If a session named **"Helper simulator"** is still busy, it is the overnight session. Don't edit the same files at the same time: read this file and wait, or message it.
2. `git status` in `C:\Users\SHADHUNTER\AlbertanCoder`. The branch is `claude/focused-newton-16v91f`. Saves are local commits. **Never push.**
3. Exact resume of the long conversation, if ever needed: from `C:\Users\SHADHUNTER\AlbertanCoder` run `claude --resume c6a95f53-0757-4bbd-8844-3e1790de5207`.

## Where it stands

The game is `welders-helper/index.html` (one file, Three.js r149). It is published privately at https://claude.ai/artifact/F2psoQvk6A8HVoSyUATWX8, slug `71a13087-08c8-4b1d-a5f8-f806b3933be7`. Get the live version with `get_artifact`, run `list_files`, then `publish_files`.

Shad picked **concept 1, "Night tie-in in the hoarding"** (`concepts/look_1_night.png`). Build order, one step at a time, each checked on screen:

- [x] 1. Shelter: white pop-up canopy, orange tarps, heater and duct (done 2026-12-08, published).
- [x] 2a. Arc shadow only: Griff's shadow on the tarps while he welds; tarps glow (done 2026-12-08, published).
- [ ] **2b. Line-up clamp (CURRENT).** Shad: "Pipe clamps do not look anything like what you have in there, so you're gonna have to look for what pipe clamps actually look like." Research real external line-up clamps for 6 to 12 inch pipe (YouTube frames and pictures), show Shad what was found, then rebuild `lineClamp` in `build3D` (search `// line-up clamp`). The clamp comes off at half the root (`s.clampOn`); keep that working (`tests/check_clamp.py`).
- [ ] 3. Griff's rig stays **red** with the blue welder (Shad confirmed). Add the lead reels, rod oven, bottles, headache rack, ranch bumper and a Top Gunn decal on the door. No brand names.
- [ ] 4. People's gear. Griff: brown insulated coveralls with tape, leather welding sleeves, long tan gloves, toque under the grey hood. Helper: orange coveralls, hard hat covered in stickers with a lamp, frosted balaclava, safety glasses, long tan gloves, clear face shield that flips down for grinding.
- [ ] 5. Pipe markings (paint stripes, marker numbers, bare ends) and the right-of-way (spoil pile, snow fence, sideboom, light tower).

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
