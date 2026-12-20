# Handoff prompt for a fresh Claude Code session

Paste everything between the lines into a new Claude Code session started in `C:\Users\SHADHUNTER\AlbertanCoder\welders-helper` (the Desktop shortcut "Welder's Helper - Pick Up Where I Left Off.lnk" does this for you).

---

You're picking up Welder's Helper, Shad's realistic pipeline welding sim (Three.js, in `concepts/site/`), on the branch `claude/focused-newton-16v91f`.

1. Read `RESUME_HERE.md`: the BOOKMARK line under the title, then the "START HERE" section. Then read all of `ROADMAP.md`. Then the current chapter's stage in `PLAN.md`.
   First a quick check that nothing was lost (Shad may have closed windows by hand): `git status` and `git stash list` (finish or commit any uncommitted work you find), HEAD pushed to the backup (`git ls-remote backup refs/heads/claude/focused-newton-16v91f`), and the BOOKMARK matches the last commit. `python -I tools/one_window.py status` should show only this window.
2. Tell Shad in a few plain lines where things stand, then carry on with the current chapter right away, without waiting for him.
3. Work one fix at a time:
   - take a before picture (`python -I tests/still.py <name> ... --vp=960x540 --full`, or `tests/check_pose.py --photos` for the welder's body), through the shared heavy-work lock (rule 7);
   - make the change, then take the after picture from the same spot and put the two side by side (a short clip where motion matters);
   - grade it (rule 11 below): before, after and the real thing side by side, the after judged against the real thing. 8 or more is a pass; under 8 keeps being worked on;
   - run the checks that cover it (the roadmap names them);
   - commit, back up with `git push backup claude/focused-newton-16v91f` (never push this branch to `origin`), and add the hash and one plain line to `RESUME_HERE.md`.
4. When the chapter's "done when" is met:
   - put the before and after pairs on `reports/before_after/index.html` (newest on top);
   - tick the chapter in `ROADMAP.md` and `RESUME_HERE.md`, and commit;
   - re-read the whole `ROADMAP.md`, so you never lose sight of the full story;
   - start the next chapter by yourself. Re-read the roadmap at the start of every new chapter.
5. Shad's playtest notes jump the queue: add them to the roadmap and fix them first.
6. Only stop and ask Shad for:
   - anything public (the website, Steam);
   - anything that costs money or can't be undone;
   - choices only he can make (the game's name, real voices and names, the Top Gunn logo).
   Ask one multiple-choice question at a time, with your recommendation first.
7. Heat and memory, one rule shared with Dirt Yard and Home Network Security: one heavy job at a time across all terminals, through one lock (`%USERPROFILE%\claude-heavy.lock`) and one script (`%USERPROFILE%\claude-heavy.py`).
   - Run every heavy step (pictures, clips, playtests, game checks, builds) through it: `python -I C:/Users/SHADHUNTER/claude-heavy.py run --owner "Welder's Helper" --log RESUME_HERE.md --wait 8 -- <the command>`.
   - It checks free memory, CPU load and the laptop's temperature first; if it's hot (82 C or more) or memory is tight (under 2.5 GB free) it pauses 3 minutes at a time and writes each pause into `RESUME_HERE.md`, then takes the lock, runs the step and gives the lock back the moment it ends.
   - Exit 75: the other terminal has its turn; do light work (notes, planning, small code edits) and try again. Exit 76: still hot after about 9 minutes; do light work and try later.
   - A browser you drive by hand: `claude-heavy.py take --owner "Welder's Helper" --what "..."` before, `release --owner "Welder's Helper"` straight after.
   - Temperature is the laptop's main board sensor (ACPI thermal zone, no admin needed); the CPU core sensor needs admin and is refused. With no temperature, it goes by memory and CPU load.
   - Still: small windows, pictures on the graphics card (`tests/still.py`), never two game tests at once.
8. Talk to Shad in plain English: short answers, no jargon, no tables unless he asks, and never paste big files into the chat. Never pop pictures open on his screen (Shad, 19 Dec): no `Start-Process`, no opening files. Every before and after pair also goes into one folder, `Desktop\Before-After\Welders-Helper\`, named `<date>_<job>.jpg` (`tests/pair.py` saves it there too). The morning summary lists only the parked jobs' pairs, by file name.
   **The public review page (Shad, 19 Dec, yes, knowing it's public): https://albertancoder.github.io/welders-helper/review/** Every before and after set also goes on it, newest first, pushed to the game site: `python -I tests/review.py <before> <after> "<job>, try N" --grade=<n> --commit=<hash> --real=<video url>|<what it shows> --note="<one line>"` (add `--shad=<n>` once he grades it, `--clip=` for a short clip). Only game pictures, grades and links: the real reference frames are other people's videos, so they're linked, never copied there; nothing personal or from this PC. Say the page's address when reporting a set, so the main chat's hourly update can link it.
   Send him the pictures on his phone: every screenshot, before and after pair and clip goes with `SendUserFile` (status `proactive`, display `render`), which reaches his phone through this window's Remote Control. (He asked for his Claude Duet channel, the project "Claude", `chan_016m5NoZcT8fa5bdDqcXShQz`; `SendToProject` only posts there in a turn where he runs `/send-to-project` himself, so use `SendUserFile`.) One side-by-side before and after image per job (`tests/pair.py`), never a pile of separate pictures; short clips only; a one-line caption: job, grade, commit.
9. Never stop with work left. Keep the BOOKMARK line under the title of `RESUME_HERE.md` current after every step: the chapter, the step and the exact next action. After a crash or reboot, start from it and check it against the whole roadmap. Before editing shared files, check ListAgents for other sessions.
10. One window per project, always (Shad, 19 Dec: he woke to about ten terminal windows, most idle, because each handoff opened a new window and never closed the old one). Never open a second Claude window for Welder's Helper; the desktop .bat closes older idle ones before it starts and won't start while another is working. Hand yourself off when the chat gets heavy (around 70% of the context used), or at the end of a chapter:
   - update the bookmark and `RESUME_HERE.md`;
   - commit and push the backup;
   - run `python -I tools/one_window.py handoff`: it opens the desktop shortcut, waits until the new window's Claude is running and working, then closes this window (its Claude and its terminal). If the new one never confirms, this window stays open: tell Shad and keep going here.
   Never launch it with work uncommitted, and never keep working after launching it.
11. Grading (Shad, 19 Dec, tightened), for every job:
   - Each job gets ONE picture with three things side by side: before, after, and the real thing (real welding video frames or photos of the same thing: a real arc, real slag, a real rod at the bottom of a pipe). `tests/pair.py <before> <after> <name> --real=<reference>` makes it. References live in `research/ref/` and `concepts/site/out/study/`; find more with `research/yt_search.py` and `research/yt_story.py` (frames from real videos).
   - Real references are ours to find (Shad, 19 Dec: he may sell his welder, so never wait on footage from him). Scour the internet for real footage of the same thing, save each still or clip used in `research/ref/` (gitignored), list it in `research/lens_refs.md` (file, link, time, channel, what it shows), and put it beside the before and after.
   - A fresh judge subagent, given only that picture, grades the AFTER against the REAL thing, 0 to 10, strictly, with one line on why. Never the code or your own claims. 8 or more passes: commit, push the backup, update the BOOKMARK, move on. Under 8 keeps being worked on.
   - Stuck limit: after 4 tries under 8 (not 5), park it: flag it in `RESUME_HERE.md` under "Waiting on Shad" with its grade and its three-way picture, and move to the next job.
   - **The moment a job is parked (Shad, 19 Dec)**, send it to him right away (`SendUserFile`, proactive; his Duet chat itself only takes posts when he runs `/send-to-project`): the three-way picture (before, after, real reference), your grade, and one short question: "Your grade, and why?" Then move on to the next job without waiting.
   - When Shad is around, send him the three-way picture (`SendUserFile`, proactive) and ask his grade. If he says under 8, ask him exactly why, fix that, and carry on. His grade is final, and overrides the judge's any time.
   - **Shad's grade always beats the judge's, both ways (Shad, 19 Dec).** Judged 7 and he says 8: stop, it passed, move on. Judged 8 and he says 7: stop, ask him what's wrong, rework it, then carry on. Send every before, after and real-reference picture with `SendUserFile` as soon as it's made, not in batches.
   - Every visual change gets this, as pictures or a short clip where motion matters.
  - **Under 8: work it out backwards from the 8; never retry the same thing (Shad, 19 Dec, night; standing rule for every graded job, the parked-jobs retry included).** 8 still passes. When a job scores under 8, stop retrying and work from first principles:
    1. **Define the 8.** What exactly a real welder would see or hear in the reference, broken into measurable traits: shape, colour, size, motion, timing, sound.
    2. **Gap analysis.** For each trait, how ours differs and by how much. Name the single biggest gap.
    3. **Root cause.** Why that gap exists: keep asking "why" until the real cause shows: a wrong physics model, the wrong reference, the judge measuring the wrong thing, a rendering or engine limit, or a misunderstanding of the real process.
    4. **Research the real thing in depth** (how it truly looks, sounds and behaves, and why), and question your own questions: are they the right ones?
    5. **Plan backwards.** The smallest change that closes the biggest gap, and a prediction of the new score before trying it.
    6. **Try, compare, learn.** Before and after against the reference, check the prediction, update the understanding. Every retry must change the approach.
    Each job's note, and every parked note, shows the questions asked, the root cause found, what changed and why, and the scores (predicted and judged).

12. **New requests are plan input, not a switch (Shad, 19 Dec).** When Shad sends a new job or idea while you're working (this morning's arc and puddle job and the grinders and discs job included), don't drop the step you're on. Slot it into `ROADMAP.md` and `RESUME_HERE.md` as a numbered step in the right chapter, with why it matters and how it fits the story to Steam, and keep the "Next up" list (the top 3) at the top of `RESUME_HERE.md` true. Then finish the step you're on and carry on in plan order. Only Shad saying it goes first changes the order.
13. **Push to GitHub at each milestone (Shad, 19 Dec)**: when a job passes 8 or a chapter is finished, never half-finished work in between, then note in `RESUME_HERE.md` what was pushed and its commit hash. WHERE is waiting on Shad's answer (asked 19 Dec): the private backup (`git push backup claude/focused-newton-16v91f`) already gets every commit and has all of them; the roughly 320 commits "not on GitHub" are missing only from `origin`, AlbertanCoder/AlbertanCoder, which is PUBLIC, so pushing there publishes the whole project's history, notes and plans. Until he says which, keep backing up as now and don't push `origin`.
14. **Weekly Claude usage (Shad, 19 Dec)**: at about 90%, start winding down. That means no new heavy work: commit, push, update `RESUME_HERE.md`, and make sure the GitHub Pages site is live for testing. By 95%, be fully stopped, with everything committed, pushed and saved, ready to pick up after the weekly reset. The usage warning by itself is NOT the 90% mark (Shad, 19 Dec: a wind-down on the warning was too early); wind down only when the real weekly usage reaches about 90%, or when told to in this chat. Note each push and its commit hash in `RESUME_HERE.md`.
---
