from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_, desc
from backend.src.database.models import Task
from backend.src.utils.error_handlers import log_error

class TaskService:
    """
    Service class for managing tasks in the AI Task Chatbot application.

    This service provides methods for creating, reading, updating, and deleting tasks,
    with proper user ownership validation to ensure data isolation.
    """

    def __init__(self, db_session: Session):
        """
        Initialize the TaskService with a database session.

        Args:
            db_session: SQLAlchemy database session
        """
        self.db = db_session

    def create_task(self, user_id: str, title: str, description: str = None,
                   priority: str = 'medium', due_date: str = None) -> Task:
        """
        Create a new task for the specified user.

        Args:
            user_id: ID of the user creating the task
            title: Title of the task
            description: Optional description of the task
            priority: Priority level ('low', 'medium', 'high', 'urgent'), defaults to 'medium'
            due_date: Optional due date for the task

        Returns:
            The created Task object

        Raises:
            Exception: If there's an error during task creation
        """
        try:
            # Validate priority
            valid_priorities = ['low', 'medium', 'high', 'urgent']
            if priority not in valid_priorities:
                raise ValueError(f"Invalid priority: {priority}. Must be one of {valid_priorities}")

            # Create new task
            task = Task(
                user_id=user_id,
                title=title.strip(),
                description=description,
                priority=priority,
                due_date=due_date
            )

            self.db.add(task)
            self.db.commit()
            self.db.refresh(task)

            return task
        except Exception as e:
            self.db.rollback()
            log_error(f"Error creating task for user {user_id}: {str(e)}")
            raise

    def get_task_by_id(self, task_id: int, user_id: str) -> Optional[Task]:
        """
        Retrieve a task by its ID for the specified user.

        Args:
            task_id: ID of the task to retrieve
            user_id: ID of the user requesting the task

        Returns:
            The Task object if found and owned by the user, None otherwise
        """
        try:
            task = self.db.query(Task).filter(
                and_(Task.id == task_id, Task.user_id == user_id)
            ).first()
            return task
        except Exception as e:
            log_error(f"Error retrieving task {task_id} for user {user_id}: {str(e)}")
            raise

    def get_all_tasks(self, user_id: str, status: str = None) -> List[Task]:
        """
        Retrieve all tasks for the specified user, optionally filtered by status.

        Args:
            user_id: ID of the user whose tasks to retrieve
            status: Optional status filter ('pending', 'in_progress', 'completed')

        Returns:
            List of Task objects belonging to the user
        """
        try:
            # Ensure that user can only access their own tasks
            query = self.db.query(Task).filter(Task.user_id == user_id)

            if status:
                query = query.filter(Task.status == status)

            tasks = query.order_by(desc(Task.created_at)).all()
            return tasks
        except Exception as e:
            log_error(f"Error retrieving tasks for user {user_id}: {str(e)}")
            raise

    def validate_user_ownership(self, task_id: int, user_id: str) -> bool:
        """
        Validate that the specified user owns the given task.

        Args:
            task_id: ID of the task to validate ownership for
            user_id: ID of the user claiming ownership

        Returns:
            True if the user owns the task, False otherwise
        """
        try:
            task = self.db.query(Task).filter(
                and_(Task.id == task_id, Task.user_id == user_id)
            ).first()

            return task is not None
        except Exception as e:
            log_error(f"Error validating ownership of task {task_id} for user {user_id}: {str(e)}")
            return False

    def update_task(self, task_id: int, user_id: str, **kwargs) -> Optional[Task]:
        """
        Update a task with the provided fields if owned by the specified user.

        Args:
            task_id: ID of the task to update
            user_id: ID of the user attempting to update the task
            **kwargs: Fields to update (title, description, status, priority, due_date, completed)

        Returns:
            The updated Task object if successful, None if not found or not owned by user
        """
        try:
            # Get the task owned by the user
            task = self.db.query(Task).filter(
                and_(Task.id == task_id, Task.user_id == user_id)
            ).first()

            if not task:
                return None

            # Validate and update fields
            valid_fields = {'title', 'description', 'status', 'priority', 'due_date', 'completed'}

            for field, value in kwargs.items():
                if field in valid_fields:
                    if field == 'title' and value:
                        setattr(task, field, value.strip())
                    elif field == 'status':
                        valid_statuses = ['pending', 'in_progress', 'completed']
                        if value in valid_statuses:
                            setattr(task, field, value)
                        else:
                            raise ValueError(f"Invalid status: {value}. Must be one of {valid_statuses}")
                    elif field == 'priority':
                        valid_priorities = ['low', 'medium', 'high', 'urgent']
                        if value in valid_priorities:
                            setattr(task, field, value)
                        else:
                            raise ValueError(f"Invalid priority: {value}. Must be one of {valid_priorities}")
                    else:
                        setattr(task, field, value)

            self.db.commit()
            self.db.refresh(task)

            return task
        except Exception as e:
            self.db.rollback()
            log_error(f"Error updating task {task_id} for user {user_id}: {str(e)}")
            raise

    def delete_task(self, task_id: int, user_id: str) -> bool:
        """
        Delete a task if owned by the specified user.

        Args:
            task_id: ID of the task to delete
            user_id: ID of the user attempting to delete the task

        Returns:
            True if the task was deleted, False if not found or not owned by user
        """
        try:
            task = self.db.query(Task).filter(
                and_(Task.id == task_id, Task.user_id == user_id)
            ).first()

            if not task:
                return False

            self.db.delete(task)
            self.db.commit()

            return True
        except Exception as e:
            self.db.rollback()
            log_error(f"Error deleting task {task_id} for user {user_id}: {str(e)}")
            raise

    def complete_task(self, task_id: int, user_id: str) -> Optional[Task]:
        """
        Mark a task as completed if owned by the specified user.

        Args:
            task_id: ID of the task to mark as completed
            user_id: ID of the user attempting to complete the task

        Returns:
            The updated Task object if successful, None if not found or not owned by user
        """
        return self.update_task(task_id, user_id, status='completed', completed=True)

    def get_tasks_by_priority(self, user_id: str, priority: str) -> List[Task]:
        """
        Retrieve all tasks for the specified user with a specific priority.

        Args:
            user_id: ID of the user whose tasks to retrieve
            priority: Priority level to filter by ('low', 'medium', 'high', 'urgent')

        Returns:
            List of Task objects with the specified priority
        """
        try:
            valid_priorities = ['low', 'medium', 'high', 'urgent']
            if priority not in valid_priorities:
                raise ValueError(f"Invalid priority: {priority}. Must be one of {valid_priorities}")

            tasks = self.db.query(Task).filter(
                and_(Task.user_id == user_id, Task.priority == priority)
            ).order_by(desc(Task.created_at)).all()

            return tasks
        except Exception as e:
            log_error(f"Error retrieving tasks with priority {priority} for user {user_id}: {str(e)}")
            raise