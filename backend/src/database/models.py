import json
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class Task(Base):
    """
    Task entity representing user tasks managed by the system.

    Attributes:
        id (int): Unique identifier for the task
        user_id (str): ID of the user who owns this task (enforces user ownership)
        title (str): Title/description of the task (max 255 characters)
        description (Text): Detailed description of the task (optional)
        status (str): Current status of the task ('pending', 'in_progress', 'completed')
        created_at (datetime): Timestamp when the task was created
        updated_at (datetime): Timestamp when the task was last updated
        due_date (datetime): Optional deadline for the task
        priority (str): Priority level of the task ('low', 'medium', 'high', 'urgent')
        completed (bool): Whether the task is completed
    """

    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(String, nullable=False, index=True)  # Enforces user ownership
    title = Column(String(255), nullable=False)  # Title/description of the task
    description = Column(Text, nullable=True)  # Detailed description of the task (optional)
    status = Column(String(20), nullable=False, default='pending', index=True)  # Current status of the task
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, index=True)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now(), nullable=False)
    due_date = Column(DateTime(timezone=True), nullable=True, index=True)  # Optional deadline for the task
    priority = Column(String(10), nullable=False, default='medium', index=True)  # Priority level of the task
    completed = Column(Boolean, default=False, index=True)  # Whether the task is completed

    # Define indexes for performance optimization
    __table_args__ = (
        Index('idx_user_status', 'user_id', 'status'),
        Index('idx_user_priority', 'user_id', 'priority'),
        Index('idx_user_completed', 'user_id', 'completed'),
        Index('idx_user_created', 'user_id', 'created_at'),
    )

    def __repr__(self):
        return f"<Task(id={self.id}, user_id='{self.user_id}', title='{self.title}', status='{self.status}')>"

    def to_dict(self, include_user_id: bool = True):
        """
        Convert the task to a dictionary representation.

        Args:
            include_user_id: Whether to include the user_id in the result (default: True)
                           Set to False when returning tasks to ensure user isolation

        Returns:
            Dictionary representation of the task
        """
        result = {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "priority": self.priority,
            "completed": self.completed
        }

        if include_user_id:
            result["user_id"] = self.user_id

        return result


class Conversation(Base):
    """
    Conversation entity representing a single conversation thread between user and AI assistant.

    Attributes:
        id (int): Unique identifier for the conversation
        user_id (str): ID of the user who owns this conversation
        created_at (datetime): Timestamp when the conversation was started
        updated_at (datetime): Timestamp when the conversation was last updated
        title (str): Auto-generated or user-provided title for the conversation (optional)
    """

    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(String, nullable=False, index=True)  # ID of the user who owns this conversation
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, index=True)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now(), nullable=False, index=True)
    title = Column(String(255), nullable=True)  # Auto-generated or user-provided title for the conversation

    # Define indexes for performance optimization
    __table_args__ = (
        Index('idx_conv_user_created', 'user_id', 'created_at'),
        Index('idx_conv_user_updated', 'user_id', 'updated_at'),
    )

    def __repr__(self):
        return f"<Conversation(id={self.id}, user_id='{self.user_id}', title='{self.title}')>"

    def to_dict(self):
        """Convert the conversation to a dictionary representation."""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "title": self.title
        }


class Message(Base):
    """
    Message entity representing individual messages within a conversation.

    Attributes:
        id (int): Unique identifier for the message
        user_id (str): ID of the user who owns this message
        conversation_id (int): Reference to the parent conversation
        role (str): Indicates whether message is from 'user' or 'assistant'
        content (str): The actual message content
        created_at (datetime): Timestamp when the message was created
        metadata (str): JSON string with additional data about the message (e.g., tool calls, AI reasoning)
    """

    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(String, nullable=False, index=True)  # ID of the user who owns this message
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=False, index=True)  # Reference to the parent conversation
    role = Column(String(20), nullable=False, index=True)  # Indicates whether message is from 'user' or 'assistant'
    content = Column(Text, nullable=False)  # The actual message content
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, index=True)
    message_metadata = Column(Text, nullable=True)  # JSON string with additional data about the message (e.g., tool calls, AI reasoning)

    # Define indexes for performance optimization
    __table_args__ = (
        Index('idx_msg_user_created', 'user_id', 'created_at'),
        Index('idx_msg_conv_created', 'conversation_id', 'created_at'),
        Index('idx_msg_user_conv', 'user_id', 'conversation_id'),
        Index('idx_msg_role', 'role'),
    )

    def __repr__(self):
        return f"<Message(id={self.id}, user_id='{self.user_id}', conversation_id={self.conversation_id}, role='{self.role}')>"

    def to_dict(self):
        """Convert the message to a dictionary representation."""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "conversation_id": self.conversation_id,
            "role": self.role,
            "content": self.content,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "metadata": self.get_message_metadata()
        }

    def set_message_metadata(self, data):
        """Set the message_metadata field with JSON-encoded data."""
        if data is not None:
            self.message_metadata = json.dumps(data)
        else:
            self.message_metadata = None

    def get_message_metadata(self):
        """Get the message_metadata field as a Python object."""
        if self.message_metadata:
            return json.loads(self.message_metadata)
        return None