import os
os.environ['NEON_DB_URL'] = 'sqlite:///./task_chatbot.db'

from backend.src.database.connection import engine
from sqlalchemy import inspect

inspector = inspect(engine)
tables = inspector.get_table_names()
print('Tables in database:', tables)

# Check for required tables
required_tables = ['conversations', 'tasks', 'messages']
for table in required_tables:
    if table in tables:
        print(f'✓ {table} table exists')
    else:
        print(f'✗ {table} table does not exist')