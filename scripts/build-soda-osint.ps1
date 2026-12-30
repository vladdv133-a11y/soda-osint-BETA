$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Build = Join-Path $Root "build"

Write-Host "[SODA] Checking build tools..." -ForegroundColor Red
foreach ($Tool in @("cmake", "ninja", "gcc", "g++", "uv")) {
    if (-not (Get-Command $Tool -ErrorAction SilentlyContinue)) {
        throw "Required tool '$Tool' was not found in PATH."
    }
}

Write-Host "[SODA] Syncing Python environment with uv..." -ForegroundColor DarkRed
Push-Location $Root
try {
    uv sync
    cmake -S (Join-Path $Root "native") -B $Build -G Ninja `
        -DCMAKE_C_COMPILER=gcc -DCMAKE_CXX_COMPILER=g++
    cmake --build $Build --config Release
    Write-Host "[SODA] Build completed." -ForegroundColor Red
} finally {
    Pop-Location
}
