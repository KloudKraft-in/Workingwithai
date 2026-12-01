# lab-common.ps1 - shared by every scenario's lab.ps1 (Windows PowerShell 5.1+ / PowerShell 7)
$script:CommonDir = $PSScriptRoot

function Find-Python {
    foreach ($cmd in @('py', 'python', 'python3')) {
        if (Get-Command $cmd -ErrorAction SilentlyContinue) {
            $pyArgs = @(); if ($cmd -eq 'py') { $pyArgs = @('-3') }
            & $cmd @pyArgs -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" 2>$null
            if ($LASTEXITCODE -eq 0) { return [pscustomobject]@{ Exe = $cmd; PyArgs = $pyArgs } }
        }
    }
    return $null
}

function Invoke-Engine {
    param([string]$Id, [string]$Action)
    $py = Find-Python
    if (-not $py) { Write-Host "Python 3.10+ was not found. Run: .\setup\setup_windows.ps1"; return 3 }
    $pyArgs = $py.PyArgs
    & $py.Exe @pyArgs (Join-Path $script:CommonDir 'lab_engine.py') $Id $Action | Out-Host
    return [int]$LASTEXITCODE
}
