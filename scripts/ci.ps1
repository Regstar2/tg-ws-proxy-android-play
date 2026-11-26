[CmdletBinding()]
param([string]$Bundletool = $env:BUNDLETOOL_JAR)
$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
function Check { if ($LASTEXITCODE -ne 0) { throw "Command failed: $LASTEXITCODE" } }
if (!$Bundletool -or !(Test-Path $Bundletool)) { throw 'Set BUNDLETOOL_JAR to an official bundletool-all jar.' }
python scripts/check-play-source.py
Check
Push-Location native/tgwsproxy
try {
    go mod verify
    Check
    go test ./...
    Check
} finally { Pop-Location }
& .\gradlew.bat --no-daemon :app:testDebugUnitTest :app:testReleaseUnitTest :app:lintRelease :app:bundleRelease
Check
$bundle = @(Get-ChildItem app/build/outputs/bundle/release -Filter *.aab)
if ($bundle.Count -ne 1) { throw 'Expected exactly one release AAB' }
python scripts/audit-play-bundle.py $bundle[0].FullName --bundletool $Bundletool
Check
