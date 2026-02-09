import os
os.environ['NEON_DB_URL'] = 'sqlite:///./task_chatbot.db'

from backend.src.database.connection import init_db
init_db()

print('Database initialized')