# Desktop pick-up launchers (Shad, 19 Dec 2026): all three (Dirt Sandbox, Welder's Helper, Home Network) open the same way and look the
# same, every time: ONE Windows Terminal window with a PowerShell 7 tab. No Command Prompt look, no visible cmd window, no conhost.
# A .bat can never do that: Windows always runs a .bat in cmd.exe, in a console window of its own (conhost, or a "Command Prompt" tab),
# even if all it does is start Windows Terminal. So each launcher is a desktop SHORTCUT (.lnk) whose target is wt.exe, asking for a new
# window that runs the project's pick-up script in PowerShell 7 (pwsh.exe). The prompt is never on that line: wt.exe reads every
# semicolon on it as "open another tab"; the pick-up script reads it from a text file.
# Dot-source it:  . .\dev\launchers.ps1   (Windows PowerShell 5.1 and PowerShell 7 both work)

$script:LaunchNames = @("Dirt Sandbox", "Welder's Helper", "Home Network")
$script:LaunchSuffix = ' - Pick Up Where I Left Off'
$script:WtExe = Join-Path $env:LOCALAPPDATA 'Microsoft\WindowsApps\wt.exe'

# PowerShell 7's pwsh.exe: the per-user install's app alias (winget, 19 Dec), else whatever "pwsh" is on the path
function Get-Pwsh7 {
  $p = Join-Path $env:LOCALAPPDATA 'Microsoft\WindowsApps\pwsh.exe'; if (Test-Path $p) { return $p }
  $c = Get-Command pwsh.exe -ErrorAction SilentlyContinue; if ($c) { return $c.Source }; return $null
}
function Get-PwshVersion([string]$Exe) { if (-not $Exe -or -not (Test-Path $Exe)) { return '' }; return "$(& $Exe -NoLogo -NoProfile -Command '$PSVersionTable.PSVersion.ToString()')".Trim() }
# the real pwsh.exe inside the package, for the shortcut's icon (the app alias is an empty file with no icon in it)
function Get-PwshIcon { $pk = Get-AppxPackage -Name Microsoft.PowerShell -ErrorAction SilentlyContinue | Select-Object -First 1; if ($pk -and (Test-Path (Join-Path $pk.InstallLocation 'pwsh.exe'))) { return (Join-Path $pk.InstallLocation 'pwsh.exe') + ',0' }; return "$(Get-Pwsh7),0" }

function Read-Shortcut([string]$Lnk) { $s = (New-Object -ComObject WScript.Shell).CreateShortcut($Lnk); [pscustomobject]@{ Target = $s.TargetPath; Arguments = $s.Arguments; WorkDir = $s.WorkingDirectory; Icon = $s.IconLocation } }

# writes <Desktop>\<Name> - Pick Up Where I Left Off.lnk: wt.exe -w new "<pwsh 7>" ... -File "<Script>" <ScriptArgs>
function New-PickupShortcut([string]$Name, [string]$Script, [string]$ScriptArgs, [string]$WorkDir, [string]$Description, [string]$Desktop = [Environment]::GetFolderPath('Desktop')) {
  $pw = Get-Pwsh7; if (-not $pw) { throw 'PowerShell 7 is not installed' }
  if (-not (Test-Path $Script)) { throw "no such script: $Script" }
  $a = "-w new `"$pw`" -NoLogo -NoProfile -ExecutionPolicy Bypass -File `"$Script`" $ScriptArgs"
  if ($a.Contains(';')) { throw 'a semicolon on the Windows Terminal line would open another tab: put it in the prompt file' }
  $lnk = Join-Path $Desktop "$Name$script:LaunchSuffix.lnk"
  $s = (New-Object -ComObject WScript.Shell).CreateShortcut($lnk); $s.TargetPath = $script:WtExe; $s.Arguments = $a; $s.WorkingDirectory = $WorkDir; $s.IconLocation = (Get-PwshIcon); $s.Description = $Description; $s.WindowStyle = 1; $s.Save()
  return $lnk
}

# Every way a launcher could open anything but PowerShell 7 in Windows Terminal. Returns one line per check: "ok ..." or "FAIL ...".
function Test-PickupLauncher([string]$Name, [string]$Desktop = [Environment]::GetFolderPath('Desktop')) {
  $r = New-Object System.Collections.Generic.List[string]; function Add-Check([bool]$g, [string]$t) { $r.Add($(if ($g) { 'ok    ' } else { 'FAIL  ' }) + "$Name : $t") }
  $base = Join-Path $Desktop "$Name$script:LaunchSuffix"
  foreach ($x in '.bat', '.cmd', '.ps1', '.vbs') { Add-Check (-not (Test-Path "$base$x")) "no $x launcher on the desktop (a .bat or .cmd always opens a Command Prompt window first)" }
  $lnk = "$base.lnk"; Add-Check (Test-Path $lnk) "the desktop shortcut is there ($(Split-Path $lnk -Leaf))"
  if (-not (Test-Path $lnk)) { return $r }
  $s = Read-Shortcut $lnk; $a = "$($s.Arguments)"
  Add-Check ((Split-Path $s.Target -Leaf) -eq 'wt.exe') "it opens Windows Terminal (target $(Split-Path $s.Target -Leaf))"
  Add-Check ($a -match '^\s*-w\s+new\s') 'in a new window of its own (-w new)'
  $prog = if ($a -match '^\s*-w\s+new\s+(?:"([^"]+)"|(\S+))') { if ($Matches[1]) { $Matches[1] } else { $Matches[2] } } else { '' }
  $leaf = if ($prog) { Split-Path $prog -Leaf } else { '(nothing)' }
  Add-Check ($leaf -eq 'pwsh.exe') "running PowerShell 7, pwsh.exe (the tab runs: $leaf)"
  $pwExe = if ($leaf -ne 'pwsh.exe') { '' } elseif (Split-Path $prog -IsAbsolute) { $prog } else { Get-Pwsh7 }; $v = Get-PwshVersion $pwExe
  Add-Check ($v -like '7.*') "PowerShell version $v"
  $bad = @([regex]::Matches($a, '(?i)(?:^|[\s"\\/])(cmd|conhost|powershell)(?:\.exe)?(?=[\s"]|$)') | ForEach-Object { $_.Groups[1].Value })
  Add-Check ($bad.Count -eq 0) "nothing on its line starts cmd, conhost or the old Windows PowerShell$(if ($bad.Count) { ' (found: ' + ($bad -join ', ') + ')' })"
  Add-Check (-not $a.Contains(';')) 'no semicolon on the Windows Terminal line (wt.exe would open another tab)'
  $f = if ($a -match '-File\s+"([^"]+)"') { $Matches[1] } elseif ($a -match '-File\s+(\S+)') { $Matches[1] } else { '' }
  Add-Check ($f -and (Test-Path $f)) "the script it runs is there ($f)"
  return $r
}
