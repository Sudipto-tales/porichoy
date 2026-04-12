@echo off
setlocal
title Porichoy Stopper

echo Stopping Porichoy services...

:: Backend (8000)
echo    - Checking port 8000 (Backend)...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000 ^| findstr LISTENING') do (
    echo      Killing process %%a...
    taskkill /f /pid %%a
)

:: Frontend (3000)
echo    - Checking port 3000 (Frontend)...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :3000 ^| findstr LISTENING') do (
    echo      Killing process %%a...
    taskkill /f /pid %%a
)

echo All Porichoy services stopped.
pause
