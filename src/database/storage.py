from sqlalchemy import create_engine, Column, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from src.utils.config import Config
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

Base = declarative_base()

class ConversationHistory(Base):
    """Store conversation history."""
    __tablename__ = "conversation_history"
    
    id = Column(String, primary_key=True)
    user_id = Column(String)
    platform = Column(String)
    role = Column(String)  # 'user' or 'assistant'
    content = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

class Database:
    """Database connection and session management."""
    
    def __init__(self, database_url: str = None):
        self.database_url = database_url or Config.DATABASE_URL
        self.engine = create_engine(self.database_url)
        self.SessionLocal = sessionmaker(bind=self.engine)
        
        # Create tables
        Base.metadata.create_all(self.engine)
        logger.info(f"Database initialized: {self.database_url}")
    
    def get_session(self):
        """Get a database session."""
        return self.SessionLocal()
