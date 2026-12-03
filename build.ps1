# Script de build do BottonMaker Studio (Windows + PWA + Android)
$ErrorActionPreference = "Stop"

Write-Host "1/4 Sincronizando interface para PWA (docs/) e Android..." -ForegroundColor Cyan
Copy-Item -Force "editor_bottons.html" "docs\index.html"
Copy-Item -Force "jspdf.umd.min.js" "docs\jspdf.umd.min.js"
Copy-Item -Force "editor_bottons.html" "android\app\src\main\assets\editor_bottons.html"
Copy-Item -Force "jspdf.umd.min.js" "android\app\src\main\assets\jspdf.umd.min.js"

Write-Host "2/4 Compilando BottonMaker.exe com PyInstaller..." -ForegroundColor Cyan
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
  Write-Host "3/4 Compilando instalador Windows (BottonMaker_Setup.exe)..." -ForegroundColor Cyan
  & $iscc "BottonMaker_Installer.iss"
} else {
  Write-Host "Aviso: Inno Setup 6 nao encontrado. Pulando instalador Windows." -ForegroundColor Yellow
}

if (Test-Path "android\gradlew.bat") {
  Write-Host "4/4 Compilando APK Android (BottonMaker_Android.apk)..." -ForegroundColor Cyan
  Push-Location "android"
  try {
    .\gradlew.bat assembleRelease --no-daemon
  } finally {
    Pop-Location
  }
  $apk = "android\app\build\outputs\apk\release\app-release.apk"
  if (Test-Path $apk) {
    New-Item -ItemType Directory -Force -Path "release" | Out-Null
    Copy-Item -Force $apk "release\BottonMaker_Android_v1.1.0.apk"
  }
}

Write-Host ""
Write-Host "Concluido! Arquivos gerados em dist/ e release/:" -ForegroundColor Green
Write-Host " - Windows Executavel: dist\BottonMaker.exe"
Write-Host " - Windows Instalador: release\BottonMaker_Setup.exe"
Write-Host " - Android APK:        release\BottonMaker_Android_v1.1.0.apk"
Write-Host " - PWA (GitHub Pages): docs\index.html"
