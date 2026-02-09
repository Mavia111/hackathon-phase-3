from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from backend.src.config.settings import settings
from backend.src.database.models import Base

# Create the database engine
if settings.DATABASE_URL.startswith("sqlite"):
    # SQLite doesn't support pool_pre_ping and pool_recycle
    engine = create_engine(
        settings.DATABASE_URL,
        echo=False,           # Set to True for SQL query logging
        connect_args={"check_same_thread": False}  # Required for SQLite with threading
    )
else:
    # PostgreSQL supports connection pooling
    engine = create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True,   # Verify connections before use
        pool_recycle=300,     # Recycle connections every 5 minutes
        echo=False            # Set to True for SQL query logging
    )

# Create a configured "Session" class
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    """
    Dependency function that provides database sessions.

    This function is meant to be used as a FastAPI dependency.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """
    Initialize the database by creating all tables.

    This function creates all tables defined in the models if they don't exist.
    """
    Base.metadata.create_all(bind=engine)