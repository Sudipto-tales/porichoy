#!/bin/bash

# --- PORICHOY UPGRADE / SYNC SCRIPT ---

echo "🔄 Synchronizing Porichoy Ecosystem..."

# 1. Backend Sync
echo "🐍 Syncing Backend (FastAPI)..."
cd backend
pip install -r requirements.txt
alembic upgrade head
cd ..

# 2. Frontend Sync
echo "📦 Syncing Frontend (Nuxt/Node)..."
cd frontend
npm install
cd ..

echo "✨ All dependencies and migrations up to date."
