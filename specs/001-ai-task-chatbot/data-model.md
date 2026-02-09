# Data Model: AI-Powered Task Chatbot

## Overview
Data model definition for the AI-Powered Task Chatbot feature, defining entities, relationships, and validation rules.

## Entity: Task
**Description**: Represents user tasks managed by the system

**Fields**:
- `id` (int, Primary Key, Auto-increment): Unique identifier for the task
- `user_id` (string): ID of the user who owns this task (enforces user ownership)
- `title` (string, max 255 characters): Title/description of the task
- `description` (text, optional): Detailed description of the task
- `status` (string, enum: 'pending', 'in_progress', 'completed'): Current status of the task
- `created_at` (timestamp): Timestamp when the task was created
- `updated_at` (timestamp): Timestamp when the task was last updated
- `due_date` (timestamp, optional): Optional deadline for the task
- `priority` (string, enum: 'low', 'medium', 'high', 'urgent'): Priority level of the task

**Validation Rules**:
- `user_id` is required and must match the authenticated user
- `title` is required and must be 1-255 characters
- `status` must be one of the allowed values
- `priority` must be one of the allowed values
- `due_date` must be a valid future date if provided

**Relationships**:
- Belongs to one User (via user_id foreign key)

## Entity: Conversation
**Description**: Represents a single conversation thread between user and AI assistant

**Fields**:
- `id` (int, Primary Key, Auto-increment): Unique identifier for the conversation
- `user_id` (string): ID of the user who owns this conversation
- `created_at` (timestamp): Timestamp when the conversation was started
- `updated_at` (timestamp): Timestamp when the conversation was last updated
- `title` (string, optional): Auto-generated or user-provided title for the conversation

**Validation Rules**:
- `user_id` is required and must match the authenticated user
- `created_at` is set automatically on creation
- `updated_at` is updated automatically on any change

**Relationships**:
- Has many Messages (via conversation_id foreign key)

## Entity: Message
**Description**: Represents individual messages within a conversation

**Fields**:
- `id` (int, Primary Key, Auto-increment): Unique identifier for the message
- `user_id` (string): ID of the user who owns this message
- `conversation_id` (int, Foreign Key): Reference to the parent conversation
- `role` (string, enum: 'user', 'assistant'): Indicates whether message is from user or AI assistant
- `content` (text): The actual message content
- `created_at` (timestamp): Timestamp when the message was created
- `metadata` (JSON, optional): Additional data about the message (e.g., tool calls, AI reasoning)

**Validation Rules**:
- `user_id` is required and must match the authenticated user
- `conversation_id` is required and must reference an existing conversation
- `role` must be either 'user' or 'assistant'
- `content` is required and must not be empty

**Relationships**:
- Belongs to one Conversation (via conversation_id foreign key)

## Database Relationships
```
User (user_id) 1 ---- * Task (user_id)
User (user_id) 1 ---- * Conversation (user_id)
Conversation (id) 1 ---- * Message (conversation_id)
```

## Indexes
- Index on `Task.user_id` for efficient user-based queries
- Index on `Conversation.user_id` for efficient user-based queries
- Index on `Message.conversation_id` for efficient conversation-based queries
- Index on `Message.user_id` for efficient user-based queries
- Composite index on `Message.conversation_id` and `Message.created_at` for chronological message retrieval

## State Transitions
**Task Status Transitions**:
- `pending` → `in_progress`: When user starts working on the task
- `in_progress` → `completed`: When user marks task as done
- `completed` → `in_progress`: When user reopens the task
- `in_progress` → `pending`: When user decides to defer the task

## Constraints
- All entities must have proper user_id validation to enforce data isolation
- Foreign key constraints to maintain referential integrity
- Prevent deletion of user if related tasks/conversations exist (or cascade appropriately)
- Ensure all timestamps are in UTC timezone

## Migration Considerations
- If migrating from Phase II, ensure existing tasks get proper user_id assignment
- Maintain data integrity during schema updates
- Handle potential data conversion for existing records