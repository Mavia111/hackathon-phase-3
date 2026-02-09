# Data Model: AI Chatbot Frontend

## Key Entities

### Message
Represents a chat message with sender type (user/assistant), content, timestamp, and status

**Fields**:
- `id`: string - Unique identifier for the message
- `content`: string - The text content of the message
- `role`: 'user' | 'assistant' - The sender of the message
- `timestamp`: Date - When the message was created
- `status`: 'sent' | 'sending' | 'failed' - Current status of the message

**Validation Rules**:
- `content` must not be empty
- `role` must be either 'user' or 'assistant'
- `timestamp` must be a valid date

### Conversation
Represents a conversation session with unique ID, associated messages, and user context

**Fields**:
- `id`: number - Unique identifier for the conversation
- `userId`: string - The user who owns this conversation
- `messages`: Message[] - Array of messages in the conversation
- `createdAt`: Date - When the conversation was created
- `updatedAt`: Date - When the conversation was last updated

**Validation Rules**:
- `id` must be unique
- `userId` must match authenticated user
- `messages` array cannot exceed 1000 messages (to prevent memory issues)

## State Transitions

### Message Status Transitions
- `sending` → `sent` (on successful delivery)
- `sending` → `failed` (on delivery failure)
- `failed` → `sending` (on retry)

### Conversation Lifecycle
- New conversation created when user starts chatting
- Messages added as user interacts with AI
- Conversation ID stored in localStorage for continuity
- Conversation updated when new messages are received

## Relationships
- One Conversation contains many Messages
- Messages belong to one Conversation
- Messages are associated with a specific user through the conversation