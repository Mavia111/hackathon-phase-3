import pytest
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session
from backend.src.database.models import Task
from backend.src.services.task_service import TaskService

class TestTaskService:
    """Unit tests for the TaskService class."""

    @pytest.fixture
    def mock_db_session(self):
        """Mock database session for testing."""
        return MagicMock(spec=Session)

    @pytest.fixture
    def task_service(self, mock_db_session):
        """Create a TaskService instance with a mock database session."""
        return TaskService(mock_db_session)

    def test_create_task_success(self, task_service, mock_db_session):
        """Test successful task creation."""
        # Arrange
        user_id = "user123"
        title = "Test task"
        description = "Test description"

        # Mock task creation
        mock_task = MagicMock(spec=Task)
        mock_task.id = 1
        mock_task.user_id = user_id
        mock_task.title = title
        mock_task.description = description

        mock_db_session.add.return_value = None
        mock_db_session.commit.return_value = None
        mock_db_session.refresh.return_value = None
        task_service.db.query.return_value.filter.return_value.first.return_value = None

        # Act
        with patch('backend.src.services.task_service.Task', return_value=mock_task):
            result = task_service.create_task(user_id, title, description)

        # Assert
        assert result is not None
        assert result.title == title
        assert result.user_id == user_id
        mock_db_session.add.assert_called_once()
        mock_db_session.commit.assert_called_once()

    def test_get_task_by_id_success(self, task_service, mock_db_session):
        """Test retrieving a task by ID."""
        # Arrange
        task_id = 1
        user_id = "user123"

        mock_task = MagicMock(spec=Task)
        mock_task.id = task_id
        mock_task.user_id = user_id

        query_mock = MagicMock()
        query_mock.filter.return_value.first.return_value = mock_task
        task_service.db.query.return_value = query_mock

        # Act
        result = task_service.get_task_by_id(task_id, user_id)

        # Assert
        assert result is not None
        assert result.id == task_id
        assert result.user_id == user_id
        query_mock.filter.assert_called_once()

    def test_get_all_tasks_by_user(self, task_service, mock_db_session):
        """Test retrieving all tasks for a user."""
        # Arrange
        user_id = "user123"

        mock_task1 = MagicMock(spec=Task)
        mock_task1.id = 1
        mock_task1.user_id = user_id

        mock_task2 = MagicMock(spec=Task)
        mock_task2.id = 2
        mock_task2.user_id = user_id

        mock_tasks = [mock_task1, mock_task2]

        query_mock = MagicMock()
        query_mock.filter.return_value.order_by.return_value.all.return_value = mock_tasks
        task_service.db.query.return_value = query_mock

        # Act
        result = task_service.get_all_tasks(user_id)

        # Assert
        assert len(result) == 2
        assert all(task.user_id == user_id for task in result)
        query_mock.filter.assert_called_once()

    def test_update_task_success(self, task_service, mock_db_session):
        """Test updating a task."""
        # Arrange
        task_id = 1
        user_id = "user123"
        new_title = "Updated title"

        mock_task = MagicMock(spec=Task)
        mock_task.id = task_id
        mock_task.user_id = user_id
        mock_task.title = "Old title"

        query_mock = MagicMock()
        query_mock.filter.return_value.first.return_value = mock_task
        task_service.db.query.return_value = query_mock

        # Act
        result = task_service.update_task(task_id, user_id, title=new_title)

        # Assert
        assert result is not None
        assert result.title == new_title
        query_mock.filter.assert_called_once()

    def test_delete_task_success(self, task_service, mock_db_session):
        """Test deleting a task."""
        # Arrange
        task_id = 1
        user_id = "user123"

        mock_task = MagicMock(spec=Task)
        mock_task.id = task_id
        mock_task.user_id = user_id

        query_mock = MagicMock()
        query_mock.filter.return_value.first.return_value = mock_task
        task_service.db.query.return_value = query_mock

        # Act
        result = task_service.delete_task(task_id, user_id)

        # Assert
        assert result is True
        mock_db_session.delete.assert_called_once_with(mock_task)
        mock_db_session.commit.assert_called_once()