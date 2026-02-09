#!/bin/bash

# Startup script for the AI Task Chatbot application

echo "Starting AI Task Chatbot Application..."
echo

# Function to start MCP server
start_mcp_server() {
    echo "Starting MCP Server..."
    source venv/bin/activate
    python -m mcp_server.server &
    MCP_PID=$!
    echo "MCP Server started with PID: $MCP_PID"
}

# Function to start main API server
start_main_server() {
    echo "Starting Main API Server..."
    source venv/bin/activate
    uvicorn backend.src.api.main:app --reload --host 0.0.0.0 --port 8000 &
    MAIN_PID=$!
    echo "Main API Server started with PID: $MAIN_PID"
}

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
fi

# Activate virtual environment
source venv/bin/activate

# Initialize database
echo "Initializing database..."
python -c "from backend.src.database.connection import init_db; init_db(); print('Database initialized successfully')"

# Start MCP server first
start_mcp_server

# Wait a moment for MCP server to start
sleep 3

# Start main API server
start_main_server

echo
echo "AI Task Chatbot Application is running!"
echo "MCP Server: localhost:8080 (or port from MCP_SERVER_PORT env var)"
echo "API Server: localhost:8000"
echo
echo "Press Ctrl+C to stop the application..."

# Wait for both processes
wait $MCP_PID $MAIN_PID