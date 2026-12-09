param(
    [ValidateSet("book","clean")][string]$Target = "book"
)
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Push-Location $Root
try {
    $miktexBin = @(
        (Join-Path $env:LOCALAPPDATA "Programs\MiKTeX\miktex\bin\x64"),
        "C:\Program Files\MiKTeX\miktex\bin\x64"
    ) | Where-Object { Test-Path "$_\xelatex.exe" } | Select-Object -First 1
    if ($miktexBin -and ($env:PATH -notlike "*$miktexBin*")) {
        $env:PATH = "$miktexBin;$env:PATH"
    }
    if (-not (Get-Command xelatex -ErrorAction SilentlyContinue)) {
        throw "xelatex not found. Please install MiKTeX or TeX Live."
    }
    if ($Target -eq "clean") {
        Remove-Item -Recurse -Force build -ErrorAction SilentlyContinue
        Write-Host "Cleaned build/"
        return
    }
    New-Item -ItemType Directory -Force build, output | Out-Null
    & xelatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
    if ($LASTEXITCODE -ne 0) { throw "xelatex pass 1 failed" }
    if (Get-Command biber -ErrorAction SilentlyContinue) {
        & biber --input-directory=build --output-directory=build main
        if ($LASTEXITCODE -ne 0) { throw "biber failed" }
    }
    & xelatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
    if ($LASTEXITCODE -ne 0) { throw "xelatex pass 2 failed" }
    & xelatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
    if ($LASTEXITCODE -ne 0) { throw "xelatex pass 3 failed" }
    Copy-Item "build/main.pdf" "output/mathematics.pdf" -Force
    Write-Host "OK: output/mathematics.pdf"
} finally { Pop-Location }
