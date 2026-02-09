from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Optional
from sqlalchemy.orm import Session
from backend.src.database.connection import get_db
from backend.src.services.chat_service import ChatService
from backend.src.services.task_service import TaskService
from backend.src.models.message import Message
from backend.src.agents.task_agent import TaskAgent
from backend.src.agents.huggingface_agent import HuggingFaceAgent
from pydantic import BaseModel

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[int] = None
    model: Optional[str] = "openai"  # Default to openai, can be "huggingface" as well

class ChatResponse(BaseModel):
    conversation_id: int
    response: str
    tool_calls: list = []

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(
    user_id: str,
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    """
    Chat endpoint that allows users to interact with the AI assistant using natural language.

    This endpoint:
    1. Receives a user message and optional conversation ID
    2. Creates or retrieves the conversation
    3. Stores the user message
    4. Processes the message with the AI agent (OpenAI or Hugging Face)
    5. Returns the AI response and any tool calls made

    Args:
        user_id: ID of the user making the request (from path and validated by middleware)
        request: Chat request containing the message, optional conversation ID, and model selection
        db: Database session (provided by dependency injection)

    Returns:
        ChatResponse containing the conversation ID, AI response, and tool calls
    """
    try:
        # Initialize services
        chat_service = ChatService(db)
        task_service = TaskService(db)

        # Get or create conversation
        conversation_id = request.conversation_id
        if conversation_id:
            # Try to get existing conversation
            conversation = chat_service.get_conversation_by_id(conversation_id, user_id)
            if not conversation:
                # If conversation doesn't exist or doesn't belong to user, create a new one
                conversation = chat_service.create_conversation(user_id)
                conversation_id = conversation.id
        else:
            # Create new conversation
            conversation = chat_service.create_conversation(user_id)
            conversation_id = conversation.id

        # Add user message to conversation
        user_message = chat_service.add_message(
            user_id=user_id,
            conversation_id=conversation_id,
            role='user',
            content=request.message
        )

        # Get full conversation history to provide context to the AI agent
        conversation_history = chat_service.get_full_conversation_history(conversation_id, user_id)

        # Initialize and run the AI agent based on the selected model
        if request.model.lower() == "huggingface":
            # Use Hugging Face model
            agent = HuggingFaceAgent(db, user_id)
        else:
            # Default to OpenAI-based agent
            agent = TaskAgent(db, user_id)
        
        response, tool_calls = agent.process_request_with_context(request.message, conversation_id, conversation_history)

        # Add AI response to conversation
        ai_message = chat_service.add_message(
            user_id=user_id,
            conversation_id=conversation_id,
            role='assistant',
            content=response,
            metadata={'tool_calls': tool_calls} if tool_calls else None
        )

        # Update conversation context based on the interaction
        context_summary = {
            'last_interaction': str(datetime.now()),
            'summary': f"Conversation about tasks: {request.message[:50]}..."
        }
        chat_service.update_conversation_context(conversation_id, user_id, context_summary)

        return ChatResponse(
            conversation_id=conversation_id,
            response=response,
            tool_calls=tool_calls
        )

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing chat request: {str(e)}"
        )