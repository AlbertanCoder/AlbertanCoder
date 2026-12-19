# The desktop button's launcher (Shad, 19 Dec 2026): ONE Windows Terminal window per project, PowerShell 7 in it, Claude Code with
# Remote Control on, carrying on from the project's bookmark. The desktop .bat only asks Windows Terminal (wt.exe) for a new window
# running this script. The prompt is read here from a text file and never put on wt.exe's command line: Windows Terminal reads every
# ";" there as "open another tab", even inside quotes (the 18 Dec bug).
#   pwsh -NoProfile -File pickup.ps1 -Name "Dirt Sandbox" -Folder C:\Users\SHADHUNTER\dirt-sandbox -PromptFile <file> [-Bat <the .bat's name>] [-Test]
# One window per project, before Claude starts (windows.ps1):
#   - another Claude window of this project that is idle is closed (Claude Code's own records say busy or idle);
#   - one that is busy is kept and THIS window closes instead (never two working sessions), unless it is the session handing over to
#     this one (handoff.ps1 wrote %TEMP%\claude-pickup-<name>.handover with its process id); handoff.ps1 then closes that one;
#   - leftover windows of the old .bat (sitting on "Press any key") are closed.
# When Claude ends (a handover ends it, or /exit), this window closes by itself. If Claude stopped within 20 seconds with an error, it
# waits for Enter first, so the error can be read.
# -Test (dev/test_pickup.ps1): the same window, the same checks (reported, nothing closed), then Claude starts under "<name> (launch test)"
#   with a one-word test prompt, so nothing real is touched; writes %TEMP%\claude-pickup-<name>.test.txt for the test to read.
param([Parameter(Mandatory)][string]$Name, [Parameter(Mandatory)][string]$Folder, [Parameter(Mandatory)][string]$PromptFile,
      [string]$Bat = '', [string]$Model = 'claude-opus-5-5', [switch]$Test)
$ErrorActionPreference = 'Stop'
$Host.UI.RawUI.WindowTitle = $Name
. (Join-Path $PSScriptRoot 'windows.ps1')
function Stop-Here([string]$why) { Write-Host $why -ForegroundColor Yellow; Read-Host 'Press Enter to close this window' | Out-Null; exit 1 }
if (-not (Test-Path -LiteralPath $Folder)) { Stop-Here "Could not find the folder $Folder" }
if (-not (Test-Path -LiteralPath $PromptFile)) { Stop-Here "Could not find the prompt file $PromptFile" }
$prompt = ((Get-Content -LiteralPath $PromptFile -Encoding utf8) -join ' ').Trim()
$safe = $Name -replace '[^\w]+', '-'
$flag = Join-Path $env:TEMP "claude-pickup-$safe.handover"
$handing = 0; if (Test-Path $flag) { if (((Get-Date) - (Get-Item $flag).LastWriteTime).TotalMinutes -lt 10) { $handing = [int](Get-Content $flag -Raw).Trim() }; Remove-Item $flag -Force }
Write-Host "$Name : one window per project; checking for other windows of this project..."
$said = @()
foreach ($s in Get-ProjectSessions $Folder) {
  if ($s.Pid -eq $handing) { $said += "Claude $($s.Pid): the session handing over to this one (it closes itself)"; continue }
  if ($s.Status -eq 'busy') {
    if ($Test) { $said += "Claude $($s.Pid) is busy: a real start would keep it and close this window"; continue }
    Write-Host "$Name is already working in another window (Claude process $($s.Pid), busy). Keeping that one: never two working sessions on one project." -ForegroundColor Yellow
    Write-Host 'This window closes in 15 seconds.'; Start-Sleep -Seconds 15; exit 0
  }
  if ($Test) { $said += "Claude $($s.Pid) is idle: a real start would close it"; continue }
  $said += Close-ClaudeWindow $s.Pid
}
if (-not $Test) { $n = Close-LeftoverWindows $Bat $Name; if ($n) { $said += "closed $n leftover window(s) with no Claude in them" } }
foreach ($l in $said) { Write-Host "  $l" }
Set-Location -LiteralPath $Folder
$rc = $Name
if ($Test) {
  Add-Type -Namespace PickUp -Name W -MemberDefinition '[DllImport("kernel32.dll")] public static extern IntPtr GetConsoleWindow(); [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern int GetClassName(IntPtr h, System.Text.StringBuilder s, int n);'
  $sb = [Text.StringBuilder]::new(256); [void][PickUp.W]::GetClassName([PickUp.W]::GetConsoleWindow(), $sb, 256)
  $raw = Get-Content -LiteralPath $PromptFile -Raw -Encoding utf8
  @("PowerShell $($PSVersionTable.PSVersion)", "window class $sb", "Windows Terminal session $([bool]$env:WT_SESSION)",
    "prompt characters $($prompt.Length), semicolons $(($prompt.ToCharArray() | Where-Object { $_ -eq ';' }).Count) (file $(($raw.ToCharArray() | Where-Object { $_ -eq ';' }).Count))",
    "prompt starts: $($prompt.Substring(0, [Math]::Min(70, $prompt.Length)))", "prompt ends: $($prompt.Substring([Math]::Max(0, $prompt.Length - 70)))",
    "folder $((Get-Location).Path)", "claude $((& claude --version) -join ' ')", "remote control flag offered: $([bool]((& claude --help) -match '--remote-control'))") + $said |
    Set-Content -LiteralPath (Join-Path $env:TEMP "claude-pickup-$safe.test.txt") -Encoding utf8
  $rc = "$Name (launch test)"
  $prompt = 'This is only a launch test of the desktop pick-up button. Reply with the single word ready and do nothing else: no tools, no files.'
}
Write-Host "Starting Claude Code in $Folder, Remote Control on as ""$rc""..."
$t0 = Get-Date
& claude --model $Model "--remote-control=$rc" $prompt
$code = $LASTEXITCODE
$note = Join-Path $env:TEMP "claude-pickup-close-$PID"; if (Test-Path $note) { Remove-Item $note -Force; exit 0 }   # (ended on purpose: a handover, or the one-window rule)
if ($code -and ((Get-Date) - $t0).TotalSeconds -lt 20) { Stop-Here "Claude stopped early (exit code $code)." }
exit 0
