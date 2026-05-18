# PowerShell Daemon Script for AEGIS AI
$OutputEncoding = [System.Text.Encoding]::UTF8

$AppPath = "e:\XGBoost (2)\XGBoost"
Set-Location $AppPath

# Create service log
Write-Output "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] Daemon controller initialized." >> "$AppPath\service.log"

# 1. Dependency Checks
try {
    $null = Get-Command python -ErrorAction Stop
} catch {
    Write-Output "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] ERROR: Python is not installed or not in System PATH! Cannot start Flask." >> "$AppPath\service.log"
    exit
}

try {
    $null = Get-Command ssh -ErrorAction Stop
} catch {
    Write-Output "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] ERROR: OpenSSH client (ssh.exe) is not installed or not in PATH! Cannot start SSH tunnel." >> "$AppPath\service.log"
    exit
}

Write-Output "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] Verification successful. Launching background loops..." >> "$AppPath\service.log"

# 2. Core Service Loop (Runs continuously, checking and restarting services if they crash)
while ($true) {
    # Verify Flask Backend (Filter by process name and script path)
    $FlaskProcess = Get-CimInstance Win32_Process -Filter "name = 'python.exe' and commandline like '%app.py%'" -ErrorAction SilentlyContinue
    if (-not $FlaskProcess) {
        Write-Output "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] Flask App is offline. Launching..." >> "$AppPath\service.log"
        Start-Process python -ArgumentList "app.py" -NoNewWindow -RedirectStandardOutput "$AppPath\app.log" -RedirectStandardError "$AppPath\app_err.log"
    }

    # Verify Serveo SSH Tunnel (Filter by process name and destination)
    $SshProcess = Get-CimInstance Win32_Process -Filter "name = 'ssh.exe' and commandline like '%serveo.net%'" -ErrorAction SilentlyContinue
    if (-not $SshProcess) {
        Write-Output "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] SSH Tunnel is offline. Launching..." >> "$AppPath\service.log"
        Start-Process ssh -ArgumentList "-o StrictHostKeyChecking=no -o ServerAliveInterval=60 -R 80:127.0.0.1:5000 serveo.net" -NoNewWindow -RedirectStandardOutput "$AppPath\serveo.log" -RedirectStandardError "$AppPath\serveo_err.log"
    }

    # Poll status every 10 seconds
    Start-Sleep -Seconds 10
}
