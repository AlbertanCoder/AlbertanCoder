# Welder's Helper: rules for every session in this folder

- Start at `RESUME_HERE.md`: the BOOKMARK line under its title is the exact chapter, step and next action. Then read all of `ROADMAP.md` (the whole story to a Steam release, and how sessions work), then that chapter's stage in `PLAN.md`. `HANDOFF_PROMPT.md` is the full start-up prompt.
- Work the current chapter fix by fix: before picture, change, after picture from the same spot. If the after is clearly better, treat it as fixed and keep going without waiting for Shad. Run the checks the roadmap names, commit, `git push backup claude/focused-newton-16v91f`, and update the BOOKMARK.
- At the start of every new chapter, re-read the whole `ROADMAP.md`.
- Self-handoff: when the context is around 70% used, or at the end of a chapter:
  - update the BOOKMARK and `RESUME_HERE.md`;
  - commit and push the backup;
  - run `cmd /c start "" "%USERPROFILE%\Desktop\Welder's Helper - Pick Up Where I Left Off.bat"`, which opens a fresh Claude Code window that carries on;
  - stop working and say in this window that it's safe to close.
  Never launch it with uncommitted work, and never keep working after launching it.
- Ask Shad only for things that are public, cost money (the $100 USD Steam fee included), can't be undone, or are his to decide (the game's name, real people's names and voices, the Top Gunn logo). One multiple-choice question at a time.
- **Grading (Shad, 18 Dec night), for every job in every chapter:**
  - Every job is graded 0 to 10. 8 or more is a pass: commit, push the backup, update the BOOKMARK, move on. Under 8 (6, 7, 7.5) keeps being worked on.
  - Every visual change gets a before and after from the same spot: pictures, or a short clip where motion matters.
  - A judge grades it from the before and after pictures only, never the code or your own claims: a number and one line on why. Use a fresh judge subagent given only the picture's path (tested 18 Dec: it just reads the picture and runs with no approval prompts). If a judge ever needs Shad to click accept, do a separate judge pass yourself from the pictures alone.
  - Strict and hard, but not impossible.
  - Stuck limit: if a job still isn't an 8 after 4 or 5 tries, park it. Write it in `RESUME_HERE.md` under "Waiting on Shad" with its grade and its before and after pictures, and move on to the next job. Don't burn usage on a job that barely moves.
  - Shad's grade overrides the judge's any time.
- **Heat and memory, shared with Dirt Yard and Home Network Security (Shad, 18 Dec night):** one heavy job at a time across all terminals, through one lock, `%USERPROFILE%\claude-heavy.lock`, and one script, `%USERPROFILE%\claude-heavy.py`.
  - Heavy means RAM- or graphics-heavy: pictures, clips, playtests, game checks, builds. Run each one through the script:
    `python -I C:/Users/SHADHUNTER/claude-heavy.py run --owner "Welder's Helper" --log RESUME_HERE.md --wait 8 -- python -I tests/still.py ...`
  - It checks free memory, CPU load and the laptop's temperature first. If it's hot (82 C or more), the CPU is busy or memory is tight (under 2.5 GB free), it pauses 3 minutes at a time and writes each pause into `RESUME_HERE.md`. Then it takes the lock, runs the step, and gives the lock back the moment it ends.
  - Exit 75: the other terminal has its turn, so do light work (notes, planning, small code edits) and try again. Exit 76: still hot after about 9 minutes, so do light work and try later.
  - Heavy work that can't be wrapped (a browser driven by hand): `claude-heavy.py take --owner "Welder's Helper" --what "..."` before, `claude-heavy.py release --owner "Welder's Helper"` straight after.
  - The temperature is the laptop's main board sensor (Windows' ACPI thermal zone, readable without admin). The CPU core sensor needs admin and is refused. If no temperature can be read, the check says so and goes by memory and CPU load.
  - Still: small windows, pictures on the graphics card (`tests/still.py`), never two game tests at once.
- Never push this branch to `origin`. The free web game stays frozen; only `phonetest/` may be published, with Shad's yes. No real brand names or logos in the game. Griff and Dylan are real people: work gags only.
- Talk to Shad in plain English, briefly, with no tables unless asked. Show work as before and after pictures, opened on his PC and sent in the chat.
