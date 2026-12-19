# One Claude Code window per project (Shad, 19 Dec 2026). Helpers shared by pickup.ps1 (the desktop button's launcher), handoff.ps1
# and test_pickup.ps1. Dot-source it:   . "$PSScriptRoot\windows.ps1"      Works in Windows PowerShell 5.1 and PowerShell 7.
# A project's Claude windows are found from Claude Code's own records, %USERPROFILE%\.claude\sessions\<pid>.json (cwd, and status
# "busy" or "idle"), and from leftover windows of the old desktop .bat (a cmd.exe still running "... Pick Up Where I Left Off.bat"
# with no Claude in it, sitting on "Press any key").

function Get-ProcTable { $t = @{}; foreach ($p in Get-CimInstance Win32_Process) { $t[[int]$p.ProcessId] = $p }; $t }

function Get-NormPath([string]$p) { try { [IO.Path]::GetFullPath($p).TrimEnd('\').ToLower() } catch { $p.ToLower() } }

# the live Claude Code terminal sessions started in exactly $Folder, oldest first: Pid, Status (busy/idle), Name, Started
function Get-ProjectSessions([string]$Folder) {
  $want = Get-NormPath $Folder; $out = @()
  foreach ($f in Get-ChildItem (Join-Path $env:USERPROFILE '.claude\sessions') -Filter '*.json' -ErrorAction SilentlyContinue) {
    try { $s = Get-Content -LiteralPath $f.FullName -Raw | ConvertFrom-Json } catch { continue }
    if (-not $s.cwd -or $s.entrypoint -ne 'cli' -or (Get-NormPath $s.cwd) -ne $want) { continue }
    $p = Get-Process -Id ([int]$s.pid) -ErrorAction SilentlyContinue
    if (-not $p -or $p.ProcessName -ne 'claude') { continue }
    $out += [pscustomobject]@{ Pid = [int]$s.pid; Status = "$($s.status)"; Name = "$($s.name)"; Started = $p.StartTime }
  }
  @($out | Sort-Object Started)
}

# the shell that owns a Claude's window: up from claude.exe to the last process below explorer / Windows Terminal / the system.
# Never past another claude.exe (a window started by a Claude session belongs to it only through Windows Terminal, which stops the walk).
function Get-WindowShell([int]$ClaudePid, $T) {
  if (-not $T) { $T = Get-ProcTable }
  $p = $T[$ClaudePid]; $top = $p
  for ($k = 0; $k -lt 8 -and $p; $k++) {
    $up = $T[[int]$p.ParentProcessId]
    if (-not $up -or $up.Name -in @('explorer.exe', 'WindowsTerminal.exe', 'OpenConsole.exe', 'svchost.exe', 'sihost.exe', 'services.exe', 'wininit.exe', 'claude.exe')) { break }
    if ($up.CreationDate -gt $p.CreationDate) { break }   # (a process id is reused: a "parent" that started after its child is not its parent)
    $top = $up; $p = $up
  }
  $top
}

# close a Claude window. An old .bat window (cmd.exe) is ended with everything in it: cmd re-reads a running .bat from disk by byte
# position, so letting it carry on after Claude could run half a line of a rewritten file. A launcher window (pwsh running pickup.ps1)
# closes by itself once its Claude has ended (pickup.ps1 exits 0, and Windows Terminal closes a tab that ends cleanly); if it hasn't
# within 5 seconds it is ended too. When the caller is inside that window, it ends with it.
function Close-ClaudeWindow([int]$ClaudePid) {
  $T = Get-ProcTable; $sh = Get-WindowShell $ClaudePid $T
  if ($sh -and $sh.Name -eq 'cmd.exe') { & taskkill.exe /PID $sh.ProcessId /T /F *> $null; return "ended window $($sh.ProcessId) (an old .bat window) with Claude $ClaudePid in it" }
  if ($sh -and $sh.Name -eq 'pwsh.exe') { Set-Content -Path (Join-Path $env:TEMP "claude-pickup-close-$($sh.ProcessId)") -Value $ClaudePid }   # (tells pickup.ps1 its Claude was ended on purpose: close, don't wait for Enter)
  & taskkill.exe /PID $ClaudePid /T /F *> $null
  if ($sh -and [int]$sh.ProcessId -ne $ClaudePid) {
    for ($i = 0; $i -lt 10 -and (Get-Process -Id $sh.ProcessId -ErrorAction SilentlyContinue); $i++) { Start-Sleep -Milliseconds 500 }
    if (Get-Process -Id $sh.ProcessId -ErrorAction SilentlyContinue) { & taskkill.exe /PID $sh.ProcessId /T /F *> $null; return "ended Claude $ClaudePid, then its window $($sh.ProcessId), which did not close by itself" }
  }
  "ended Claude $ClaudePid; its window closed by itself"
}

# leftover windows of this project with no Claude in them: an old .bat window ($Bat: the .bat's file name) or a launcher window of
# $Name (pwsh running pickup.ps1) other than this one. Returns how many were closed
function Close-LeftoverWindows([string]$Bat, [string]$Name) {
  $T = Get-ProcTable; $n = 0; $me = @(); $p = $T[[int]$PID]; for ($k = 0; $k -lt 8 -and $p; $k++) { $me += [int]$p.ProcessId; $p = $T[[int]$p.ParentProcessId] }
  foreach ($p in @($T.Values)) {
    $cl = "$($p.CommandLine)"
    $ours = ($p.Name -eq 'cmd.exe' -and $Bat -and $cl.Contains($Bat)) -or ($p.Name -eq 'pwsh.exe' -and $cl.Contains('pickup.ps1') -and $cl.Contains($Name))
    if (-not $ours -or $me -contains [int]$p.ProcessId) { continue }
    if (@($T.Values | Where-Object { [int]$_.ParentProcessId -eq [int]$p.ProcessId -and $_.Name -eq 'claude.exe' }).Count) { continue }
    if (((Get-Date) - $p.CreationDate).TotalSeconds -lt 30) { continue }   # (a .bat that is just now opening Windows Terminal: it ends by itself)
    & taskkill.exe /PID $p.ProcessId /T /F *> $null; $n++
  }
  $n
}
