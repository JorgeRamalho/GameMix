# Copia GameMix.exe para downloads/ (servido pelo site na nuvem)
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Exe = Join-Path $Root "python\dist\GameMix.exe"
if (-not (Test-Path $Exe)) {
    Write-Host "Gere o exe primeiro: cd python; .\scripts\build_exe.ps1"
    exit 1
}
$Dest = Join-Path $Root "downloads\GameMix.exe"
New-Item -ItemType Directory -Force -Path (Split-Path $Dest) | Out-Null
Copy-Item $Exe $Dest -Force
Write-Host "Pronto: $Dest"
Write-Host "Suba para GitHub/Netlify e abra /pages/baixar.html"
