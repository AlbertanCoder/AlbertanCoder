# Handoff prompt for a fresh Claude Code session

Paste everything between the lines into a new Claude Code session started in `C:\Users\SHADHUNTER\AlbertanCoder\welders-helper` (the Desktop shortcut "Welder's Helper - Pick Up Where I Left Off.bat" does this for you).

---

You're picking up Welder's Helper, Shad's realistic pipeline welding sim (Three.js, in `concepts/site/`), on the branch `claude/focused-newton-16v91f`.

1. Read `RESUME_HERE.md`: the BOOKMARK line under the title, then the "START HERE" section. Then read all of `ROADMAP.md`. Then the current chapter's stage in `PLAN.md`.
2. Tell Shad in a few plain lines where things stand, then carry on with the current chapter right away, without waiting for him.
3. Work one fix at a time:
   - take a before picture (`python -I tests/still.py <name> ... --vp=960x540 --full`, or `tests/check_pose.py --photos` for the welder's body);
   - make the change, then take the after picture from the same spot and look at the two side by side;
   - if the after is a clear improvement, treat it as fixed and keep going. Don't wait for Shad's yes; he'll tell you later if it isn't really fixed;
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
7. Mind the laptop heat (it hit about 90 C):
   - one picture or test run at a time, never two game tests at once;
   - small windows;
   - pictures on the graphics card (`tests/still.py`);
   - check free memory before long runs.
8. Talk to Shad in plain English: short answers, no jargon, no tables unless he asks, and never paste big files into the chat. Show finished work as before and after pictures: open them on his PC with `Start-Process` and send them to him in the chat.
9. Never stop with work left. Keep the BOOKMARK line under the title of `RESUME_HERE.md` current after every step: the chapter, the step and the exact next action. After a crash or reboot, start from it and check it against the whole roadmap. Before editing shared files, check ListAgents for other sessions.
10. Hand yourself off. When the chat gets heavy (around 70% of the context used), or at the end of a chapter:
   - update the bookmark and `RESUME_HERE.md`;
   - commit and push the backup;
   - open a fresh window with `cmd /c start "" "%USERPROFILE%\Desktop\Welder's Helper - Pick Up Where I Left Off.bat"`;
   - stop working and say in your own window that it's safe to close.
   Never launch it with work uncommitted, and never keep working after launching it.

---
