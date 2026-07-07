<#
Run this in PowerShell to create a virtual environment and install dependencies.
Usage: .\scripts\setup_env.ps1
#>
Set-Location -Path "$PSScriptRoot\.."

# Try to use the Windows launcher
py -3 -m venv .venv

if (-Not (Test-Path -Path .venv\Scripts\python.exe)) {
    Write-Error "Virtual environment not created. Ensure Python is installed and available as 'py' or 'python'."
    exit 1
}

.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -r requirements.txt
