<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.1.0
Modified principles: I, II, III, IV, V, VI (updated to reflect Phase III Todo application requirements)
Added sections: Architecture Rules, Authentication Rules, Data Rules, Behavior Rules, Quality Rules
Removed sections: N/A
Templates requiring updates: ✅ plan-template.md, ✅ spec-template.md, ✅ tasks-template.md
Follow-up TODOs: None
-->

# Phase III Todo Application Constitution

## Core Principles

### I. Spec-Kit Strict Adherence
Follow Spec-Kit specs strictly with no manual coding or shortcuts. All development must adhere to established specification-driven methodologies without deviation.

### II. Stateless Backend Architecture
Backend services must remain stateless with all state persisted in the database. No in-memory state should be maintained between requests.

### III. Security and User Isolation (NON-NEGOTIABLE)
Security and user isolation are mandatory. All user data must be properly isolated and protected from unauthorized access or cross-user data access.

### IV. Production-Ready Code Standards
Production-ready code only with clear separation of concerns. All implementations must meet production quality standards from inception.

### V. FastAPI and OpenAI Agents SDK Integration
Use FastAPI as the backend entry point and OpenAI Agents SDK for AI reasoning. All AI functionality must leverage the official agents framework.

### VI. MCP SDK Mandatory Usage
Use Official MCP SDK for all task operations. MCP tools must be stateless and AI agents may only interact with tasks via MCP tools.

## Architecture Rules

### FastAPI Entry Point
All backend functionality must use FastAPI as the primary entry point for API requests and service orchestration.

### OpenAI Agents SDK for AI Reasoning
All AI reasoning and decision-making must utilize the OpenAI Agents SDK for consistent, reliable AI interactions.

### MCP SDK for Task Operations
All task operations must be performed through the Official MCP SDK to ensure proper tool integration and state management.

### MCP Tools Statelessness
All MCP tools must remain stateless to maintain scalability and reliability of the system.

### AI-Agent Task Interaction Constraint
AI agents may only interact with tasks via MCP tools to ensure proper abstraction and security boundaries.

## Authentication Rules

### JWT Authentication Requirement
All requests must require JWT authentication to ensure proper user identification and access control.

### JWT Secret Verification
Verify JWT using BETTER_AUTH_SECRET to ensure secure token validation and prevent unauthorized access.

### User ID Matching
JWT user_id must match route user_id to prevent cross-user data access and maintain user isolation.

### Cross-User Data Access Prevention
Never allow cross-user data access to maintain privacy and security between different users.

## Data Rules

### Neon PostgreSQL Storage
Tasks, conversations, and messages must be stored in Neon PostgreSQL to ensure consistent, scalable data persistence.

### No In-Memory Conversation State
No in-memory conversation state should be maintained to ensure stateless operation and proper session recovery.

### Conversation History Reconstruction
Conversation history must be reconstructed per request to maintain session continuity without relying on server-side state.

## Behavior Rules

### Tool Selection Based on Intent
AI must select tools based on user intent to ensure appropriate and effective task execution.

### Conversational Action Confirmation
Always confirm task actions conversationally to maintain clear communication with users about pending operations.

### Graceful Error Handling
Handle errors gracefully and naturally to maintain positive user experience during exceptional conditions.

### Clarification for Ambiguous Intent
Ask clarifying questions when intent is ambiguous to ensure proper understanding of user requests.

## Quality Rules

### Production-Ready Code Standards
Maintain production-ready code standards only with no compromises on quality, error handling, or security.

### Clear Separation of Concerns
Implement clear separation of concerns to maintain modular, maintainable, and testable code architecture.

### Phase II Task Logic Reuse
Reuse Phase II task logic wherever possible to maintain consistency and avoid redundant implementations.

### No Breaking Changes to Existing APIs
Ensure no breaking changes to existing APIs to maintain backward compatibility and system stability.

## Development Workflow

### Implementation Process
Follow the sequence: Clarify Requirements → Create Specification → Plan Implementation → Execute Tasks → Validate Results → Document Changes. Each phase must be completed before advancing.

### Review and Approval
Code changes require appropriate peer review, automated test passing, specification compliance verification, and approval from designated maintainers before merging.

### Quality Gates
All changes must pass static analysis, automated testing, security scanning, and specification alignment checks. Manual verification of critical functionality is required for production changes.

## Governance

All team members must adhere to these principles and procedures. Deviations require explicit approval and documentation. Regular reviews ensure the constitution remains relevant and effective.

Changes to this constitution follow the same spec-driven process: proposal, review, approval, and implementation with appropriate versioning.

**Version**: 1.1.0 | **Ratified**: 2026-02-03 | **Last Amended**: 2026-02-03