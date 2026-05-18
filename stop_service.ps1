# Powershell script to stop AEGIS AI Background Services
$AppPath = "e:\XGBoost (2)\XGBoost"
Set-Location $AppPath

Write-Host "====================================================" -ForegroundColor Yellow
Write-Host "   Stopping AEGIS AI Background Services..." -ForegroundColor Yellow
Write-Host "====================================================" -ForegroundColor Yellow

# 1. Kill the loop process (start_service.ps1 daemon)
$PowershellProcesses = Get-CimInstance Win32_Process -Filter "name = 'powershell.exe' and commandline like '%start_service.ps1%'" -ErrorAction SilentlyContinue
if ($PowershellProcesses) {
    foreach ($p in $PowershellProcesses) {
        Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue
        Write-Host "[x] Stopped Daemon Monitor Loop (PID: $($p.ProcessId))" -ForegroundColor Green
    }
} else {
    Write-Host "[-] Daemon Monitor Loop is not running." -ForegroundColor Gray
}

# 2. Kill the Flask App process (python app.py)
$FlaskProcesses = Get-CimInstance Win32_Process -Filter "name = 'python.exe' and commandline like '%app.py%'" -ErrorAction SilentlyContinue
if ($FlaskProcesses) {
    foreach ($p in $FlaskProcesses) {
        Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue
        Write-Host "[x] Stopped Flask Application (PID: $($p.ProcessId))" -ForegroundColor Green
    }
} else {
    Write-Host "[-] Flask Application is not running." -ForegroundColor Gray
}

# 3. Kill the SSH tunnel process (ssh serveo.net)
$SshProcesses = Get-CimInstance Win32_Process -Filter "name = 'ssh.exe' and commandline like '%serveo.net%'" -ErrorAction SilentlyContinue
if ($SshProcesses) {
    foreach ($p in $SshProcesses) {
        Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue
        Write-Host "[x] Stopped Serveo SSH Tunnel (PID: $($p.ProcessId))" -ForegroundColor Green
    }
} else {
    Write-Host "[-] Serveo SSH Tunnel is not running." -ForegroundColor Gray
}

Write-Host "====================================================" -ForegroundColor Green
Write-Host "   All background services successfully shut down." -ForegroundColor Green
Write-Host "====================================================" -ForegroundColor Green
