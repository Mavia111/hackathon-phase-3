@echo off
setlocal

REM Set environment variables for the application
set NEON_DB_URL=sqlite:///./task_chatbot.db
set OPENAI_API_KEY=your_openai_api_key_here
set BETTER_AUTH_SECRET=your_better_auth_secret_here
set JWT_SECRET_KEY=your_jwt_secret_key_here
set DEBUG=true
set MCP_SERVER_PORT=8080

REM Activate virtual environment
call venv\Scripts\activate

REM Start the main API server
uvicorn backend.src.api.main:app --host 0.0.0.0 --port 8000

endlocal