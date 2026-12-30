@echo off
setlocal
cd /d "%~dp0"

echo [SODA] Installing pipx...
py -m pip install --user pipx
if errorlevel 1 goto :error

echo [SODA] Installing uv...
py -m pipx install uv
if errorlevel 1 (
    echo [SODA] uv may already be installed. Checking PATH...
    where uv >nul 2>nul
    if errorlevel 1 goto :error
)

echo [SODA] Running uv sync...
uv sync
if errorlevel 1 goto :error

echo [SODA] Running GNU build...
call "%~dp0scripts\build.bat"
if errorlevel 1 goto :error

echo [SODA] Installation completed successfully.
pause
exit /b 0

:error
echo [SODA] Installation failed. Check the error above.
echo [SODA] Ensure Python, pipx, uv, CMake, Ninja, GCC and G++ are available.
pause
exit /b 1
