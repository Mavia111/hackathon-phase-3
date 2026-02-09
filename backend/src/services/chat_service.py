from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_, desc
from backend.src.database.models import Conversation, Message
from backend.src.utils.error_handlers import log_error

class ChatService:
    """
    Service class for managing conversations and messages in the AI Task Chatbot application.

    This service provides methods for creating, reading, and managing conversations
    and messages with proper user ownership validation to ensure data isolation.
    """

    def __init__(self, db_session: Session):
        """
        Initialize the ChatService with a database session.

        Args:
            db_session: SQLAlchemy database session
        """
        self.db = db_session

    def create_conversation(self, user_id: str, title: str = None) -> Conversation:
        """
        Create a new conversation for the specified user.

        Args:
            user_id: ID of the user creating the conversation
            title: Optional title for the conversation

        Returns:
            The created Conversation object
        """
        try:
            conversation = Conversation(
                user_id=user_id,
                title=title
            )

            self.db.add(conversation)
            self.db.commit()
            self.db.refresh(conversation)

            return conversation
        except Exception as e:
            self.db.rollback()
            log_error(f"Error creating conversation for user {user_id}: {str(e)}")
            raise

    def get_conversation_by_id(self, conversation_id: int, user_id: str) -> Optional[Conversation]:
        """
        Retrieve a conversation by its ID for the specified user.

        Args:
            conversation_id: ID of the conversation to retrieve
            user_id: ID of the user requesting the conversation

        Returns:
            The Conversation object if found and owned by the user, None otherwise
        """
        try:
            conversation = self.db.query(Conversation).filter(
                and_(Conversation.id == conversation_id, Conversation.user_id == user_id)
            ).first()
            return conversation
        except Exception as e:
            log_error(f"Error retrieving conversation {conversation_id} for user {user_id}: {str(e)}")
            raise

    def get_or_create_conversation(self, conversation_id: int, user_id: str) -> Conversation:
        """
        Get an existing conversation or create a new one if it doesn't exist.

        Args:
            conversation_id: ID of the conversation to retrieve
            user_id: ID of the user requesting the conversation

        Returns:
            The existing or newly created Conversation object
        """
        try:
            conversation = self.get_conversation_by_id(conversation_id, user_id)
            if conversation:
                return conversation
            else:
                return self.create_conversation(user_id)
        except Exception as e:
            log_error(f"Error getting/creating conversation {conversation_id} for user {user_id}: {str(e)}")
            raise

    def get_all_conversations(self, user_id: str) -> List[Conversation]:
        """
        Retrieve all conversations for the specified user.

        Args:
            user_id: ID of the user whose conversations to retrieve

        Returns:
            List of Conversation objects belonging to the user
        """
        try:
            conversations = self.db.query(Conversation).filter(
                Conversation.user_id == user_id
            ).order_by(desc(Conversation.updated_at)).all()
            return conversations
        except Exception as e:
            log_error(f"Error retrieving conversations for user {user_id}: {str(e)}")
            raise

    def add_message(self, user_id: str, conversation_id: int, role: str, content: str, metadata: Dict = None) -> Message:
        """
        Add a message to a conversation.

        Args:
            user_id: ID of the user adding the message
            conversation_id: ID of the conversation to add the message to
            role: Role of the message sender ('user' or 'assistant')
            content: Content of the message
            metadata: Optional metadata for the message (e.g., tool calls, AI reasoning)

        Returns:
            The created Message object
        """
        try:
            # Validate role
            valid_roles = ['user', 'assistant']
            if role not in valid_roles:
                raise ValueError(f"Invalid role: {role}. Must be one of {valid_roles}")

            # Verify that the conversation belongs to the user
            conversation = self.db.query(Conversation).filter(
                and_(Conversation.id == conversation_id, Conversation.user_id == user_id)
            ).first()

            if not conversation:
                raise ValueError(f"Conversation {conversation_id} does not belong to user {user_id}")

            # Create the message
            message = Message(
                user_id=user_id,
                conversation_id=conversation_id,
                role=role,
                content=content
            )

            if metadata:
                message.set_message_metadata(metadata)

            self.db.add(message)
            self.db.commit()
            self.db.refresh(message)

            # Update conversation's updated_at timestamp
            conversation.updated_at = self.db.query(Conversation).filter(
                Conversation.id == conversation_id
            ).first().updated_at  # This will trigger the auto-update
            self.db.commit()

            return message
        except Exception as e:
            self.db.rollback()
            log_error(f"Error adding message to conversation {conversation_id} for user {user_id}: {str(e)}")
            raise

    def get_messages_for_conversation(self, conversation_id: int, user_id: str) -> List[Message]:
        """
        Retrieve all messages for a specific conversation that belongs to the user.

        Args:
            conversation_id: ID of the conversation to retrieve messages for
            user_id: ID of the user requesting the messages

        Returns:
            List of Message objects in chronological order
        """
        try:
            messages = self.db.query(Message).filter(
                and_(Message.conversation_id == conversation_id, Message.user_id == user_id)
            ).order_by(desc(Message.created_at)).all()
            # Reverse to get chronological order (oldest first)
            return list(reversed(messages))
        except Exception as e:
            log_error(f"Error retrieving messages for conversation {conversation_id} for user {user_id}: {str(e)}")
            raise

    def get_recent_messages(self, conversation_id: int, user_id: str, limit: int = 10) -> List[Message]:
        """
        Retrieve the most recent messages for a specific conversation that belongs to the user.

        Args:
            conversation_id: ID of the conversation to retrieve messages for
            user_id: ID of the user requesting the messages
            limit: Maximum number of messages to return

        Returns:
            List of Message objects in chronological order
        """
        try:
            messages = self.db.query(Message).filter(
                and_(Message.conversation_id == conversation_id, Message.user_id == user_id)
            ).order_by(desc(Message.created_at)).limit(limit).all()
            # Reverse to get chronological order (oldest first)
            return list(reversed(messages))
        except Exception as e:
            log_error(f"Error retrieving recent messages for conversation {conversation_id} for user {user_id}: {str(e)}")
            raise

    def get_full_conversation_history(self, conversation_id: int, user_id: str) -> List[Message]:
        """
        Retrieve the complete message history for a specific conversation that belongs to the user.

        Args:
            conversation_id: ID of the conversation to retrieve messages for
            user_id: ID of the user requesting the messages

        Returns:
            List of Message objects in chronological order (oldest first)
        """
        try:
            messages = self.db.query(Message).filter(
                and_(Message.conversation_id == conversation_id, Message.user_id == user_id)
            ).order_by(Message.created_at).all()
            return messages
        except Exception as e:
            log_error(f"Error retrieving full conversation history for conversation {conversation_id} for user {user_id}: {str(e)}")
            raise

    def update_conversation_context(self, conversation_id: int, user_id: str, context_data: Dict[str, Any]) -> Optional[Conversation]:
        """
        Update conversation context data in the conversation title or associated metadata.

        Args:
            conversation_id: ID of the conversation to update
            user_id: ID of the user attempting to update the conversation
            context_data: Dictionary containing context information to save

        Returns:
            The updated Conversation object if successful, None if not found or not owned by user
        """
        try:
            conversation = self.db.query(Conversation).filter(
                and_(Conversation.id == conversation_id, Conversation.user_id == user_id)
            ).first()

            if not conversation:
                return None

            # For now, we'll store context-relevant information in the title
            # In a more complex implementation, we might add a separate context field
            if context_data and 'summary' in context_data:
                conversation.title = context_data['summary'][:255]  # Limit length
            elif not conversation.title:
                # Generate a default title if none exists
                recent_messages = self.get_recent_messages(conversation_id, user_id, limit=1)
                if recent_messages:
                    # Use the first few words of the first message as title
                    first_content = recent_messages[0].content
                    title_words = first_content.split()[:5]  # First 5 words
                    conversation.title = " ".join(title_words) + "..." if len(first_content.split()) > 5 else first_content

            self.db.commit()
            self.db.refresh(conversation)

            return conversation
        except Exception as e:
            self.db.rollback()
            log_error(f"Error updating conversation {conversation_id} context for user {user_id}: {str(e)}")
            raise

    def update_conversation_title(self, conversation_id: int, user_id: str, title: str) -> Optional[Conversation]:
        """
        Update the title of a conversation if owned by the specified user.

        Args:
            conversation_id: ID of the conversation to update
            user_id: ID of the user attempting to update the conversation
            title: New title for the conversation

        Returns:
            The updated Conversation object if successful, None if not found or not owned by user
        """
        try:
            conversation = self.db.query(Conversation).filter(
                and_(Conversation.id == conversation_id, Conversation.user_id == user_id)
            ).first()

            if not conversation:
                return None

            conversation.title = title
            self.db.commit()
            self.db.refresh(conversation)

            return conversation
        except Exception as e:
            self.db.rollback()
            log_error(f"Error updating conversation {conversation_id} title for user {user_id}: {str(e)}")
            raise

    def delete_conversation(self, conversation_id: int, user_id: str) -> bool:
        """
        Delete a conversation if owned by the specified user.

        Args:
            conversation_id: ID of the conversation to delete
            user_id: ID of the user attempting to delete the conversation

        Returns:
            True if the conversation was deleted, False if not found or not owned by user
        """
        try:
            conversation = self.db.query(Conversation).filter(
                and_(Conversation.id == conversation_id, Conversation.user_id == user_id)
            ).first()

            if not conversation:
                return False

            # Delete associated messages first
            self.db.query(Message).filter(Message.conversation_id == conversation_id).delete()

            # Delete the conversation
            self.db.delete(conversation)
            self.db.commit()

            return True
        except Exception as e:
            self.db.rollback()
            log_error(f"Error deleting conversation {conversation_id} for user {user_id}: {str(e)}")
            raise

    def get_conversation_history(self, conversation_id: int, user_id: str) -> Dict[str, Any]:
        """
        Get the full history of a conversation including all messages.

        Args:
            conversation_id: ID of the conversation to get history for
            user_id: ID of the user requesting the history

        Returns:
            Dictionary with conversation details and messages
        """
        try:
            conversation = self.get_conversation_by_id(conversation_id, user_id)
            if not conversation:
                return None

            messages = self.get_messages_for_conversation(conversation_id, user_id)

            return {
                "conversation": conversation.to_dict(),
                "messages": [msg.to_dict() for msg in messages]
            }
        except Exception as e:
            log_error(f"Error getting conversation history for conversation {conversation_id} for user {user_id}: {str(e)}")
            raise