[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$Version, [string]$Bundletool=$env:BUNDLETOOL_JAR)
$ErrorActionPreference='Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
$gradle = Get-Content app/build.gradle.kts -Raw
$expectedVersion = [regex]::Match($gradle, 'val\s+releaseVersionName\s*=\s*"([^"]+)"').Groups[1].Value
if (!$expectedVersion -or $Version -ne "v$expectedVersion") { throw 'Version must match app/build.gradle.kts' }
foreach ($name in @('KEYSTORE_FILE','KEYSTORE_PASSWORD','KEY_PASSWORD','KEY_ALIAS','PLAY_UPLOAD_CERT_SHA256')) {
    if ([string]::IsNullOrWhiteSpace([Environment]::GetEnvironmentVariable($name))) { throw "Missing $name" }
}
if (!(Test-Path $env:KEYSTORE_FILE)) { throw 'Existing authorized upload keystore required' }
& "$PSScriptRoot/ci.ps1" -Bundletool $Bundletool
$bundle = @(Get-ChildItem app/build/outputs/bundle/release -Filter *.aab)
if ($bundle.Count -ne 1) { throw 'Expected exactly one AAB' }
& jarsigner -verify $bundle[0].FullName
if ($LASTEXITCODE -ne 0) { throw 'AAB signature verification failed' }
$cert = (& keytool -J-Duser.language=en -printcert -jarfile $bundle[0].FullName | Select-String 'SHA256:' | Select-Object -First 1).ToString()
$expected = $env:PLAY_UPLOAD_CERT_SHA256.Replace(':','').ToLowerInvariant()
$actual = (($cert -split 'SHA256:')[1].Trim()).Replace(':','').ToLowerInvariant()
if ($actual -ne $expected) { throw 'Upload certificate fingerprint mismatch' }
New-Item -ItemType Directory -Force dist | Out-Null
$out = Join-Path (Resolve-Path dist) "tgwsproxy-play-$Version.aab"
if (Test-Path $out) { throw 'Refusing to overwrite existing release artifact' }
Copy-Item $bundle[0].FullName $out
(Get-FileHash $out -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + (Split-Path $out -Leaf) | Set-Content "$out.sha256"
$actual | Set-Content "$out.certificate-sha256.txt"
Write-Host 'Local artifact only; no Play publication.'
