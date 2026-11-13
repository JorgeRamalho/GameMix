# Gera GameMix.exe (Windows) com PyInstaller
$ErrorActionPreference = "Stop"
$PythonDir = Split-Path -Parent $PSScriptRoot
Set-Location $PythonDir

$Py = "C:\Python315\python.exe"
if (-not (Test-Path $Py)) {
    $Py = (Get-Command python -ErrorAction SilentlyContinue).Source
}
if (-not $Py) { throw "Python não encontrado. Instale Python 3.10+." }

& $Py -m pip install -q -r requirements.txt pyinstaller
& $Py -m PyInstaller --noconfirm --onefile --windowed --name GameMix main.py

Write-Host "Build concluído: $PythonDir\dist\GameMix.exe"
