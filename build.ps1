# Script de build do BottonMaker Studio (Executável + Instalador Windows)
$ErrorActionPreference = "Stop"

Write-Host "1/2 Compilando BottonMaker.exe com PyInstaller..." -ForegroundColor Cyan
python -m PyInstaller `
  --noconsole `
  --onefile `
  --clean `
  --name "BottonMaker" `
  --icon "assets/app_icon.ico" `
  --add-data "editor_bottons.html;." `
  --add-data "jspdf.umd.min.js;." `
  --add-data "assets/app_icon.ico;." `
  --add-data "assets/app_icon.png;." `
  app_desktop.py

$isccPaths = @(
  "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe",
  "C:\Program Files (x86)\Inno Setup 6\ISCC.exe",
  "C:\Program Files\Inno Setup 6\ISCC.exe"
)

$iscc = $isccPaths | Where-Object { Test-Path $_ } | Select-Object -First 1

if ($iscc) {
  Write-Host "2/2 Compilando instalador BottonMaker_Setup.exe com Inno Setup..." -ForegroundColor Cyan
  & $iscc "BottonMaker_Installer.iss"
  Write-Host ""
  Write-Host "Concluido! Arquivos gerados:" -ForegroundColor Green
  Write-Host " - Executavel: dist\BottonMaker.exe"
  Write-Host " - Instalador: release\BottonMaker_Setup.exe"
} else {
  Write-Host "Aviso: Inno Setup 6 nao encontrado. Apenas dist\BottonMaker.exe foi gerado." -ForegroundColor Yellow
  Write-Host "Instale com: winget install JRSoftware.InnoSetup"
}
