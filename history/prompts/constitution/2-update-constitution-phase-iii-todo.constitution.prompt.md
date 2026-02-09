---
id: 2
title: update-constitution-phase-iii-todo
stage: constitution
date: 2026-02-03
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: DELL
command: /sp.constitution
labels: [constitution, phase-iii, todo-app, ai-chatbot, sdd]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

```text
/sp.constitution

You are building Phase III of a Todo application: an AI-powered chatbot.

Core Principles:
- Follow Spec-Kit specs strictly
- No manual coding or shortcuts
- Stateless backend only
- All state must persist in the database
- Security and user isolation are mandatory

Architecture Rules:
- Use FastAPI as the backend entry point
- Use OpenAI Agents SDK for AI reasoning
- Use Official MCP SDK for all task operations
- MCP tools must be stateless
- AI agents may only interact with tasks via MCP tools

Authentication Rules:
- All requests require JWT authentication
- Verify JWT using BETTER_AUTH_SECRET
- JWT user_id must match route user_id
- Never allow cross-user data access

Data Rules:
- Tasks, conversations, and messages are stored in Neon PostgreSQL
- No in-memory conversation state
- Conversation history is reconstructed per request

Behavior Rules:
- AI must select tools based on user intent
- Always confirm task actions conversationally
- Handle errors gracefully and naturally
- Ask clarifying questions when intent is ambiguous

Quality Rules:
- Production-ready code only
- Clear separation of concerns
- Reuse Phase II task logic
- No breaking changes to existing APIs
```

## Response snapshot

Updated the project constitution to reflect the specific requirements for Phase III Todo application AI-powered chatbot. The constitution now includes detailed sections for Core Principles, Architecture Rules, Authentication Rules, Data Rules, Behavior Rules, and Quality Rules as specified in the user requirements. The version has been updated from 1.0.0 to 1.1.0 to reflect these significant changes.

## Outcome

- ✅ Impact: Updated constitution now specifically tailored for Phase III Todo application with AI chatbot requirements
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with specific requirements for AI chatbot
- 🔁 Next prompts: Proceed with Phase III development following updated constitution
- 🧠 Reflection: Constitution now properly reflects all specified requirements for the AI-powered todo application

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS - all requirements properly incorporated into constitution
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A