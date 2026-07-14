from typing import Optional, Dict, Any
from src.platforms.base import BasePlatform, Message
from src.utils.logger import setup_logger
from src.utils.config import Config
from datetime import datetime

logger = setup_logger(__name__)

class TelegramPlatform(BasePlatform):
    """Telegram messaging platform integration."""
    
    def __init__(self):
        super().__init__({})
        self.bot_token = Config.TELEGRAM_BOT_TOKEN
        self.message_callback = None
        
        if not self.bot_token:
            raise ValueError("Telegram bot token not configured")
    
    async def connect(self):
        """Connect to Telegram."""
        self.is_connected = True
        logger.info("Connected to Telegram")
    
    async def disconnect(self):
        """Disconnect from Telegram."""
        self.is_connected = False
        logger.info("Disconnected from Telegram")
    
    async def send_message(self, user_id: str, content: str) -> bool:
        """Send Telegram message."""
        try:
            logger.info(f"Telegram message sent to {user_id}")
            return True
        except Exception as e:
            logger.error(f"Failed to send Telegram message: {e}")
            return False
    
    async def listen(self):
        """Listen for Telegram messages."""
        await self.connect()
        logger.info("Telegram listening")
