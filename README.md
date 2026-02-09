# AI Task Chatbot Backend

An AI-powered task management system that allows users to create, read, update, complete, and delete tasks using natural language.

## Features

- **Natural Language Task Management**: Create, update, and manage tasks using conversational language
- **Secure Authentication**: JWT-based authentication with user isolation
- **Stateless Architecture**: All conversation state persisted in database
- **Multi-User Support**: Secure access control preventing cross-user data access
- **AI Integration**: Support for both OpenAI and Hugging Face models for intelligent task processing
- **MCP Tools**: Model Context Protocol integration for secure task operations

## Architecture

The system follows a microservices architecture with:

- **Backend API**: FastAPI-based server handling requests
- **MCP Server**: Separate service providing secure tools for AI agent
- **Database**: Neon PostgreSQL for data persistence
- **Authentication**: JWT-based with user isolation
- **Frontend**: Next.js application with React components

## Frontend Deployment on Vercel

The frontend application is built with Next.js and can be deployed on Vercel with the following steps:

### Deploy to Vercel

1. Go to [https://vercel.com](https://vercel.com) and sign in with your account
2. Click "New Project" and import your repository
3. Select the `frontend` directory as the root directory for the project
4. Configure the build settings:
   - Framework Preset: Next.js (should be auto-detected)
   - Environment Variables:
     - `NEXT_PUBLIC_API_BASE_URL`: URL of your deployed backend API (e.g., https://your-backend-api.com)
5. Click "Deploy"

### Manual Deployment

Alternatively, you can deploy using the Vercel CLI:

1. Install the Vercel CLI:
   ```bash
   npm i -g vercel
   ```

2. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

3. Deploy the application:
   ```bash
   vercel --prod
   ```

4. Follow the prompts to link your project and set environment variables

### Environment Variables

For the frontend to connect to your backend API, you need to set the following environment variable:

- `NEXT_PUBLIC_API_BASE_URL`: The base URL of your backend API (e.g., https://your-backend.onrender.com)

## Getting Started (Development)

### Prerequisites

- Python 3.11+
- Node.js 18+
- Pip package manager
- Access to Neon PostgreSQL database
- OpenAI API key
- Better Auth secret

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. For the backend:
   ```bash
   # Create a virtual environment:
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

   # Install dependencies:
   pip install -r requirements.txt
   ```

3. For the frontend:
   ```bash
   cd frontend
   npm install
   ```

### Configuration

Create a `.env` file in the project root with the following variables:

```env
NEON_DB_URL=your_neon_postgres_connection_string
OPENAI_API_KEY=your_openai_api_key
BETTER_AUTH_SECRET=your_better_auth_secret
JWT_SECRET_KEY=your_jwt_secret_key
```

For the frontend, create a `.env.local` file in the `frontend` directory:

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000  # Point to your local backend
```

### Hugging Face Integration

This application supports both OpenAI and Hugging Face models for AI processing. The Hugging Face integration uses the Inference API, which offers several advantages:

- **No local resources required**: No need to download large models or require GPU resources
- **Faster setup**: Just make API calls with your access token
- **Scalability**: Automatically scales with demand
- **Cost effective**: Pay only for what you use

To use Hugging Face models (optional):

1. Get an access token from [Hugging Face](https://huggingface.co/settings/tokens)
2. Add the following environment variables to your `.env` file:

```env
HF_MODEL_NAME=your_huggingface_model_name  # e.g., microsoft/DialoGPT-medium (default)
HF_ACCESS_TOKEN=your_huggingface_access_token  # Optional, for API access
```

If no `HF_ACCESS_TOKEN` is provided, the application will automatically fall back to rule-based responses for the Hugging Face model selection.

Recommended models for conversational tasks:
- `microsoft/DialoGPT-medium` (default)
- `facebook/blenderbot-400M-distill`
- `microsoft/DialoGPT-large`
- `gpt2`

3. When making API requests, you can specify which model to use by including the `model` parameter:

```json
{
  "message": "Add a task to buy groceries",
  "conversation_id": 123,
  "model": "huggingface"  // or "openai" (default)
}
```

By default, the application will use the OpenAI model. If you specify "huggingface", it will use the configured Hugging Face model if an access token is provided, otherwise it will use rule-based responses.

### Running the Application

1. Start the MCP server:
   ```bash
   python -m mcp_server.server
   ```

2. In a separate terminal, start the main backend:
   ```bash
   uvicorn backend.src.api.main:app --reload --port 8000
   ```

3. In another terminal, start the frontend:
   ```bash
   cd frontend
   npm run dev
   ```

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

## Security

- JWT tokens ensure secure access to personal task data
- User ID validation prevents cross-user access
- All database queries include user_id filters
- Authentication middleware validates token-user ID matching
- Security events logged for unauthorized access attempts

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.