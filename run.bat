@echo off
setlocal
title Porichoy Launcher

echo Launching Porichoy Ecosystem...

:: Start Backend in a new window
echo Starting FastAPI Backend on port 8000...
start "Porichoy Backend" cmd /k "cd backend && uvicorn app.main:app --host 0.0.0.0 --port 8000"

:: Start Frontend in a new window
echo Starting Nuxt Frontend on port 3000...
start "Porichoy Frontend" cmd /k "cd frontend && yarn dev"

echo All services are starting.
echo    - Backend Docs: http://localhost:8000/docs
echo    - Frontend:     http://localhost:3000
echo.
echo Close the individual windows to stop the services.
pause
