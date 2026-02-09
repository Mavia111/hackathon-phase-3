#!/bin/bash

# Startup script for the AI Task Chatbot application

echo "Starting AI Task Chatbot Application..."
echo

# Activate virtual environment
source venv/bin/activate

# Initialize database
echo "Initializing database..."
python -c "from backend.src.database.connection import init_db; init_db(); print('Database initialized successfully')"

# Start MCP server in the background using stdio transport
echo "Starting MCP Server with stdio transport..."
export MCP_SERVER_PORT=${MCP_SERVER_PORT:-8001}
# Run MCP server in background - note: MCP uses stdio, not HTTP
python -m mcp_server.server &
MCP_PID=$!
echo "MCP Server started with PID: $MCP_PID"

# Wait a moment for MCP server to start
sleep 5

# Start main API server
echo "Starting Main API Server on port 8000..."
uvicorn backend.src.api.main:app --host 0.0.0.0 --port 8000 &
MAIN_PID=$!
echo "Main API Server started with PID: $MAIN_PID"

echo
echo "AI Task Chatbot Application is running!"
echo "MCP Server: localhost:$MCP_SERVER_PORT"
echo "API Server: localhost:8000"
echo
echo "Chat endpoint: POST /api/{user_id}/chat"
echo "Health check: GET /health"
echo
echo "Press Ctrl+C to stop the application..."

# Function to handle shutdown
cleanup() {
    echo
    echo "Shutting down application..."
    kill $MCP_PID $MAIN_PID 2>/dev/null
    wait $MCP_PID $MAIN_PID 2>/dev/null
    echo "Application stopped."
    exit 0
}

# Set up signal trap
trap cleanup INT TERM

# Wait for both processes
wait $MCP_PID $MAIN_PID