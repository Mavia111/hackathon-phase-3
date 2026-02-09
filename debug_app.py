import os
os.environ['NEON_DB_URL'] = 'sqlite:///./task_chatbot.db'
os.environ['OPENAI_API_KEY'] = 'your_openai_api_key_here'
os.environ['BETTER_AUTH_SECRET'] = 'your_better_auth_secret_here'
os.environ['JWT_SECRET_KEY'] = 'your_jwt_secret_key_here'
os.environ['DEBUG'] = 'true'
os.environ['MCP_SERVER_PORT'] = '8080'

print('Environment set')

try:
    from backend.src.config.settings import settings
    print('Settings imported successfully')
    print('DB URL:', settings.DATABASE_URL)
except Exception as e:
    print('Error importing settings:', e)
    exit(1)

try:
    from backend.src.api.main import app
    print('App imported successfully')
except Exception as e:
    print('Error importing app:', e)
    import traceback
    traceback.print_exc()

try:
    import uvicorn
    print('Uvicorn imported successfully')
    uvicorn.run(app, host='127.0.0.1', port=8000, log_level='info')
except Exception as e:
    print('Error running app:', e)
    import traceback
    traceback.print_exc()