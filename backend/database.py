"""
Trivia Question Tracker - Database Connection
Sets up SQLAlchemy engine and session management
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from contextlib import contextmanager
from models import Base
import os

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./trivia.db")

# Create engine
# echo=True will print SQL statements (useful for debugging)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {},
    echo=False  # Set to True to see SQL queries
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """Initialize the database by creating all tables"""
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


@contextmanager
def get_db():
    """
    Context manager for database sessions
    Usage:
        with get_db() as db:
            # do database operations
            db.query(Question).all()
    """
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def get_session() -> Session:
    """
    Get a database session (manual management)
    Don't forget to close the session when done!
    Usage:
        db = get_session()
        try:
            # do operations
        finally:
            db.close()
    """
    return SessionLocal()


if __name__ == "__main__":
    # When run directly, initialize the database
    print("Initializing database...")
    init_db()
    print("Database is ready!")