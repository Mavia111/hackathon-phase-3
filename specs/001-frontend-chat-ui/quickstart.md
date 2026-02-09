# Quickstart Guide: Frontend Chat-Based Todo Management UI

## Prerequisites

- Node.js 18+ installed
- npm or yarn package manager
- Access to the backend API with chat endpoint
- JWT authentication configured via Better Auth

## Setup Instructions

### 1. Clone and Navigate
```bash
git clone <repository-url>
cd frontend
```

### 2. Install Dependencies
```bash
npm install
# or
yarn install
```

### 3. Environment Configuration
Create a `.env.local` file in the frontend root:

```env
NEXT_PUBLIC_API_BASE_URL=<backend-api-base-url>
NEXT_PUBLIC_JWT_SECRET=<jwt-secret-for-verification>
```

### 4. Run Development Server
```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`

## Key Components

### Chat Interface
- Located in `src/components/Chat/ChatWindow.tsx`
- Manages message display and conversation flow
- Handles loading states and error display

### API Service
- Located in `src/services/api.ts`
- Handles communication with backend chat API
- Attaches JWT authentication headers automatically

### Authentication Hook
- Located in `src/hooks/useAuth.ts`
- Manages JWT token retrieval and validation
- Redirects to login if authentication fails

## API Endpoints Used

### Chat Endpoint
```
POST /api/{user_id}/chat
Headers:
  Authorization: Bearer {jwt_token}
Body:
  {
    "message": "user message",
    "conversation_id": "optional conversation id"
  }
Response:
  {
    "response": "AI response",
    "conversation_id": "new or existing conversation id"
  }
```

## Building for Production

```bash
npm run build
npm run start
```

## Testing

Run unit tests:
```bash
npm test
```

Run integration tests:
```bash
npm run test:integration
```