$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..\..")
& .\.venv\Scripts\phedev.exe server
