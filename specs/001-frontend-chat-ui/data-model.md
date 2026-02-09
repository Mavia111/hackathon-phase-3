# Data Model: Frontend Chat-Based Todo Management UI

## Entities

### Message
Represents a single communication unit in the chat interface

**Fields**:
- `id`: Unique identifier for the message
- `content`: Text content of the message
- `sender`: Enum indicating sender type ('user' | 'ai')
- `timestamp`: ISO string timestamp of when message was created
- `status`: Enum for message state ('sending' | 'sent' | 'delivered' | 'error')

**Validation**:
- `content` must not be empty or exceed 1000 characters
- `sender` must be one of allowed values
- `timestamp` must be a valid ISO date string

### Conversation
Represents a continuous dialogue session between user and AI

**Fields**:
- `id`: Unique identifier for the conversation (UUID format)
- `userId`: Identifier of the user who owns this conversation
- `createdAt`: ISO string timestamp of conversation creation
- `updatedAt`: ISO string timestamp of last activity
- `expiresAt`: ISO string timestamp when conversation expires (7 days from creation)

**Validation**:
- `id` must be a valid UUID
- `userId` must match authenticated user
- `expiresAt` must be 7 days after `createdAt`

### ChatState
Represents the current state of the chat interface

**Fields**:
- `messages`: Array of Message objects
- `isLoading`: Boolean indicating if waiting for AI response
- `error`: Optional error message string
- `conversationId`: Optional conversation ID for ongoing conversations
- `inputText`: Current text in the input field

**Validation**:
- `messages` array length must not exceed 1000
- `isLoading` must be boolean
- `error` must be less than 500 characters if present

## Relationships

- A Conversation contains multiple Messages
- Messages belong to a single Conversation
- ChatState manages the UI representation of Messages for a single Conversation

## State Transitions

### Message Status Transitions
- `sending` → `sent` (after successful API request)
- `sending` → `error` (on API failure)
- `sent` → `delivered` (on confirmation from backend - optional)

### Chat Interface States
- Initial: `{ isLoading: false, error: null, messages: [] }`
- User typing: `{ inputText: "user message", isLoading: false }`
- Message sent: `{ isLoading: true, messages: [...previous, new_user_message] }`
- Response received: `{ isLoading: false, messages: [...with_ai_response] }`
- Error occurred: `{ isLoading: false, error: "error message" }`