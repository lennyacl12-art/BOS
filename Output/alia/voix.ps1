param([switch]$Cle, [string]$Fais, [string]$Joue, [switch]$Transcris)
$ErrorActionPreference = 'Stop'
$d = Join-Path $env:LOCALAPPDATA 'Alia'
$coffre = Join-Path $d 'voix.key'
$liste = Join-Path $d 'voix-modeles.txt'
$sons = Join-Path $d 'sons'
$api = 'https://generativelanguage.googleapis.com/v1beta/'
function Rend($t) { [Console]::Out.WriteLine($t); [Console]::Out.Flush() }
function Entree() { (New-Object IO.StreamReader([Console]::OpenStandardInput(), [Text.Encoding]::UTF8)).ReadToEnd().Trim() }
function Son($id, $ext) { if ($id -notmatch '^[0-9a-f]{8,20}$') { throw 'nom refuse' }; Join-Path $sons ($id + $ext) }
function Appelle($chemin, $corps, $k) {
  $q = [Net.HttpWebRequest]::Create($api + $chemin)
  $q.Headers.Add('x-goog-api-key', $k); $q.Timeout = 90000; $q.ReadWriteTimeout = 90000
  try {
    if ($corps) {
      $b = [Text.Encoding]::UTF8.GetBytes($corps); $q.Method = 'POST'; $q.ContentType = 'application/json; charset=utf-8'
      $s = $q.GetRequestStream(); $s.Write($b, 0, $b.Length); $s.Close()
    }
    $r = $q.GetResponse()
  } catch {
    $x = $_.Exception; while ($x -and -not ($x -is [Net.WebException])) { $x = $x.InnerException }
    if (-not $x -or -not $x.Response) { return @{ code = 0; texte = '' } }
    $r = $x.Response
  }
  $t = (New-Object IO.StreamReader($r.GetResponseStream(), [Text.Encoding]::UTF8)).ReadToEnd()
  $c = [int]$r.StatusCode; $r.Close()
  return @{ code = $c; texte = $t }
}
function Refusee($r) { ($r.code -in 401, 403) -or ($r.code -eq 400 -and $r.texte -match 'API_KEY|API key') }

[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor 3072
try {
  if ($Cle) {
    $k = Entree
    if ($k -notmatch '^[\w.-]{20,200}$') { Rend 'refusee'; exit }
    $r = Appelle 'models?pageSize=1000' $null $k
    if (Refusee $r) { Rend 'refusee'; exit }
    if ($r.code -ne 200) { Rend 'reseau'; exit }
    $m = [regex]::Matches($r.texte, '"name"\s*:\s*"models/([\w.-]*flash[\w.-]*tts[\w.-]*)"') | ForEach-Object { $_.Groups[1].Value } | Sort-Object -Descending -Unique
    [IO.File]::WriteAllLines($liste, [string[]]@($m))
    [IO.File]::WriteAllText($coffre, (ConvertTo-SecureString $k -AsPlainText -Force | ConvertFrom-SecureString))
    Rend 'ok'; exit
  }
  if ($Joue) {
    $j = New-Object System.Media.SoundPlayer (Son $Joue '.wav')
    $j.Load(); Rend 'L'; $j.PlaySync(); exit
  }
  if ($Transcris) {
    $f = Join-Path $d 'micro.wav'
    $b = [Convert]::ToBase64String([IO.File]::ReadAllBytes($f)); Remove-Item -LiteralPath $f
    $q = 'Transcris mot pour mot ce que dit cette personne, en francais. Reponds uniquement avec ses paroles, sans commentaire et sans repondre a sa question. Si personne ne parle, reponds seulement RIEN.'
    $corps = '{"contents":[{"parts":[{"inlineData":{"mimeType":"audio/wav","data":"' + $b + '"}},{"text":"' + $q + '"}]}]}'
    $k = (New-Object Net.NetworkCredential('', (ConvertTo-SecureString ([IO.File]::ReadAllText($coffre))))).Password
    $bilan = 'reseau'
    foreach ($m in 'gemini-3.5-flash-lite', 'gemini-3.1-flash-lite', 'gemini-flash-lite-latest', 'gemini-2.5-flash') {
      $r = Appelle ('models/' + $m + ':generateContent') $corps $k
      if (Refusee $r) { $bilan = 'refusee'; break }
      if ($r.code -eq 429) { $bilan = 'quota'; continue }
      if ($r.code -ne 200) { continue }
      $t = (@((ConvertFrom-Json $r.texte).candidates)[0].content.parts | Where-Object { $_.text -and -not $_.thought } | ForEach-Object { $_.text }) -join ' '
      $bilan = 'ok ' + [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes([string]$t)); break
    }
    Rend $bilan; exit
  }
  $null = Son $Fais ''
  $corps = @{ contents = @(@{ parts = @(@{ text = (Entree) }) }); generationConfig = @{ responseModalities = @('AUDIO'); speechConfig = @{ voiceConfig = @{ prebuiltVoiceConfig = @{ voiceName = 'Aoede' } } } } } | ConvertTo-Json -Depth 9 -Compress
  $k = (New-Object Net.NetworkCredential('', (ConvertTo-SecureString ([IO.File]::ReadAllText($coffre))))).Password
  $modeles = @('gemini-3.8-flash-tts')
  if (Test-Path -LiteralPath $liste) { $modeles += @([IO.File]::ReadAllLines($liste) | Where-Object { $_ -and $_ -ne $modeles[0] }) }
  $bilan = 'reseau'
  foreach ($m in ($modeles | Select-Object -First 4)) {
    $r = Appelle ('models/' + $m + ':generateContent') $corps $k
    if (Refusee $r) { $bilan = 'refusee'; break }
    if ($r.code -eq 429) { if ($bilan -ne 'minute') { $bilan = if ($r.texte -match 'per ?minute') { 'minute' } else { 'quota' } }; continue }
    if ($r.code -ne 200) { continue }
    $x = [regex]::Match($r.texte, '"data"\s*:\s*"([^"]+)"')
    if (-not $x.Success) { continue }
    [IO.Directory]::CreateDirectory($sons) | Out-Null
    $o = [Convert]::FromBase64String($x.Groups[1].Value); $n = 0
    for ($i = 0; $i -lt $o.Length; $i += 393216) {
      $p = New-Object byte[] ([Math]::Min(393216, $o.Length - $i)); [Array]::Copy($o, $i, $p, 0, $p.Length)
      [IO.File]::WriteAllBytes((Son $Fais ('.' + $n + '.brut')), $p); $n++
    }
    $bilan = 'ok ' + $n; break
  }
  Rend $bilan
} catch { Rend ('erreur ' + $_.Exception.Message) }