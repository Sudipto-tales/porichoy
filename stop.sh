#!/bin/bash

# --- PORICHOY STOP SCRIPT ---

echo "🛑 Stopping Porichoy services..."

# Function to kill process on a specific port
kill_port() {
    local port=$1
    local pid=$(lsof -t -i:$port)
    if [ -n "$pid" ]; then
        echo "   - Killing process on port $port (PID: $pid)..."
        kill -9 $pid
    else
        echo "   - Port $port is already free."
    fi
}

# Kill Backend (8000)
kill_port 8000

# Kill Frontend (3000)
kill_port 3000

echo "✅ All Porichoy services stopped."
