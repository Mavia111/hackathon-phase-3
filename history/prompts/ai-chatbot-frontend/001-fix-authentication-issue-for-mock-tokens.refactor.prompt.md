---
id: 001
title: "Fix-authentication-issue-for-mock-tokens"
stage: "refactor"
date: "2026-02-03"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "ai-chatbot-frontend"
branch: "master"
user: "user"
command: "manual-fix"
labels: ["authentication", "bug-fix", "frontend"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - "/mnt/c/Users/DELL/Documents/Hackathon2/phase3/frontend/src/lib/auth.ts"
tests: []
---

# Fix authentication issue for mock tokens

## Issue Description
Users were unable to access the chatbot after logging in because the mock tokens generated during login were not properly handled by the authentication functions. The `getUserId()` function expected JWT tokens but received mock tokens, causing it to return null and making the application think the user was not authenticated.

## Solution
Updated the authentication library (`/frontend/src/lib/auth.ts`) to properly handle mock tokens:

1. Modified `getUserId()` function to recognize mock tokens (starting with 'mock-token-') and generate consistent user IDs from them
2. Updated `isAuthenticated()` function to treat mock tokens as valid for demo purposes
3. Updated `isTokenExpiringSoon()` function to handle mock tokens appropriately

## Code Changes
- Enhanced token handling logic to differentiate between JWT and mock tokens
- Added consistent user ID generation for mock tokens based on token content
- Maintained backward compatibility with real JWT tokens

## Result
Users can now successfully log in and access the chatbot interface. The authentication flow works properly with mock tokens while preserving functionality for real JWT tokens.

## Testing
Created and ran a test script that verified the functions work correctly with mock tokens, confirming that:
- isAuthenticated() returns true for mock tokens
- getUserId() generates consistent user IDs for mock tokens
- The system maintains proper user identification across sessions