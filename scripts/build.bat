@echo off
setlocal
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0build-soda-osint.ps1"
if errorlevel 1 (
  echo [SODA] Build failed.
  pause
  exit /b 1
)
echo [SODA] Build successful.
pause
