# Check: every desktop pick-up launcher opens PowerShell 7 in Windows Terminal and nothing else (Shad, 19 Dec 2026).
# Fails (exit 1) if any of the three (Dirt Sandbox, Welder's Helper, Home Network) is a .bat or .cmd, opens anything but wt.exe, runs
# anything but pwsh.exe (PowerShell 7) in it, has cmd, conhost or the old Windows PowerShell on its line, has a semicolon on it (wt.exe
# would open another tab), or runs a script that isn't there; or if a self-handoff script here would start a .bat again.
#   powershell -NoProfile -File web_walls\dev\check_launchers.ps1            all three on the Desktop
#   powershell -NoProfile -File web_walls\dev\check_launchers.ps1 -SelfTest  bad launchers in a scratch folder: every one must fail
param([string]$Desktop = [Environment]::GetFolderPath('Desktop'), [string[]]$Names, [switch]$SelfTest)
. (Join-Path $PSScriptRoot 'launchers.ps1')
if (-not $Names) { $Names = $script:LaunchNames }

if ($SelfTest) {
  $d = Join-Path $env:TEMP "check-launchers-selftest"; Remove-Item $d -Recurse -Force -ErrorAction SilentlyContinue; New-Item -ItemType Directory $d | Out-Null
  $ps = Join-Path $PSScriptRoot 'pickup.ps1'; $pw = Get-Pwsh7; $sh = New-Object -ComObject WScript.Shell
  function Mk([string]$n, [string]$target, [string]$a) { $s = $sh.CreateShortcut((Join-Path $d "$n - Pick Up Where I Left Off.lnk")); $s.TargetPath = $target; $s.Arguments = $a; $s.Save() }
  Set-Content (Join-Path $d 'A bat - Pick Up Where I Left Off.bat') '@echo off' -Encoding ascii
  Mk 'A bat' $script:WtExe "-w new `"$pw`" -File `"$ps`""                                  # the .bat beside it must still fail
  Mk 'To cmd' "$env:SystemRoot\System32\cmd.exe" "/c start wt.exe"
  Mk 'Old PowerShell' $script:WtExe "-w new powershell.exe -File `"$ps`""
  Mk 'Cmd in the tab' $script:WtExe "-w new cmd.exe /k `"$ps`""
  Mk 'Semicolon' $script:WtExe "-w new `"$pw`" -File `"$ps`" -Name `"a; b`""
  Mk 'No script' $script:WtExe "-w new `"$pw`" -File `"C:\nowhere\pickup.ps1`""
  Mk 'Good' $script:WtExe "-w new `"$pw`" -NoLogo -NoProfile -File `"$ps`" -Name `"Good`""
  $want = @{ 'A bat' = $false; 'To cmd' = $false; 'Old PowerShell' = $false; 'Cmd in the tab' = $false; 'Semicolon' = $false; 'No script' = $false; 'Good' = $true }
  $right = 0
  foreach ($n in $want.Keys) { $r = Test-PickupLauncher $n $d; $pass = -not ($r | Where-Object { $_ -like 'FAIL*' }); $g = $pass -eq $want[$n]; if ($g) { $right++ }
    Write-Output ("{0} {1}: {2} (want {3})" -f $(if ($g) { 'ok   ' } else { 'WRONG' }), $n, $(if ($pass) { 'passes' } else { 'fails: ' + (($r | Where-Object { $_ -like 'FAIL*' } | ForEach-Object { $_.Substring(6).Split(':', 2)[1].Trim() }) -join '; ') }), $(if ($want[$n]) { 'pass' } else { 'fail' })) }
  Remove-Item $d -Recurse -Force -ErrorAction SilentlyContinue
  Write-Output "self-test: $right of $($want.Count) right"; if ($right -ne $want.Count) { exit 1 }; exit 0
}

$fails = 0
foreach ($n in $Names) { $r = Test-PickupLauncher $n $Desktop; $r | ForEach-Object { Write-Output $_ }; $fails += @($r | Where-Object { $_ -like 'FAIL*' }).Count }
# the self-handoffs this folder can see must start the shortcut, never a .bat (the Welder's Helper's is checked in its own folder)
$hs = @{ 'Dirt Sandbox' = (Join-Path $env:USERPROFILE 'dirt-sandbox\web_walls\dev\handoff.ps1'); 'Home Network' = (Join-Path $env:USERPROFILE 'Documents\Home Network Security\tools\handoff.ps1') }
foreach ($n in $hs.Keys) { if (-not ($Names -contains $n) -or -not (Test-Path $hs[$n])) { continue }; $t = Get-Content $hs[$n] -Raw
  $g = $t.Contains("$n - Pick Up Where I Left Off.lnk") -and -not ($t -match "Start-Process[^\r\n]*\.bat"); if (-not $g) { $fails++ }
  Write-Output ($(if ($g) { 'ok    ' } else { 'FAIL  ' }) + "$n : its self-handoff ($($hs[$n])) starts the shortcut, not a .bat") }
Write-Output $(if ($fails) { "$fails FAIL" } else { 'all launchers open PowerShell 7 in Windows Terminal' }); if ($fails) { exit 1 }; exit 0
