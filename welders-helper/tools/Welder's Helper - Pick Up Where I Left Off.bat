@echo off
rem Welder's Helper: pick up where you left off.
rem It reads RESUME_HERE.md, ROADMAP.md and PLAN.md first, then carries on from the current chapter by itself.
rem Every job is graded 0 to 10 by a judge that sees only the before and after pictures (8 passes); heavy steps go through the shared lock, %USERPROFILE%\claude-heavy.py.
rem Runs Claude Code in this one window, in the project folder, with Remote Control on from the start (--remote-control, so Shad can follow it
rem from his phone). Nothing goes through wt.exe: it reads every ";" on its command line as "open another tab" (the 18 Dec fix).
rem ONE WINDOW PER PROJECT (Shad, 19 Dec 2026: he woke to about ten terminal windows, most idle, because every handoff opened a new one and
rem never closed the old one):
rem  - before Claude starts, tools\one_window.py tidy closes this project's idle Claude windows. If one is still working, it says so and
rem    this window closes without starting a second one;
rem  - on a self-handoff the old window opens this file with its Claude's number (%1). That one closes itself once this one is working
rem    (tools\one_window.py handoff), and "reap" closes its terminal if Windows Terminal leaves it up saying "process exited";
rem  - when Claude ends, this window closes (no "press any key"). Only an error keeps it open, so you can read it.
rem    "exit", never "exit /b": opened with start (as a handoff does) a .bat runs under cmd /K, which would sit at a prompt after it.
rem    timeout by its full path: in a window opened from Git Bash, plain "timeout" is Git's, which doesn't know /t (tested 19 Dec).
rem "--model claude-opus-5-5" is here because Fable ran out for the week on 18 Dec. After 22 Dec you can delete that part.
cd /d "%USERPROFILE%\AlbertanCoder\welders-helper" || goto nofolder
title Welder's Helper - Claude
python -I tools\one_window.py tidy --keep=%1
if errorlevel 3 ("%SystemRoot%\System32\timeout.exe" /t 20 /nobreak >nul & exit 0)
if not "%~1"=="" start "" /b python -I tools\one_window.py reap --old=%1 >nul 2>&1
set "GO=Read RESUME_HERE.md first, the START HERE part at the top, then all of ROADMAP.md, then PLAN.md for the current chapter, and follow HANDOFF_PROMPT.md. Say in a few plain lines where things stand, then carry on from the current chapter without waiting. At the start, check nothing was lost: git status, uncommitted work, and that the BOOKMARK matches the last commit. One window per project, always: never open a second Claude window; to hand off run python -I tools/one_window.py handoff, which opens the new window, waits until it is working, then closes this one. Take before and after pictures from the same spot (a short clip where motion matters), but never open pictures on screen: every pair goes into Desktop\Before-After\Welders-Helper\ (tests/pair.py puts it there), and the morning summary lists only the parked ones, by file name. Send Shad every screenshot, before and after pair and short clip on his phone with SendUserFile (proactive): one side-by-side pair per job, with a one-line caption (job, grade, commit). Grading: a fresh judge subagent that sees only the before and after pictures, never the code or your own claims, grades each job 0 to 10 with one line on why; 8 or more is a pass (commit, back up, update the bookmark, move on) and under 8 keeps being worked on; strict but not impossible; if a job is still under 8 after 4 or 5 tries, park it in RESUME_HERE.md as waiting on Shad with its grade and its before and after pictures, and move on to the next job; Shad's grade overrides the judge's any time. Heat and memory, one rule shared with Dirt Yard and Home Network Security: run every heavy step (pictures, clips, playtests, game checks, builds) through the shared lock script C:/Users/SHADHUNTER/claude-heavy.py as CLAUDE.md shows, one heavy job at a time across all terminals; it checks memory, CPU load and temperature, pauses when it is hot and logs each pause in RESUME_HERE.md; while the other terminal has its turn, do light work. Commit and back up each fix, update RESUME_HERE.md and ROADMAP.md, re-read the whole roadmap at the start of every new chapter, and move on to the next chapter by yourself."
claude --model claude-opus-5-5 "--remote-control=Welder's Helper" "%GO%"
if errorlevel 1 (echo. & echo Claude stopped with an error. Read it above, then press a key to close this window. & pause >nul)
exit 0
:nofolder
echo Could not find the folder %USERPROFILE%\AlbertanCoder\welders-helper
pause
exit 1
