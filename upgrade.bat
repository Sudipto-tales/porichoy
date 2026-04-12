@echo off
setlocal
title Porichoy Upgrader

echo Synchronizing Porichoy Ecosystem...

:: 1. Backend Sync
echo Syncing Backend (FastAPI)...
pushd backend
pip install -r requirements.txt
alembic upgrade head
popd

:: 2. Frontend Sync
echo Syncing Frontend (Nuxt/Node)...
pushd frontend
npm install
popd

echo All dependencies and migrations up to date.
pause
