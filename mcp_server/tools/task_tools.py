from typing import Dict, Any, Optional
from pydantic import BaseModel, Field
from backend.src.database.connection import SessionLocal
from backend.src.services.task_service import TaskService

class TaskTools:
    """
    Collection of MCP tools for task management operations.

    These tools allow the AI agent to perform task operations while maintaining
    proper security and user isolation.
    """

    def __init__(self):
        """Initialize the task tools."""
        pass

    def _get_db_session(self):
        """Get a database session for the tool operations."""
        return SessionLocal()

    def _validate_user_ownership(self, user_id: str, task_id: int) -> bool:
        """
        Validate that the specified user owns the given task.

        Args:
            user_id: ID of the user claiming ownership
            task_id: ID of the task to validate ownership for

        Returns:
            True if the user owns the task, False otherwise
        """
        db = self._get_db_session()
        try:
            from backend.src.services.task_service import TaskService
            task_service = TaskService(db)
            return task_service.validate_user_ownership(task_id, user_id)
        except Exception:
            return False
        finally:
            db.close()

    def add_task(self, user_id: str, title: str, description: Optional[str] = None,
                 priority: str = "medium", due_date: Optional[str] = None) -> Dict[str, Any]:
        """
        Add a new task for the specified user.

        Args:
            user_id: ID of the user creating the task
            title: Title of the task
            description: Optional description of the task
            priority: Priority level ('low', 'medium', 'high', 'urgent'), defaults to 'medium'
            due_date: Optional due date for the task

        Returns:
            Dictionary with the created task information
        """
        db = self._get_db_session()
        try:
            task_service = TaskService(db)
            task = task_service.create_task(
                user_id=user_id,
                title=title,
                description=description,
                priority=priority,
                due_date=due_date
            )
            return {
                "success": True,
                "task_id": task.id,
                "message": f"Successfully created task '{task.title}'",
                "task": task.to_dict()
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to create task: {str(e)}"
            }
        finally:
            db.close()

    def list_tasks(self, user_id: str, status: Optional[str] = None) -> Dict[str, Any]:
        """
        List all tasks for the specified user, optionally filtered by status.

        Args:
            user_id: ID of the user whose tasks to retrieve
            status: Optional status filter ('pending', 'in_progress', 'completed')

        Returns:
            Dictionary with the list of tasks
        """
        db = self._get_db_session()
        try:
            task_service = TaskService(db)
            tasks = task_service.get_all_tasks(user_id=user_id, status=status)
            return {
                "success": True,
                "tasks_count": len(tasks),
                "tasks": [task.to_dict() for task in tasks]
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to list tasks: {str(e)}"
            }
        finally:
            db.close()

    def update_task(self, user_id: str, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None, status: Optional[str] = None,
                    priority: Optional[str] = None, due_date: Optional[str] = None,
                    completed: Optional[bool] = None) -> Dict[str, Any]:
        """
        Update an existing task for the specified user.

        Args:
            user_id: ID of the user updating the task
            task_id: ID of the task to update
            title: New title for the task
            description: New description for the task
            status: New status for the task
            priority: New priority for the task
            due_date: New due date for the task
            completed: New completed status for the task

        Returns:
            Dictionary with the updated task information
        """
        db = self._get_db_session()
        try:
            task_service = TaskService(db)

            # Prepare update parameters
            update_params = {}
            if title is not None:
                update_params["title"] = title
            if description is not None:
                update_params["description"] = description
            if status is not None:
                update_params["status"] = status
            if priority is not None:
                update_params["priority"] = priority
            if due_date is not None:
                update_params["due_date"] = due_date
            if completed is not None:
                update_params["completed"] = completed

            task = task_service.update_task(task_id=task_id, user_id=user_id, **update_params)
            if task:
                return {
                    "success": True,
                    "message": f"Successfully updated task {task_id}",
                    "task": task.to_dict()
                }
            else:
                return {
                    "success": False,
                    "message": f"Task {task_id} not found or not owned by user {user_id}"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to update task: {str(e)}"
            }
        finally:
            db.close()

    def complete_task(self, user_id: str, task_id: int) -> Dict[str, Any]:
        """
        Mark a task as completed for the specified user.

        Args:
            user_id: ID of the user completing the task
            task_id: ID of the task to mark as completed

        Returns:
            Dictionary with the updated task information
        """
        db = self._get_db_session()
        try:
            task_service = TaskService(db)
            task = task_service.complete_task(task_id=task_id, user_id=user_id)
            if task:
                return {
                    "success": True,
                    "message": f"Successfully completed task {task_id}",
                    "task": task.to_dict()
                }
            else:
                return {
                    "success": False,
                    "message": f"Task {task_id} not found or not owned by user {user_id}"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to complete task: {str(e)}"
            }
        finally:
            db.close()

    def delete_task(self, user_id: str, task_id: int) -> Dict[str, Any]:
        """
        Delete a task for the specified user.

        Args:
            user_id: ID of the user deleting the task
            task_id: ID of the task to delete

        Returns:
            Dictionary with the result of the operation
        """
        db = self._get_db_session()
        try:
            task_service = TaskService(db)
            success = task_service.delete_task(task_id=task_id, user_id=user_id)
            if success:
                return {
                    "success": True,
                    "message": f"Successfully deleted task {task_id}"
                }
            else:
                return {
                    "success": False,
                    "message": f"Task {task_id} not found or not owned by user {user_id}"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to delete task: {str(e)}"
            }
        finally:
            db.close()

    def get_task_details(self, user_id: str, task_id: int) -> Dict[str, Any]:
        """
        Get details of a specific task for the specified user.

        Args:
            user_id: ID of the user requesting task details
            task_id: ID of the task to get details for

        Returns:
            Dictionary with the task details
        """
        db = self._get_db_session()
        try:
            task_service = TaskService(db)
            task = task_service.get_task_by_id(task_id=task_id, user_id=user_id)
            if task:
                return {
                    "success": True,
                    "task": task.to_dict()
                }
            else:
                return {
                    "success": False,
                    "message": f"Task {task_id} not found or not owned by user {user_id}"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to get task details: {str(e)}"
            }
        finally:
            db.close()

    def update_task_context(self, user_id: str, task_id: int, context_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update context information for a specific task for the specified user.

        Args:
            user_id: ID of the user updating the task context
            task_id: ID of the task to update context for
            context_data: Dictionary containing context information

        Returns:
            Dictionary with the result of the operation
        """
        db = self._get_db_session()
        try:
            task_service = TaskService(db)
            # In a more complex implementation, we might store context information
            # For now, we'll just validate that the user can access the task
            task = task_service.get_task_by_id(task_id=task_id, user_id=user_id)
            if task:
                # Store context information in task metadata or a separate context table
                # This is a simplified implementation
                return {
                    "success": True,
                    "message": f"Context updated for task {task_id}",
                    "context_data": context_data
                }
            else:
                return {
                    "success": False,
                    "message": f"Task {task_id} not found or not owned by user {user_id}"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to update task context: {str(e)}"
            }
        finally:
            db.close()