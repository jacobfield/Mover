# Mover Setup Script - Adds to Windows Startup
# Run this script as Administrator for best results

param(
    [switch]$Install,
    [switch]$Uninstall,
    [switch]$Status
)

$appName = "Mover"
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$exePath = Join-Path $scriptPath "dist\Mover.exe"
$startupPath = [Environment]::GetFolderPath('Startup')
$shortcutPath = Join-Path $startupPath "Mover.lnk"

function Show-Status {
    Write-Host "`n=== Mover Status ===" -ForegroundColor Cyan
    
    if (Test-Path $exePath) {
        Write-Host "[OK] Executable exists: $exePath" -ForegroundColor Green
    } else {
        Write-Host "[!] Executable not found. Run build.bat first." -ForegroundColor Yellow
    }
    
    if (Test-Path $shortcutPath) {
        Write-Host "[OK] Startup shortcut installed" -ForegroundColor Green
    } else {
        Write-Host "[!] Not configured for startup" -ForegroundColor Yellow
    }
    
    $process = Get-Process -Name "Mover" -ErrorAction SilentlyContinue
    if ($process) {
        Write-Host "[OK] Mover is currently running (PID: $($process.Id))" -ForegroundColor Green
    } else {
        Write-Host "[!] Mover is not running" -ForegroundColor Yellow
    }
    Write-Host ""
}

function Install-Startup {
    if (-not (Test-Path $exePath)) {
        Write-Host "ERROR: Executable not found at $exePath" -ForegroundColor Red
        Write-Host "Please run build.bat first to create the executable." -ForegroundColor Yellow
        return
    }
    
    Write-Host "Installing Mover to Windows startup..." -ForegroundColor Cyan
    
    # Create shortcut
    $shell = New-Object -ComObject WScript.Shell
    $shortcut = $shell.CreateShortcut($shortcutPath)
    $shortcut.TargetPath = $exePath
    $shortcut.WorkingDirectory = $scriptPath
    $shortcut.Description = "Movement Reminder - Reminds you to move every 45 minutes"
    $shortcut.Save()
    
    Write-Host "[OK] Startup shortcut created at: $shortcutPath" -ForegroundColor Green
    Write-Host "Mover will now start automatically when Windows starts." -ForegroundColor Green
}

function Uninstall-Startup {
    Write-Host "Removing Mover from Windows startup..." -ForegroundColor Cyan
    
    if (Test-Path $shortcutPath) {
        Remove-Item $shortcutPath -Force
        Write-Host "[OK] Startup shortcut removed" -ForegroundColor Green
    } else {
        Write-Host "Startup shortcut not found - nothing to remove" -ForegroundColor Yellow
    }
    
    # Stop running instance
    $process = Get-Process -Name "Mover" -ErrorAction SilentlyContinue
    if ($process) {
        Stop-Process -Name "Mover" -Force
        Write-Host "[OK] Stopped running Mover process" -ForegroundColor Green
    }
}

# Main logic
if ($Install) {
    Install-Startup
    Show-Status
} elseif ($Uninstall) {
    Uninstall-Startup
    Show-Status
} elseif ($Status) {
    Show-Status
} else {
    Write-Host @"

===========================================
  Mover Setup Utility
===========================================

Usage:
  .\setup.ps1 -Install    Add Mover to Windows startup
  .\setup.ps1 -Uninstall  Remove Mover from startup
  .\setup.ps1 -Status     Check current status

"@ -ForegroundColor Cyan
    Show-Status
}
