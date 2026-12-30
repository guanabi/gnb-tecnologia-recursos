@echo off
echo === GNB Tecnologia - Info de red ===
ipconfig /all
echo.
ping -n 4 8.8.8.8
echo.
netstat -ano | findstr LISTENING
pause
