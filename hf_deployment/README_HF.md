# AI Task Chatbot Backend - Hugging Face Space

This is a Hugging Face Space deployment of the AI Task Chatbot Backend. The application allows users to manage tasks using natural language through an AI-powered interface.

## Overview

The AI Task Chatbot Backend is an AI-powered task management system that allows users to create, read, update, complete, and delete tasks using natural language. The backend supports both OpenAI and Hugging Face models for intelligent task processing.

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
- **Database**: PostgreSQL for data persistence
- **Authentication**: JWT-based with user isolation
- **Frontend**: Gradio interface for Hugging Face Space

## Usage

1. Enter your message in the text box
2. Select the AI model you want to use (OpenAI or Hugging Face)
3. The AI assistant will process your request and respond appropriately
4. The conversation will be displayed in the chat interface

## Environment Variables

To run this application with your own credentials, set the following environment variables:

- `NEON_DB_URL`: Your PostgreSQL database connection string
- `OPENAI_API_KEY`: Your OpenAI API key (if using OpenAI model)
- `HF_ACCESS_TOKEN`: Your Hugging Face access token (if using Hugging Face model)
- `HF_MODEL_NAME`: The Hugging Face model to use (default: microsoft/DialoGPT-medium)
- `BETTER_AUTH_SECRET`: Secret key for authentication

## API Endpoints

The backend provides the following API endpoints:

- `POST /api/{user_id}/chat` - Chat endpoint for task management
- `GET /health` - Health check endpoint

## Hugging Face Integration

This application supports both OpenAI and Hugging Face models for AI processing. The Hugging Face integration uses the Inference API, which offers several advantages:

- **No local resources required**: No need to download large models or require GPU resources
- **Faster setup**: Just make API calls with your access token
- **Scalability**: Automatically scales with demand
- **Cost effective**: Pay only for what you use

To use Hugging Face models (optional):

1. Get an access token from [Hugging Face](https://huggingface.co/settings/tokens)
2. Set the `HF_ACCESS_TOKEN` environment variable
3. When making API requests, specify "huggingface" as the model

If no `HF_ACCESS_TOKEN` is provided, the application will automatically fall back to rule-based responses for the Hugging Face model selection.

Recommended models for conversational tasks:
- `microsoft/DialoGPT-medium` (default)
- `facebook/blenderbot-400M-distill`
- `microsoft/DialoGPT-large`
- `gpt2`

## Deployment

This application is deployed as a Hugging Face Space. To deploy your own version:

1. Fork this repository
2. Add your environment variables in the Space settings
3. The Space will automatically build and deploy

## Security

- JWT tokens ensure secure access to personal task data
- User ID validation prevents cross-user access
- All database queries include user_id filters
- Authentication middleware validates token-user ID matching
- Security events logged for unauthorized access attempts

## License

This project is licensed under the MIT License - see the LICENSE file for details.