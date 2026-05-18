@echo off
title Stopping AEGIS AI Services
powershell -ExecutionPolicy Bypass -File "stop_service.ps1"
echo.
echo Press any key to exit this window...
pause > nul
