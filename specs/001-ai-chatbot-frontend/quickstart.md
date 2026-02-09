# Quickstart Guide: AI Chatbot Frontend

## Prerequisites

- Node.js 18+ installed
- npm or yarn package manager
- Access to the backend API (Phase III Todo AI Chatbot backend)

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
Create a `.env.local` file in the root of the frontend directory:
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8000
```

### 4. Run Development Server
```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`

## API Integration

### Backend Endpoints Used
- `POST /api/{user_id}/chat` - Send messages to AI and receive responses
- Authentication via JWT in `Authorization: Bearer <token>` header

### API Client Configuration
The frontend uses `/lib/api.ts` to handle all backend communications with proper JWT token attachment.

## Key Components

### Chat Interface
Located in `/components/ChatInterface/`, includes:
- Message bubbles with user/assistant differentiation
- Auto-scrolling to latest message
- Typing indicators
- Input field with Enter key support

### Authentication
Protected routes automatically redirect unauthenticated users to login page using Better Auth integration.

## Building for Production

```bash
npm run build
npm run start
```

## Testing

### Unit Tests
```bash
npm run test:unit
```

### Integration Tests
```bash
npm run test:integration
```

### E2E Tests
```bash
npm run test:e2e
```

## Troubleshooting

### Common Issues
- **JWT Token Issues**: Ensure backend authentication is working and tokens are properly refreshed
- **CORS Errors**: Verify backend allows requests from frontend origin
- **WebSocket/Real-time Issues**: Check if backend supports the required protocols