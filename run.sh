#!/bin/bash

# --- PORICHOY STARTUP SCRIPT ---

echo "🚀 Launching Porichoy Ecosystem..."

# Function to handle cleanup on exit
cleanup() {
    echo "🛑 Shutting down services..."
    kill $(jobs -p)
    exit
}

trap cleanup SIGINT SIGTERM

# Start Backend
echo "📡 Starting FastAPI Backend on port 8000..."
cd backend && uvicorn app.main:app --host 0.0.0.0 --port 8000 &

# Start Frontend
echo "🎨 Starting Nuxt Frontend on port 3000..."
cd frontend && yarn dev &

echo "✅ All services are starting."
echo "   - Backend Docs: http://localhost:8000/docs"
echo "   - Frontend:     http://localhost:3000"

wait
