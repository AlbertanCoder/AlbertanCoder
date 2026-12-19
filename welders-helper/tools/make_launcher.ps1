# Makes (or remakes) this project's desktop launcher the one allowed way (Shad, 19 Dec 2026): a SHORTCUT that opens ONE Windows Terminal
# window running the pick-up script in PowerShell 7. Never a .bat or .cmd: Windows always runs those in a Command Prompt console first.
# Removes an old .bat or .cmd of the same name from the Desktop, then checks the shortcut (dev\check_launchers.ps1 checks all three).
#   powershell -NoProfile -File make_launcher.ps1 -Name "Dirt Sandbox" -Folder C:\Users\SHADHUNTER\dirt-sandbox -PromptFile <pickup_prompt.txt>
param([Parameter(Mandatory)][string]$Name, [Parameter(Mandatory)][string]$Folder, [Parameter(Mandatory)][string]$PromptFile, [string]$Model = 'claude-opus-5-5')
. (Join-Path $PSScriptRoot 'launchers.ps1')
$ps = Join-Path $PSScriptRoot 'pickup.ps1'; $desk = [Environment]::GetFolderPath('Desktop')
$lnk = New-PickupShortcut -Name $Name -Script $ps -ScriptArgs "-Name `"$Name`" -Folder `"$Folder`" -PromptFile `"$PromptFile`" -Model $Model" -WorkDir $Folder -Description "$Name - pick up where I left off (Windows Terminal, PowerShell 7)"
Write-Output "made $lnk"
foreach ($x in '.bat', '.cmd') { $old = Join-Path $desk "$Name$($script:LaunchSuffix)$x"; if (Test-Path $old) { Remove-Item $old -Force; Write-Output "removed the old $(Split-Path $old -Leaf)" } }
$r = Test-PickupLauncher $Name; $r | ForEach-Object { Write-Output $_ }; if ($r | Where-Object { $_ -like 'FAIL*' }) { exit 1 }
