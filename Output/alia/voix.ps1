param([switch]$Cle, [string]$Fais, [string]$Joue, [switch]$Transcris, [switch]$Service, [switch]$Net, [switch]$Etat, [switch]$Guette)
$ErrorActionPreference = 'Stop'
$d = Join-Path $env:USERPROFILE '.alia'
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
function Cle() { (New-Object Net.NetworkCredential('', (ConvertTo-SecureString ([IO.File]::ReadAllText($coffre).Trim())))).Password }
function Corps($t) { @{ contents = @(@{ parts = @(@{ text = $t }) }); generationConfig = @{ responseModalities = @('AUDIO'); speechConfig = @{ voiceConfig = @{ prebuiltVoiceConfig = @{ voiceName = 'Aoede' } } } } } | ConvertTo-Json -Depth 9 -Compress }
function Modeles() { $l = @('gemini-3.8-flash-tts'); if (Test-Path -LiteralPath $liste) { $l += @([IO.File]::ReadAllLines($liste) | Where-Object { $_ -and $_ -ne $l[0] }) }; $l | Select-Object -First 4 }
# la voix sort au fur et a mesure, sans attendre la fin de la phrase
function Parle($t, $k) {
  $corps = [Text.Encoding]::UTF8.GetBytes((Corps $t)); $bilan = 'reseau'
  foreach ($m in Modeles) {
    $q = [Net.HttpWebRequest]::Create($api + 'models/' + $m + ':streamGenerateContent?alt=sse')
    $q.Headers.Add('x-goog-api-key', $k); $q.Timeout = 20000; $q.ReadWriteTimeout = 30000; $q.Method = 'POST'; $q.ContentType = 'application/json; charset=utf-8'
    try { $s = $q.GetRequestStream(); $s.Write($corps, 0, $corps.Length); $s.Close(); $r = $q.GetResponse() }
    catch {
      $x = $_.Exception; while ($x -and -not ($x -is [Net.WebException])) { $x = $x.InnerException }
      if (-not $x -or -not $x.Response) { continue }
      $c = [int]$x.Response.StatusCode; $e = (New-Object IO.StreamReader($x.Response.GetResponseStream())).ReadToEnd(); $x.Response.Close()
      if (Refusee @{ code = $c; texte = $e }) { Rend 'refusee'; return }
      if ($c -eq 429 -and $bilan -ne 'minute') { $bilan = if ($e -match 'per ?minute') { 'minute' } else { 'quota' } }
      continue
    }
    $f = New-Object IO.StreamReader($r.GetResponseStream(), [Text.Encoding]::UTF8); $n = 0
    while ($null -ne ($l = $f.ReadLine())) {
      foreach ($x in [regex]::Matches($l, '"data"\s*:\s*"([^"]+)"')) { $b = $x.Groups[1].Value; if (-not $n) { Rend ('M ' + $m) }; $n++; for ($i = 0; $i -lt $b.Length; $i += 60000) { Rend ('B' + $b.Substring($i, [Math]::Min(60000, $b.Length - $i))) } }
    }
    $r.Close(); if ($n) { Rend 'ok'; return }
  }
  Rend $bilan
}
function Ecoute() {
  $fin = Join-Path $d 'micro.fin'
  if (Test-Path -LiteralPath $fin) { Remove-Item -LiteralPath $fin }
  $e = [Micro]::Ouvre()
  if ($e -ne 0) { Rend ('micro ' + $e); return }
  Rend 'E'
  $voix = New-Object IO.MemoryStream; $niv = New-Object 'Collections.Generic.List[double]'
  $parle = 0; $dernier = 0; $n = 0; $force = $false; $crete = 0.0; $mont = [Diagnostics.Stopwatch]::StartNew()
  while ($true) {
    $b = [Micro]::Lis()
    if (-not $b) { if ($mont.ElapsedMilliseconds -gt $n * 100 + 5000) { [Micro]::Ferme(); Rend 'micro muet'; return }; Start-Sleep -Milliseconds 20; continue }
    $n++; $voix.Write($b, 0, $b.Length); $v = [Micro]::Niveau($b); $niv.Add($v); if ($niv.Count -gt 30) { $niv.RemoveAt(0) }; if ($v -gt $crete) { $crete = $v }
    $bas = ($niv | Measure-Object -Minimum).Minimum
    if ($v -gt [Math]::Max(0.0035, $bas * 3)) { $parle++; $dernier = $n }
    Rend ('N' + [int]($v * 1000))
    if (Test-Path -LiteralPath $fin) { $force = $true; Remove-Item -LiteralPath $fin; break }
    if ($parle -gt 2) { if ($n - $dernier -ge 9) { break } } elseif ($n -ge 90) { break }
    if ($n -ge 400) { break }
  }
  [Micro]::Ferme()
  if ($parle -le 2 -and -not $force) { Rend ('silence ' + [int]($crete * 10000)); return }
  Rend 'T'; Rend (Transcrit ([Micro]::Wav($voix.ToArray())))
}
function Lit($u) {
  $q = [Net.HttpWebRequest]::Create($u); $q.UserAgent = 'Alia/1.0 (assistante personnelle)'; $q.Timeout = 12000; $q.ReadWriteTimeout = 12000
  $r = $q.GetResponse(); $t = (New-Object IO.StreamReader($r.GetResponseStream(), [Text.Encoding]::UTF8)).ReadToEnd(); $r.Close(); return $t
}
function Transcrit([byte[]]$son) {
  $q = 'Transcris mot pour mot ce que dit cette personne, en francais. Reponds uniquement avec ses paroles, sans commentaire et sans repondre a sa question. Si personne ne parle, reponds seulement RIEN.'
  $corps = '{"contents":[{"parts":[{"inlineData":{"mimeType":"audio/wav","data":"' + [Convert]::ToBase64String($son) + '"}},{"text":"' + $q + '"}]}]}'
  $k = Cle
  $bilan = 'reseau'
  foreach ($m in 'gemini-3.5-flash-lite', 'gemini-3.1-flash-lite', 'gemini-flash-lite-latest', 'gemini-3.6-flash') {
    $r = Appelle ('models/' + $m + ':generateContent') $corps $k
    if (Refusee $r) { return 'refusee' }
    if ($r.code -eq 429) { $bilan = 'quota'; continue }
    if ($r.code -ne 200) { continue }
    $t = (@((ConvertFrom-Json $r.texte).candidates)[0].content.parts | Where-Object { $_.text -and -not $_.thought } | ForEach-Object { $_.text }) -join ' '
    return 'ok ' + [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes([string]$t))
  }
  return $bilan
}
$csharp = @'
using System; using System.IO; using System.Runtime.InteropServices;
public static class Micro {
  [StructLayout(LayoutKind.Sequential)] struct Fmt { public ushort genre, voies; public uint freq, debit; public ushort bloc, bits, extra; }
  [StructLayout(LayoutKind.Sequential)] struct Hdr { public IntPtr data; public uint taille, lus; public IntPtr user; public uint etat, boucles; public IntPtr suite, reserve; }
  [DllImport("winmm.dll")] static extern int waveInOpen(out IntPtr h, uint id, ref Fmt f, IntPtr rappel, IntPtr instance, uint mode);
  [DllImport("winmm.dll")] static extern int waveInPrepareHeader(IntPtr h, IntPtr b, int t);
  [DllImport("winmm.dll")] static extern int waveInUnprepareHeader(IntPtr h, IntPtr b, int t);
  [DllImport("winmm.dll")] static extern int waveInAddBuffer(IntPtr h, IntPtr b, int t);
  [DllImport("winmm.dll")] static extern int waveInStart(IntPtr h);
  [DllImport("winmm.dll")] static extern int waveInReset(IntPtr h);
  [DllImport("winmm.dll")] static extern int waveInClose(IntPtr h);
  const int NB = 20, BLOC = 3200; static IntPtr micro; static IntPtr[] blocs = new IntPtr[NB]; static int rang; static int T = Marshal.SizeOf(typeof(Hdr));
  public static int Ouvre() {
    Fmt f = new Fmt(); f.genre = 1; f.voies = 1; f.freq = 16000; f.debit = 32000; f.bloc = 2; f.bits = 16;
    rang = 0; int e = waveInOpen(out micro, 0xFFFFFFFF, ref f, IntPtr.Zero, IntPtr.Zero, 0); if (e != 0) return e;
    for (int i = 0; i < NB; i++) {
      Hdr h = new Hdr(); h.data = Marshal.AllocHGlobal(BLOC); h.taille = BLOC; blocs[i] = Marshal.AllocHGlobal(T); Marshal.StructureToPtr(h, blocs[i], false);
      e = waveInPrepareHeader(micro, blocs[i], T); if (e == 0) e = waveInAddBuffer(micro, blocs[i], T); if (e != 0) return e;
    }
    return waveInStart(micro);
  }
  public static byte[] Lis() {
    Hdr h = (Hdr)Marshal.PtrToStructure(blocs[rang], typeof(Hdr)); if ((h.etat & 1) == 0) return null;
    byte[] o = new byte[h.lus]; Marshal.Copy(h.data, o, 0, o.Length); waveInAddBuffer(micro, blocs[rang], T); rang = (rang + 1) % NB; return o;
  }
  public static void Ferme() { waveInReset(micro); for (int i = 0; i < NB; i++) { Hdr h = (Hdr)Marshal.PtrToStructure(blocs[i], typeof(Hdr)); waveInUnprepareHeader(micro, blocs[i], T); Marshal.FreeHGlobal(h.data); Marshal.FreeHGlobal(blocs[i]); } waveInClose(micro); }
  public static double Niveau(byte[] o) { double m = 0, s = 0; int n = o.Length / 2; if (n == 0) return 0; for (int i = 0; i < n; i++) m += BitConverter.ToInt16(o, i * 2); m /= n; for (int i = 0; i < n; i++) { double v = (BitConverter.ToInt16(o, i * 2) - m) / 32768; s += v * v; } return Math.Sqrt(s / n); }
  public static byte[] Wav(byte[] o) {
    int c = 1; for (int i = 0; i + 1 < o.Length; i += 2) c = Math.Max(c, Math.Abs((int)BitConverter.ToInt16(o, i))); double g = Math.Max(1, Math.Min(12, 24000.0 / c));
    MemoryStream m = new MemoryStream(); BinaryWriter w = new BinaryWriter(m);
    w.Write(new char[] { 'R', 'I', 'F', 'F' }); w.Write(36 + o.Length); w.Write(new char[] { 'W', 'A', 'V', 'E', 'f', 'm', 't', ' ' }); w.Write(16); w.Write((short)1); w.Write((short)1); w.Write(16000); w.Write(32000); w.Write((short)2); w.Write((short)16); w.Write(new char[] { 'd', 'a', 't', 'a' }); w.Write(o.Length);
    for (int i = 0; i + 1 < o.Length; i += 2) w.Write((short)Math.Max(-32768, Math.Min(32767, BitConverter.ToInt16(o, i) * g)));
    w.Flush(); return m.ToArray();
  }
}
'@
function Refusee($r) { ($r.code -in 401, 403) -or ($r.code -eq 400 -and $r.texte -match 'API_KEY|API key') }

