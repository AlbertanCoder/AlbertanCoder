@echo off
rem Welder's Helper: pick up where you left off.
rem It reads RESUME_HERE.md, ROADMAP.md and PLAN.md first, then carries on from the current chapter by itself.
rem Every job is graded 0 to 10 by a judge that sees only the before and after pictures (8 passes); heavy steps go through the shared lock, %USERPROFILE%\claude-heavy.py.
rem Opens ONE terminal window, goes to the project folder and starts a new Claude Code session there with Remote Control on
rem from the start (--remote-control, Claude Code's own flag, so Shad can follow it from his phone), handing it the prompt below.
rem Fixed 18 Dec 2026: the old file handed the prompt to Windows Terminal (wt.exe), which reads every ";" on its command line as
rem "open another tab", even inside quotes. So a double-click opened a pile of broken tabs, and Claude got only the start of the
rem prompt (cut at the first ";"), with no Remote Control. Now nothing goes through wt.exe: this one window runs Claude itself.
rem "--model claude-opus-5-5" is here because Fable ran out for the week on 18 Dec. After 22 Dec you can delete that part.
cd /d "%USERPROFILE%\AlbertanCoder\welders-helper" || goto nofolder
title Welder's Helper - Claude
set "GO=Read RESUME_HERE.md first, the START HERE part at the top, then all of ROADMAP.md, then PLAN.md for the current chapter, and follow HANDOFF_PROMPT.md. Say in a few plain lines where things stand, then carry on from the current chapter without waiting. Take before and after pictures from the same spot (a short clip where motion matters). Grading: a fresh judge subagent that sees only the before and after pictures, never the code or your own claims, grades each job 0 to 10 with one line on why; 8 or more is a pass (commit, back up, update the bookmark, move on) and under 8 keeps being worked on; strict but not impossible; if a job is still under 8 after 4 or 5 tries, park it in RESUME_HERE.md as waiting on Shad with its grade and its before and after pictures, and move on to the next job; Shad's grade overrides the judge's any time. Heat and memory, one rule shared with Dirt Yard and Home Network Security: run every heavy step (pictures, clips, playtests, game checks, builds) through the shared lock script C:/Users/SHADHUNTER/claude-heavy.py as CLAUDE.md shows, one heavy job at a time across all terminals; it checks memory, CPU load and temperature, pauses when it is hot and logs each pause in RESUME_HERE.md; while the other terminal has its turn, do light work. Commit and back up each fix, update RESUME_HERE.md and ROADMAP.md, re-read the whole roadmap at the start of every new chapter, and move on to the next chapter by yourself."
claude --model claude-opus-5-5 "--remote-control=Welder's Helper" "%GO%"
pause
exit /b
:nofolder
echo Could not find the folder %USERPROFILE%\AlbertanCoder\welders-helper
pause
