# One Claude Code window for Welder's Helper, always (Shad, 19 Dec 2026: he woke to about ten terminal windows, most idle, because every
# handoff opened a new window and never closed the old one).
#   python -I tools/one_window.py status           the Claude windows open on this project, busy or idle
#   python -I tools/one_window.py tidy [--keep=N]  close this project's idle Claude windows (the desktop .bat runs this before it starts Claude).
#                                                  Exit 3: one is still busy (not --keep), so the .bat doesn't start a second window
#   python -I tools/one_window.py handoff          the self-handoff, run from inside a session: refuses if work is uncommitted or the backup
#                                                  isn't pushed; opens the desktop .bat; waits until the new window's Claude is running and
#                                                  working on its prompt; then closes this window (its Claude and its terminal). If the new
#                                                  one never confirms, this window stays open and it exits 1.
#   python -I tools/one_window.py reap --old=N     the new window's .bat runs this in the background: once the old window's Claude has
#                                                  ended, its terminal is closed if it's still up (Windows Terminal leaves a window saying
#                                                  "process exited" when a program in it is ended; tested 19 Dec)
# How it knows: Claude Code keeps a record of each running session in %USERPROFILE%\.claude\sessions\<pid>.json (its folder, and
# "busy" or "idle"). Closing a window ends its Claude and the cmd running the .bat under it, so the terminal closes with it.
import sys, os, json, time, re, subprocess, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent  # welders-helper
# The desktop button is a shortcut (.lnk) to Windows Terminal + PowerShell 7 running tools/pickup.ps1, the same as Dirt Sandbox and
# Home Network (Shad, 19 Dec: "Make them all the same shortcuts"). pickup.ps1 does the tidy itself; tidy and reap below are only for
# windows of the old .bat.
BAT = pathlib.Path(os.environ["USERPROFILE"]) / "Desktop" / "Welder's Helper - Pick Up Where I Left Off.lnk"
HANDOVER = pathlib.Path(os.environ["TEMP"]) / "claude-pickup-Welder-s-Helper.handover"  # pickup.ps1 lets the new window start beside this busy one only with this note
SESS = pathlib.Path(os.environ["USERPROFILE"]) / ".claude" / "sessions"
PROJ = pathlib.Path(os.environ["USERPROFILE"]) / ".claude" / "projects"
BRANCH = "claude/focused-newton-16v91f"
SHELLS = ("cmd.exe", "powershell.exe", "pwsh.exe", "bash.exe")


def procs():
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
                          "Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,CommandLine | ConvertTo-Json -Compress"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    return {p["ProcessId"]: p for p in json.loads(out or "[]")}


def mine(cwd):
    a, b = os.path.normcase(os.path.abspath(cwd or "")), os.path.normcase(str(ROOT))
    return a == b or a.startswith(b + os.sep)


def sessions(P):
    """live Claude sessions on this project, oldest first"""
    out = []
    for f in SESS.glob("*.json"):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        p = P.get(d.get("pid"))
        if not p or (p.get("Name") or "").lower() != "claude.exe" or not mine(d.get("cwd")):
            continue
        tr = PROJ / re.sub(r"[^A-Za-z0-9]", "-", d.get("cwd", "")) / f"{d.get('sessionId')}.jsonl"
        quiet = time.time() - tr.stat().st_mtime if tr.exists() else 1e9
        st = d.get("status")
        d["idle"] = st == "idle" or (st is None and quiet > 900)  # a busy one, or one waiting on a question for Shad, is left alone
        d["quiet"] = quiet
        out.append(d)
    return sorted(out, key=lambda d: d.get("startedAt", 0))


def me(P):
    """this process's own Claude (walk up the parents)"""
    pid = os.getpid()
    for _ in range(30):
        p = P.get(pid)
        if not p:
            return None
        if (p.get("Name") or "").lower() == "claude.exe":
            return pid
        pid = p.get("ParentProcessId")
    return None


def windows():
    """visible top-level windows: (handle, title)"""
    import ctypes, ctypes.wintypes as w
    u = ctypes.windll.user32; out = []
    @ctypes.WINFUNCTYPE(ctypes.c_bool, w.HWND, w.LPARAM)
    def cb(h, l):
        n = u.GetWindowTextLengthW(h); b = ctypes.create_unicode_buffer(n + 1); u.GetWindowTextW(h, b, n + 1)
        if u.IsWindowVisible(h) and b.value:
            out.append((h, b.value))
        return True
    u.EnumWindows(cb, 0); return out


def bare(t):
    return re.sub(r"^[^\w(]+", "", t).strip()  # Claude puts a spinner in front of its session's name in the window's title


