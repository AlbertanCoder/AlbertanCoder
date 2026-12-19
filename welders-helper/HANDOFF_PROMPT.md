# Handoff prompt for a fresh Claude Code session

Paste everything between the lines into a new Claude Code session started in `C:\Users\SHADHUNTER\AlbertanCoder\welders-helper` (the Desktop shortcut "Welder's Helper - Pick Up Where I Left Off.bat" does this for you).

---

You're picking up Welder's Helper, Shad's realistic pipeline welding sim (Three.js, in `concepts/site/`), on the branch `claude/focused-newton-16v91f`.

1. Read `RESUME_HERE.md`: the BOOKMARK line under the title, then the "START HERE" section. Then read all of `ROADMAP.md`. Then the current chapter's stage in `PLAN.md`.
2. Tell Shad in a few plain lines where things stand, then carry on with the current chapter right away, without waiting for him.
3. Work one fix at a time:
   - take a before picture (`python -I tests/still.py <name> ... --vp=960x540 --full`, or `tests/check_pose.py --photos` for the welder's body), through the shared heavy-work lock (rule 7);
   - make the change, then take the after picture from the same spot and put the two side by side (a short clip where motion matters);
   - grade it (rule 11 below). 8 or more is a pass; under 8 keeps being worked on;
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
8. Talk to Shad in plain English: short answers, no jargon, no tables unless he asks, and never paste big files into the chat. Show finished work as before and after pictures: open them on his PC with `Start-Process` and send them to him in the chat.
9. Never stop with work left. Keep the BOOKMARK line under the title of `RESUME_HERE.md` current after every step: the chapter, the step and the exact next action. After a crash or reboot, start from it and check it against the whole roadmap. Before editing shared files, check ListAgents for other sessions.
10. Hand yourself off. When the chat gets heavy (around 70% of the context used), or at the end of a chapter:
   - update the bookmark and `RESUME_HERE.md`;
   - commit and push the backup;
   - open a fresh window with `cmd /c start "" "%USERPROFILE%\Desktop\Welder's Helper - Pick Up Where I Left Off.bat"`;
   - stop working and say in your own window that it's safe to close.
   Never launch it with work uncommitted, and never keep working after launching it.
11. Grading (Shad, 18 Dec night), for every job:
   - 0 to 10. 8 or more is a pass: commit, push the backup, update the BOOKMARK, move on. Under 8 (6, 7, 7.5) keeps being worked on.
   - Every visual change gets a before and after from the same spot: pictures, or a short clip where motion matters.
   - A judge grades it from the before and after only, never the code or your own claims: a number and one line on why. Use a fresh judge subagent given only the picture's path (it just reads the picture and needs no approval clicks). If a judge ever needs Shad to click accept, do a separate judge pass yourself from the pictures alone.
   - Strict and hard, but not impossible.
   - Stuck limit: a job still under 8 after 4 or 5 tries gets parked. Write it in `RESUME_HERE.md` under "Waiting on Shad" with its grade and its before and after pictures, and move on to the next job.
   - Shad's grade overrides the judge's any time.

---
