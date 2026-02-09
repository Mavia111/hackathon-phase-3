# Quickstart Guide: AI-Powered Task Chatbot

## Overview
Quick start guide for setting up and running the AI-Powered Task Chatbot backend.

## Prerequisites
- Python 3.11+
- pip package manager
- Access to Neon PostgreSQL database
- OpenAI API key
- Better Auth secret

## Environment Setup
1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Environment Variables
Create a `.env` file in the project root with the following variables:

```env
NEON_DB_URL=your_neon_postgres_connection_string
OPENAI_API_KEY=your_openai_api_key
BETTER_AUTH_SECRET=your_better_auth_secret
JWT_SECRET_KEY=your_jwt_secret_key
MCP_SERVER_PORT=8001
```

## Database Setup
1. Set up your Neon PostgreSQL database
2. Initialize the database:
   ```bash
   python -c "from backend.src.database.connection import init_db; init_db()"
   ```

## Running the Application
1. Start the MCP server (in a separate terminal):
   ```bash
   cd /path/to/project
   python -m mcp_server.server
   ```
2. In another separate terminal, start the main backend:
   ```bash
   cd /path/to/project
   uvicorn backend.src.api.main:app --reload --port 8000
   ```

Note: Make sure to run these commands from the project root directory and ensure the MCP server is running before making requests to the backend.

## API Usage
### Authentication
All API endpoints require JWT authentication in the header:
```
Authorization: Bearer <your-jwt-token>
```

### Chat Endpoint
Send a message to the AI chatbot:
```
POST /api/{user_id}/chat
Content-Type: application/json
Authorization: Bearer <jwt_token>

{
  "message": "Add a task to buy groceries",
  "conversation_id": 123  // optional
}
```

### Expected Response
```json
{
  "conversation_id": 123,
  "response": "I've added the task 'buy groceries' to your list.",
  "tool_calls": [
    {
      "name": "add_task",
      "arguments": {
        "user_id": "user123",
        "title": "buy groceries"
      }
    }
  ]
}
```

## Testing
Run the test suite:
```bash
pytest tests/
```

## Troubleshooting
- If getting database connection errors, verify NEON_DB_URL is correct
- If AI responses are slow, check OPENAI_API_KEY validity
- If authentication fails, ensure JWT token is valid and not expired
- For conversation continuity issues, ensure conversation_id is properly passed between requests
- For user isolation problems, verify that JWT user_id matches the requested user_id in the URL