[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor 3072; [Net.ServicePointManager]::Expect100Continue = $false
try {
  if ($Cle) {
    $k = Entree
    if ($k -notmatch '^[\w.-]{20,200}$') { Rend 'refusee'; exit }
    $r = Appelle 'models?pageSize=1000' $null $k
    if (Refusee $r) { Rend 'refusee'; exit }
    if ($r.code -ne 200) { Rend 'reseau'; exit }
    $m = [regex]::Matches($r.texte, '"name"\s*:\s*"models/([\w.-]*flash[\w.-]*tts[\w.-]*)"') | ForEach-Object { $_.Groups[1].Value } | Sort-Object -Descending -Unique
    Rend ('ok ' + (ConvertTo-SecureString $k -AsPlainText -Force | ConvertFrom-SecureString) + ' ' + (@($m) -join ',')); exit
  }
  if ($Joue) {
    $j = New-Object System.Media.SoundPlayer (Son $Joue '.wav')
    $j.Load(); Rend 'L'; $j.PlaySync(); exit
  }
  if ($Etat) {
    $e = Join-Path $d 'etat.txt'; $v = 'arret'
    if ((Test-Path -LiteralPath $e) -and -not (Test-Path -LiteralPath (Join-Path $d 'stop.txt'))) { $v = [IO.File]::ReadAllText($e).Trim() }
    $c = 'absente'; if (Test-Path -LiteralPath $coffre) { try { $null = ConvertTo-SecureString ([IO.File]::ReadAllText($coffre).Trim()); $c = 'ok' } catch { $c = 'illisible' } }
    try { [IO.File]::WriteAllText((Join-Path $d 'temoin.txt'), '1'); $w = 'ok' } catch { $w = 'refusee' }
    Rend (@{ cle = $c; ecriture = $w; ecoute = $v; fichiers = (@(Get-ChildItem -LiteralPath $d -Name) -join ' ') } | ConvertTo-Json -Compress); exit
  }
  if ($Guette) {
    $f = Join-Path $d 'reveil.txt'; $vu = ''
    while ($true) {
      if (Test-Path -LiteralPath $f) { try { $v = [IO.File]::ReadAllText($f).Trim(); if ($v -and $v -ne $vu) { $vu = $v; Rend ('R ' + $v) }; Remove-Item -LiteralPath $f } catch { } }
      Start-Sleep -Milliseconds 500
    }
  }
  if ($Transcris) {
    $f = Join-Path $d 'micro.wav'
    $o = [IO.File]::ReadAllBytes($f); Remove-Item -LiteralPath $f
    Rend (Transcrit $o); exit
  }
  if ($Service) {
    Add-Type -TypeDefinition $csharp -IgnoreWarnings
    $k = Cle; $null = Appelle 'models?pageSize=1' $null $k
    Rend 'P'
    while ($true) {
      $l = [Console]::In.ReadLine(); if ($null -eq $l) { exit }
      try { if ($l -eq 'E') { Ecoute } elseif ($l.StartsWith('D ')) { Parle ([Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($l.Substring(2)))) $k } } catch { Rend ('erreur ' + $_.Exception.Message) }
      Rend '.'
    }
  }
  if ($Net) {
    $j = ConvertFrom-Json (Entree); $q = [Uri]::EscapeDataString([string]$j.q)
    if ($j.g -eq 'meteo') {
      $l = Lit ('https://geocoding-api.open-meteo.com/v1/search?count=1&language=fr&name=' + $q)
      $v = @((ConvertFrom-Json $l).results)[0]
      if (-not $v) { Rend 'vide'; exit }
      $ci = [Globalization.CultureInfo]::InvariantCulture
      $m = Lit ('https://api.open-meteo.com/v1/forecast?timezone=auto&forecast_days=7&current=temperature_2m,apparent_temperature,weather_code,wind_speed_10m&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max,wind_speed_10m_max&latitude=' + ([double]$v.latitude).ToString($ci) + '&longitude=' + ([double]$v.longitude).ToString($ci))
      $t = '{"lieu":' + $l + ',"temps":' + $m + '}'
    }
    elseif ($j.g -eq 'actu') { if ($q) { $t = Lit ('https://news.google.com/rss/search?hl=fr&gl=FR&ceid=FR:fr&q=' + $q) } else { $t = Lit 'https://news.google.com/rss?hl=fr&gl=FR&ceid=FR:fr' } }
    elseif ($j.g -eq 'savoir') { $t = Lit ('https://fr.wikipedia.org/w/api.php?action=query&format=json&generator=search&gsrlimit=3&prop=extracts&exintro=1&explaintext=1&exlimit=3&gsrsearch=' + $q) }
    else { throw 'demande inconnue' }
    Rend ('ok ' + [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($t))); exit
  }
  $null = Son $Fais ''
  $corps = Corps (Entree)
  $k = Cle
  $bilan = 'reseau'
  foreach ($m in Modeles) {
    $r = Appelle ('models/' + $m + ':generateContent') $corps $k
    if (Refusee $r) { $bilan = 'refusee'; break }
    if ($r.code -eq 429) { if ($bilan -ne 'minute') { $bilan = if ($r.texte -match 'per ?minute') { 'minute' } else { 'quota' } }; continue }
    if ($r.code -ne 200) { continue }
    $x = [regex]::Match($r.texte, '"data"\s*:\s*"([^"]+)"')
    if (-not $x.Success) { continue }
    $b = $x.Groups[1].Value; $n = 0
    for ($i = 0; $i -lt $b.Length; $i += 60000) { Rend ('B' + $b.Substring($i, [Math]::Min(60000, $b.Length - $i))); $n++ }
    $bilan = 'ok ' + $n; break
  }
  Rend $bilan
} catch { Rend ('erreur ' + $_.Exception.Message) }