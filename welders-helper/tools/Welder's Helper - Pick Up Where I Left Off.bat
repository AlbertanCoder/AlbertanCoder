@echo off
rem Welder's Helper: pick up where you left off.
rem Opens a brand new Claude Code session in a fresh Windows Terminal window, in the welders-helper folder.
rem It reads RESUME_HERE.md, ROADMAP.md and PLAN.md first, then carries on from the current chapter by itself.
rem Every job is graded 0 to 10 by a judge that sees only the before and after pictures (8 passes); heavy steps go through the shared lock, %%USERPROFILE%%\claude-heavy.py.
rem "--model claude-opus-5-5" is here because Fable ran out for the week on 18 Dec. After 22 Dec you can delete that part.
set "WH=%USERPROFILE%\AlbertanCoder\welders-helper"
set "GO=Read RESUME_HERE.md first, the START HERE part at the top, then all of ROADMAP.md, then PLAN.md for the current chapter, and follow HANDOFF_PROMPT.md. Say in a few plain lines where things stand, then carry on from the current chapter without waiting. Take before and after pictures from the same spot (a short clip where motion matters). Grading: a fresh judge subagent that sees only the before and after pictures, never the code or your own claims, grades each job 0 to 10 with one line on why; 8 or more is a pass (commit, back up, update the bookmark, move on) and under 8 keeps being worked on; strict but not impossible; if a job is still under 8 after 4 or 5 tries, park it in RESUME_HERE.md as waiting on Shad with its grade and its before and after pictures, and move on to the next job; Shad's grade overrides the judge's any time. Heat and memory, one rule shared with Dirt Yard and Home Network Security: run every heavy step (pictures, clips, playtests, game checks, builds) through the shared lock script C:/Users/SHADHUNTER/claude-heavy.py as CLAUDE.md shows, one heavy job at a time across all terminals; it checks memory, CPU load and temperature, pauses when it is hot and logs each pause in RESUME_HERE.md; while the other terminal has its turn, do light work. Commit and back up each fix, update RESUME_HERE.md and ROADMAP.md, re-read the whole roadmap at the start of every new chapter, and move on to the next chapter by yourself."
where wt >nul 2>nul
if errorlevel 1 goto plain
start "" wt.exe -d "%WH%" cmd /k claude --model claude-opus-5-5 "%GO%"
exit /b
:plain
cd /d "%WH%"
claude --model claude-opus-5-5 "%GO%"
pause
