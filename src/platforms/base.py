from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Message:
    """Unified message format across platforms."""
    platform: str
    user_id: str
    username: str
    content: str
    timestamp: datetime
    message_id: str
    reply_to: Optional[str] = None
    attachments: list = None

class BasePlatform(ABC):
    """Abstract base class for messaging platforms."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.is_connected = False
    
    @abstractmethod
    async def connect(self):
        """Connect to the platform."""
        pass
    
    @abstractmethod
    async def disconnect(self):
        """Disconnect from the platform."""
        pass
    
    @abstractmethod
    async def send_message(self, user_id: str, content: str) -> bool:
        """Send a message to a user."""
        pass
    
    @abstractmethod
    async def listen(self):
        """Listen for incoming messages."""
        pass
    
    async def format_message(self, content: str) -> str:
        """Format message for the platform."""
        return content
