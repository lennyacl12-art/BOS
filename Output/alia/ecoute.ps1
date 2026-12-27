param([switch]$Installer, [switch]$Retirer)
$ErrorActionPreference = 'Stop'
$d = Join-Path $env:USERPROFILE '.alia'
$auto = Join-Path ([Environment]::GetFolderPath('Startup')) 'Ecoute coucou.lnk'
$stop = Join-Path $d 'stop.txt'
function Etat($t) { [IO.File]::WriteAllText((Join-Path $d 'etat.txt'), [string]$t) }

if ($Retirer) {
  [IO.File]::WriteAllText($stop, '1')
  if (Test-Path -LiteralPath $auto) { Remove-Item -LiteralPath $auto }
  exit
}
if ($Installer) {
  if (Test-Path -LiteralPath $stop) { Remove-Item -LiteralPath $stop }
  Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.ProcessId -ne $PID -and $_.CommandLine -match 'alia.ecoute\.ps1' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
  $l = (New-Object -ComObject WScript.Shell).CreateShortcut($auto)
  $l.TargetPath = Join-Path $PSHOME 'powershell.exe'
  $l.Arguments = '-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "' + $PSCommandPath + '"'
  $l.WindowStyle = 7
  $l.Description = 'Alia attend que tu dises coucou Alia'
  $l.Save()
  Start-Process explorer.exe -ArgumentList ('"' + $auto + '"')
  exit
}

$verrou = New-Object System.Threading.Mutex($false, 'AliaEcouteCoucou2')
if (-not $verrou.WaitOne(0)) { exit }
try {
  Add-Type -AssemblyName System.Speech
  $i = [System.Speech.Recognition.SpeechRecognitionEngine]::InstalledRecognizers() | Where-Object { $_.Culture.Name -like 'fr*' } | Select-Object -First 1
  if (-not $i) { Etat 'sans-francais'; exit }
  $r = New-Object System.Speech.Recognition.SpeechRecognitionEngine($i)
  $c = New-Object System.Speech.Recognition.Choices
  $c.Add([string[]]@('coucou alia', 'coucou', 'coucou toi', 'coucou maman', 'coucou maria', 'coucou les gars', 'alia', 'bonjour', 'salut', 'beaucoup', 'au revoir', 'il y a'))
  $g = New-Object System.Speech.Recognition.GrammarBuilder
  $g.Culture = $i.Culture
  $g.Append($c)
  $r.LoadGrammar((New-Object System.Speech.Recognition.Grammar($g)))
  $r.SetInputToDefaultAudioDevice()
  Etat 'ok'
  while (-not (Test-Path -LiteralPath $stop)) {
    $x = $r.Recognize([TimeSpan]::FromSeconds(5))
    if (-not $x -or $x.Text -ne 'coucou alia') { continue }
    [IO.File]::WriteAllText((Join-Path $d 'score.txt'), [string]$x.Confidence)
    if ($x.Confidence -lt 0.7) { continue }
    [IO.File]::WriteAllText((Join-Path $d 'reveil.txt'), [string]([DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()))
    $lieux = @((Join-Path $env:APPDATA 'Microsoft\Windows\Start Menu\Programs'), (Join-Path $env:ProgramData 'Microsoft\Windows\Start Menu\Programs'), [Environment]::GetFolderPath('Desktop'))
    $app = Get-ChildItem -Path $lieux -Filter 'Alia*.lnk' -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($app) { Start-Process $app.FullName } else { Start-Process 'https://claude.ai/artifact/WyUZfxcsxCqQLFhcBypFws' }
    Start-Sleep -Seconds 6
  }
  Etat 'arret'
} catch { Etat ('erreur ' + $_.Exception.Message) }
finally { $verrou.ReleaseMutex() }