def shut_leftovers(name, P):
    """a Windows Terminal window stays open, "process exited", after its Claude is ended: close it like the X button would.
    Only windows titled with that session's name, and only if no live session still has that name"""
    if not name or any(d.get("name") == name for d in sessions(P)):
        return
    import ctypes
    for h, t in windows():
        if bare(t) == name:
            ctypes.windll.user32.PostMessageW(h, 0x0010, 0, 0); print(f"closed the leftover window \"{t}\"", flush=True)


def close(pid, P, name=""):
    """end a window: its Claude, and the cmd (the .bat) or shell it runs in, so the terminal closes too"""
    par = P.get(P.get(pid, {}).get("ParentProcessId"))
    tgt = par["ProcessId"] if par and (par.get("Name") or "").lower() in SHELLS else pid
    print(f"closing the window of Claude {pid} ({'its terminal with it' if tgt != pid else 'Claude only'})", flush=True)
    subprocess.run(["taskkill", "/PID", str(tgt), "/T", "/F"], capture_output=True)
    if pid != me(P):
        time.sleep(2); shut_leftovers(name, procs())


def show(P):
    for d in sessions(P):
        print(f"Claude {d['pid']}: {'idle' if d['idle'] else d.get('status') or 'busy'}, quiet {d['quiet'] / 60:.0f} min, \"{d.get('name', '')}\"")


def tidy(keep):
    P = procs(); busy = []
    for d in sessions(P):
        if d["pid"] == keep:
            continue
        if d["idle"]:
            close(d["pid"], P, d.get("name", ""))
        else:
            busy.append(d)
    for d in busy:
        print(f"Welder's Helper is already working in another window (Claude {d['pid']}, \"{d.get('name', '')}\"): not starting a second one.")
    return 3 if busy else 0


def reap(old):
    """run by the new window's .bat in the background on a handoff: once the old window's Claude has ended, close its terminal if it's still up"""
    P = procs(); d = next((d for d in sessions(P) if d["pid"] == old), None)
    if not d:
        return 0
    name = d.get("name", ""); t0 = time.time()
    while time.time() - t0 < 600 and old in procs():
        time.sleep(5)
    time.sleep(2); shut_leftovers(name, procs()); return 0


def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True).stdout.strip()


def handoff():
    dirty = git("status", "--porcelain", "--", ".")
    if dirty:
        print("Not handing off: work isn't committed:\n" + dirty); return 2
    head, far = git("rev-parse", "HEAD"), git("ls-remote", "backup", f"refs/heads/{BRANCH}").split("\t")[0]
    if head != far:
        print(f"Not handing off: the backup isn't pushed (here {head[:7]}, backup {far[:7] or 'none'}). Run: git push backup {BRANCH}"); return 2
    P = procs(); self_ = me(P)
    if not self_:
        print("Not handing off: can't find this window's own Claude."); return 2
    if not BAT.exists():
        print(f"Not handing off: the desktop button is missing ({BAT})."); return 2
    t0 = time.time() * 1000
    HANDOVER.write_text(str(self_))
    os.startfile(str(BAT))
    print(f"opened the desktop shortcut; waiting for the new window (this one is Claude {self_})", flush=True)
    new = None
    while time.time() * 1000 - t0 < 300000:
        time.sleep(5); P = procs()
        for d in sessions(P):
            if d["pid"] != self_ and d.get("startedAt", 0) > t0 - 5000 and (d.get("status") == "busy" or d["quiet"] < 60):
                new = d
        if new:
            time.sleep(15); P = procs()
            if any(d["pid"] == new["pid"] for d in sessions(P)):
                break
            new = None
    if not new:
        print("The new window never confirmed it was running: this window stays open."); return 1
    print(f"the new window is running and working (Claude {new['pid']}): closing this one now", flush=True)
    # the kit's Close-ClaudeWindow (tools/windows.ps1): a shortcut window closes cleanly (no "process exited" left up), an old .bat window is ended
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command",
                    f". '{ROOT / 'tools' / 'windows.ps1'}'; Close-ClaudeWindow {self_}"]); return 0


if __name__ == "__main__":
    cmd = (sys.argv[1:] or ["status"])[0]
    keep = next((a[7:] for a in sys.argv if a.startswith("--keep=")), "")
    if cmd == "status":
        show(procs()); sys.exit(0)
    if cmd == "tidy":
        sys.exit(tidy(int(keep) if keep.isdigit() else None))
    if cmd == "reap":
        old = next((a[6:] for a in sys.argv if a.startswith("--old=")), "")
        sys.exit(reap(int(old)) if old.isdigit() else 0)
    if cmd == "handoff":
        sys.exit(handoff())
    print(__doc__ or "status | tidy [--keep=PID] | handoff"); sys.exit(2)
