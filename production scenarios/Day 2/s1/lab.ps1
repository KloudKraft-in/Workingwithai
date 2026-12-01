<#
PRD-INC-201 harness (Windows) - thin wrapper over common\lab_engine.py
Usage: .\lab.ps1 [start|check|reset|help]
#>
param([Parameter(Position = 0)][string]$Action = "help")
$common = Join-Path $PSScriptRoot "engine\lab-common.ps1"
if (-not (Test-Path $common)) {
    Write-Host "ERROR: the 'common' folder was not found inside this scenario folder." -ForegroundColor Red
    Write-Host "Keep the scenario folder exactly as received (it must contain the engine folder)."
    exit 2
}
. $common
switch ($Action.ToLower()) {
    { $_ -in @("start", "check", "reset") } { exit (Invoke-Engine "D2-1" $_) }
    default { Write-Host "Usage: .\lab.ps1 [start|check|reset|help]" }
}
