# Entwicklungsumgebung einrichten.
#
# Einziger Zweck bislang: Rusts Buildordner von OneDrive fortschaffen.
#
# `desktop/src-tauri/target/` wird schnell mehrere Gigabyte gross und aendert sich bei
# jedem Uebersetzen. Liegt er im OneDrive-Ordner, laedt der Synchronisierdienst
# das alles hoch — dauerhaft, im Hintergrund, fuer Dateien, die niemand
# aufheben will. Junctions oder Symlinks helfen hier nicht zuverlaessig (siehe
# MutexxVocalRemover, CLAUDE.md, Punkt 4), deshalb der Weg ueber Cargo selbst.
#
# Die erzeugte .cargo/config.toml ist geraeteabhaengig und steht deshalb in
# .gitignore. Nach jedem frischen Klon einmal ausfuehren:
#
#   pwsh -File scripts/dev-setup.ps1

$ErrorActionPreference = 'Stop'

$repo = Split-Path -Parent $PSScriptRoot
$zielBasis = Join-Path $env:LOCALAPPDATA 'Mutexx Production\Build\MutexxAdvertiser'
$cargoDir = Join-Path $repo '.cargo'
$configPfad = Join-Path $cargoDir 'config.toml'

New-Item -ItemType Directory -Force -Path $zielBasis | Out-Null
New-Item -ItemType Directory -Force -Path $cargoDir | Out-Null

# In TOML ist der Backslash ein Escape-Zeichen — verdoppeln, sonst schlaegt
# Cargo beim Lesen fehl oder landet an einer anderen Stelle.
$zielToml = $zielBasis -replace '\\', '\\'

@"
# Erzeugt von scripts/dev-setup.ps1 — nicht von Hand aendern, nicht einchecken.
# Haelt Rusts Buildordner aus dem OneDrive-Ordner heraus.
[build]
target-dir = "$zielToml"
"@ | Set-Content -Path $configPfad -Encoding utf8

Write-Host "Buildordner liegt jetzt unter:" -ForegroundColor Green
Write-Host "  $zielBasis"
Write-Host ""
Write-Host "Naechster Schritt: cd desktop; npm install; npm run dev"
