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
- Mind the laptop heat (it hit about 90 C):
  - one picture or test run at a time, never two game tests at once;
  - small windows;
  - pictures on the graphics card (`tests/still.py`);
  - check free memory first.
- Never push this branch to `origin`. The free web game stays frozen; only `phonetest/` may be published, with Shad's yes. No real brand names or logos in the game. Griff and Dylan are real people: work gags only.
- Talk to Shad in plain English, briefly, with no tables unless asked. Show work as before and after pictures, opened on his PC and sent in the chat.
