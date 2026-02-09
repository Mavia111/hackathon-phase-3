from typing import Tuple, List, Dict, Any
from sqlalchemy.orm import Session
import requests
import re
import json
from backend.src.services.task_service import TaskService
from backend.src.services.chat_service import ChatService
from backend.src.config.settings import settings

class HuggingFaceAgent:
    """
    AI Agent for task management operations using Hugging Face models.

    This agent processes natural language requests from users and translates them
    into appropriate task operations using the available tools.
    """

    def __init__(self, db_session: Session, user_id: str, model_name: str = None):
        """
        Initialize the HuggingFaceAgent.

        Args:
            db_session: SQLAlchemy database session
            user_id: ID of the user this agent is serving
            model_name: Name of the Hugging Face model to use (optional, defaults to config)
        """
        self.db = db_session
        self.user_id = user_id
        self.task_service = TaskService(db_session)
        self.chat_service = ChatService(db_session)
        
        # Use the provided model name or fall back to the configured default
        self.model_name = model_name or settings.HF_MODEL_NAME
        self.api_url = f"https://api-inference.huggingface.co/models/{self.model_name}"
        self.headers = {"Authorization": f"Bearer {settings.HF_ACCESS_TOKEN}"} if settings.HF_ACCESS_TOKEN else {}
        
        # Check if we have access to the Hugging Face API
        self.has_api_access = bool(settings.HF_ACCESS_TOKEN)
        
        if not self.has_api_access:
            print("No Hugging Face access token provided. Using rule-based responses.")

    def process_request(self, user_message: str, conversation_id: int) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Process a user's natural language request and return an appropriate response.

        Args:
            user_message: The natural language message from the user
            conversation_id: The ID of the current conversation

        Returns:
            A tuple containing the response string and a list of tool calls made
        """
        # If we have API access, try to use the Hugging Face Inference API
        if self.has_api_access:
            try:
                # Format the prompt for conversation
                prompt = f"User: {user_message}\nAssistant:"
                
                # Call the Hugging Face Inference API
                response = requests.post(
                    self.api_url,
                    headers=self.headers,
                    json={
                        "inputs": prompt,
                        "parameters": {
                            "max_new_tokens": 100,
                            "temperature": 0.7,
                            "top_p": 0.9,
                            "return_full_text": False
                        },
                        "options": {
                            "wait_for_model": True,
                            "use_cache": True
                        }
                    },
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    if isinstance(result, list) and len(result) > 0 and 'generated_text' in result[0]:
                        assistant_response = result[0]['generated_text'].strip()
                        
                        # If the response contains task-related keywords, parse for tool calls
                        tool_calls = self._parse_for_tool_calls(user_message)
                        
                        return assistant_response, tool_calls
                    else:
                        print(f"Unexpected response format from Hugging Face API: {result}")
                else:
                    print(f"Hugging Face API error: {response.status_code} - {response.text}")
            except Exception as e:
                print(f"Error calling Hugging Face Inference API: {e}")
        
        # Fall back to rule-based processing if API call fails or no access token
        return self._rule_based_process(user_message)

    def process_request_with_context(self, user_message: str, conversation_id: int, conversation_history: list) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Process a user's natural language request with conversation context and return an appropriate response.

        Args:
            user_message: The natural language message from the user
            conversation_id: The ID of the current conversation
            conversation_history: List of previous messages in the conversation

        Returns:
            A tuple containing the response string and a list of tool calls made
        """
        # If we have conversation history and API access, format it as a conversation context
        if conversation_history and self.has_api_access:
            try:
                # Build conversation context from history
                conversation_context = ""
                for msg in conversation_history[-5:]:  # Use last 5 messages as context
                    role = "User" if msg.get('role') == 'user' else "Assistant"
                    content = msg.get('content', '')
                    conversation_context += f"{role}: {content}\n"
                
                # Add the current user message
                conversation_context += f"User: {user_message}\nAssistant:"
                
                # Call the Hugging Face Inference API with conversation context
                response = requests.post(
                    self.api_url,
                    headers=self.headers,
                    json={
                        "inputs": conversation_context,
                        "parameters": {
                            "max_new_tokens": 100,
                            "temperature": 0.7,
                            "top_p": 0.9,
                            "return_full_text": False
                        },
                        "options": {
                            "wait_for_model": True,
                            "use_cache": True
                        }
                    },
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    if isinstance(result, list) and len(result) > 0 and 'generated_text' in result[0]:
                        assistant_response = result[0]['generated_text'].strip()
                        
                        # If the response contains task-related keywords, parse for tool calls
                        tool_calls = self._parse_for_tool_calls(user_message)
                        
                        return assistant_response, tool_calls
                    else:
                        print(f"Unexpected response format from Hugging Face API: {result}")
                else:
                    print(f"Hugging Face API error: {response.status_code} - {response.text}")
            except Exception as e:
                print(f"Error calling Hugging Face Inference API with context: {e}")
        
        # Fall back to regular processing if contextual processing fails
        return self.process_request(user_message, conversation_id)

    def _rule_based_process(self, user_message: str) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Rule-based fallback for processing user requests when the model is unavailable.
        
        Args:
            user_message: The natural language message from the user
            
        Returns:
            A tuple containing the response string and a list of tool calls made
        """
        # Normalize the user message
        normalized_message = user_message.strip().lower()

        # Determine the intent based on the message
        intent = self._identify_intent(normalized_message)

        # Process the intent and get response and tool calls
        if intent == "create_task":
            return self._handle_create_task(normalized_message)
        elif intent == "list_tasks":
            return self._handle_list_tasks(normalized_message)
        elif intent == "update_task":
            return self._handle_update_task(normalized_message)
        elif intent == "complete_task":
            return self._handle_complete_task(normalized_message)
        elif intent == "delete_task":
            return self._handle_delete_task(normalized_message)
        elif intent == "greeting":
            return self._handle_greeting()
        elif intent == "help":
            return self._handle_help()
        else:
            return self._handle_unknown_request()

    def _identify_intent(self, message: str) -> str:
        """
        Identify the user's intent from their message.

        Args:
            message: The normalized user message

        Returns:
            A string representing the identified intent
        """
        # Look for keywords to identify the intent
        if any(word in message for word in ["add", "create", "make", "new", "task", "todo"]):
            # Check if it's asking for help or listing rather than creating
            if any(word in message for word in ["help", "list", "show", "display", "all"]):
                if any(word in message for word in ["task", "todo", "my"]):
                    return "list_tasks"
                else:
                    return "help"
            else:
                return "create_task"
        elif any(word in message for word in ["list", "show", "display", "all", "my", "tasks", "todos"]):
            return "list_tasks"
        elif any(word in message for word in ["update", "change", "modify", "edit"]):
            return "update_task"
        elif any(word in message for word in ["complete", "done", "finish", "finished"]):
            return "complete_task"
        elif any(word in message for word in ["delete", "remove", "cancel"]):
            return "delete_task"
        elif any(word in message for word in ["hello", "hi", "hey", "greetings"]):
            return "greeting"
        elif any(word in message for word in ["help", "assist", "what can you do"]):
            return "help"
        else:
            return "unknown"

    def _parse_for_tool_calls(self, message: str) -> List[Dict[str, Any]]:
        """
        Parse the user message to identify potential tool calls.
        
        Args:
            message: The user's message
            
        Returns:
            A list of tool calls identified in the message
        """
        # Normalize the message
        normalized_message = message.strip().lower()
        
        # Identify intent
        intent = self._identify_intent(normalized_message)
        
        # Generate appropriate tool call based on intent
        if intent == "create_task":
            task_details = self._extract_task_details(normalized_message)
            return [{
                "name": "add_task",
                "arguments": {
                    "user_id": self.user_id,
                    "title": task_details["title"],
                    "description": task_details["description"],
                    "priority": task_details["priority"],
                    "due_date": task_details["due_date"]
                }
            }]
        elif intent == "list_tasks":
            status_filter = None
            if "pending" in normalized_message or "incomplete" in normalized_message:
                status_filter = "pending"
            elif "in progress" in normalized_message:
                status_filter = "in_progress"
            elif "completed" in normalized_message:
                status_filter = "completed"

            tool_call_args = {
                "user_id": self.user_id
            }
            if status_filter:
                tool_call_args["status"] = status_filter

            return [{
                "name": "list_tasks",
                "arguments": tool_call_args
            }]
        elif intent == "complete_task":
            task_id = self._extract_task_id(normalized_message)
            if task_id:
                return [{
                    "name": "complete_task",
                    "arguments": {
                        "user_id": self.user_id,
                        "task_id": task_id
                    }
                }]
        elif intent == "delete_task":
            task_id = self._extract_task_id(normalized_message)
            if task_id:
                return [{
                    "name": "delete_task",
                    "arguments": {
                        "user_id": self.user_id,
                        "task_id": task_id
                    }
                }]
        elif intent == "update_task":
            task_id = self._extract_task_id(normalized_message)
            if task_id:
                return [{
                    "name": "get_task_details",
                    "arguments": {
                        "user_id": self.user_id,
                        "task_id": task_id
                    }
                }]
        
        return []

    def _extract_task_details(self, message: str) -> Dict[str, Any]:
        """
        Extract task details from a natural language message.

        Args:
            message: The user's message

        Returns:
            A dictionary with extracted task details (title, description, priority, etc.)
        """
        # Default values
        details = {
            "title": "",
            "description": None,
            "priority": "medium",
            "due_date": None
        }

        # Extract title - typically everything after "add task to" or "create task to"
        patterns = [
            r"(?:add|create|make|new)\s+(?:a\s+)?(?:task|todo)\s+(?:to|for)\s+(.+?)(?:\.|$)",
            r"(?:add|create|make|new)\s+(?:a\s+)?(?:task|todo)\s+(.+?)(?:\.|$)",
            r"(.+?)(?:\.|$)"
        ]

        title_match = None
        for pattern in patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                title_match = match.group(1).strip()
                break

        if title_match:
            details["title"] = title_match

        # Extract priority if mentioned
        if "high" in message:
            details["priority"] = "high"
        elif "urgent" in message:
            details["priority"] = "urgent"
        elif "low" in message:
            details["priority"] = "low"

        return details

    def _extract_task_id(self, message: str) -> int:
        """
        Extract task ID from a message.

        Args:
            message: The user's message

        Returns:
            The extracted task ID, or None if not found
        """
        # Look for numbers in the message that could represent a task ID
        numbers = re.findall(r'\d+', message)
        if numbers:
            return int(numbers[0])  # Return the first number found
        return None

    def _handle_create_task(self, message: str) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Handle a request to create a task.

        Args:
            message: The user's message

        Returns:
            A tuple containing the response and a list of tool calls
        """
        task_details = self._extract_task_details(message)

        # Prepare tool call
        tool_call = {
            "name": "add_task",
            "arguments": {
                "user_id": self.user_id,
                "title": task_details["title"],
                "description": task_details["description"],
                "priority": task_details["priority"],
                "due_date": task_details["due_date"]
            }
        }

        response = f"I'll create a task for you: '{task_details['title']}'"
        return response, [tool_call]

    def _handle_list_tasks(self, message: str) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Handle a request to list tasks.

        Args:
            message: The user's message

        Returns:
            A tuple containing the response and a list of tool calls
        """
        # Determine what type of tasks to list
        status_filter = None
        if "pending" in message or "incomplete" in message:
            status_filter = "pending"
        elif "in progress" in message:
            status_filter = "in_progress"
        elif "completed" in message:
            status_filter = "completed"

        # Prepare tool call
        tool_call_args = {
            "user_id": self.user_id
        }
        if status_filter:
            tool_call_args["status"] = status_filter

        tool_call = {
            "name": "list_tasks",
            "arguments": tool_call_args
        }

        status_text = f" that are {status_filter}" if status_filter else ""
        response = f"I'll show you your tasks{status_text}."
        return response, [tool_call]

    def _handle_update_task(self, message: str) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Handle a request to update a task.

        Args:
            message: The user's message

        Returns:
            A tuple containing the response and a list of tool calls
        """
        task_id = self._extract_task_id(message)
        if not task_id:
            return "I couldn't identify which task to update. Please specify a task number.", []

        # For now, just acknowledge the request - the actual update would require more complex parsing
        # to determine what specifically needs to be updated
        tool_call = {
            "name": "get_task_details",
            "arguments": {
                "user_id": self.user_id,
                "task_id": task_id
            }
        }

        response = f"I'll help you update task #{task_id}. Could you please specify what you'd like to change?"
        return response, [tool_call]

    def _handle_complete_task(self, message: str) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Handle a request to complete a task.

        Args:
            message: The user's message

        Returns:
            A tuple containing the response and a list of tool calls
        """
        task_id = self._extract_task_id(message)
        if not task_id:
            return "I couldn't identify which task to complete. Please specify a task number.", []

        tool_call = {
            "name": "complete_task",
            "arguments": {
                "user_id": self.user_id,
                "task_id": task_id
            }
        }

        response = f"I'll mark task #{task_id} as completed."
        return response, [tool_call]

    def _handle_delete_task(self, message: str) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Handle a request to delete a task.

        Args:
            message: The user's message

        Returns:
            A tuple containing the response and a list of tool calls
        """
        task_id = self._extract_task_id(message)
        if not task_id:
            return "I couldn't identify which task to delete. Please specify a task number.", []

        tool_call = {
            "name": "delete_task",
            "arguments": {
                "user_id": self.user_id,
                "task_id": task_id
            }
        }

        response = f"I'll delete task #{task_id}."
        return response, [tool_call]

    def _handle_greeting(self) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Handle a greeting from the user.

        Returns:
            A tuple containing the response and a list of tool calls
        """
        response = "Hello! I'm your AI task assistant. You can ask me to add, list, update, complete, or delete tasks. How can I help you today?"
        return response, []

    def _handle_help(self) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Handle a help request from the user.

        Returns:
            A tuple containing the response and a list of tool calls
        """
        response = (
            "I'm your AI task assistant! Here's what I can do:\n"
            "- Add tasks: 'Add a task to buy groceries'\n"
            "- List tasks: 'Show me my tasks' or 'What are my pending tasks?'\n"
            "- Update tasks: 'Change the title of task #1 to new title'\n"
            "- Complete tasks: 'Complete task #1' or 'Mark task #1 as done'\n"
            "- Delete tasks: 'Delete task #1'\n"
            "Just tell me what you'd like to do with your tasks!"
        )
        return response, []

    def _handle_unknown_request(self) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Handle an unrecognized request from the user.

        Returns:
            A tuple containing the response and a list of tool calls
        """
        response = (
            "I'm not sure I understood that. I can help you manage your tasks - "
            "you can ask me to add, list, update, complete, or delete tasks. "
            "For example, you can say 'Add a task to buy groceries' or 'Show me my tasks'. "
            "How can I help you?"
        )
        return response, []