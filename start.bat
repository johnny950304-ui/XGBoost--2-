@echo off
title AEGIS AI Service Starter
echo ====================================================
echo    AEGIS AI - Background Service Startup
echo ====================================================
echo.
echo Launching Flask application and Serveo SSH tunnel silently in the background...
echo.
wscript.exe "run_silently.vbs"
echo [SUCCESS] The application is now running as a background service.
echo.
echo You can check the following log files for updates:
echo  - service.log (Status updates from the monitor loop)
echo  - app.log (Flask web application outputs)
echo  - serveo.log (Active Serveo URL is here)
echo.
echo Press any key to exit this starter window...
pause > nul
