from twilio.rest import Client
from typing import Optional
from src.platforms.base import BasePlatform, Message
from src.utils.logger import setup_logger
from src.utils.config import Config
from datetime import datetime
import json

logger = setup_logger(__name__)

class WhatsAppPlatform(BasePlatform):
    """WhatsApp messaging platform integration via Twilio."""
    
    def __init__(self):
        super().__init__({})
        self.twilio_client = None
        self.phone_number = Config.WHATSAPP_PHONE_NUMBER
        self.message_callback = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize Twilio client."""
        try:
            self.twilio_client = Client(
                Config.WHATSAPP_ACCOUNT_SID,
                Config.WHATSAPP_API_TOKEN
            )
            self.is_connected = True
            logger.info("WhatsApp platform initialized")
        except Exception as e:
            logger.error(f"Failed to initialize WhatsApp: {e}")
            raise
    
    async def connect(self):
        """Connect to WhatsApp (Twilio)."""
        self.is_connected = True
        logger.info("Connected to WhatsApp")
    
    async def disconnect(self):
        """Disconnect from WhatsApp."""
        self.is_connected = False
        logger.info("Disconnected from WhatsApp")
    
    async def send_message(self, user_id: str, content: str) -> bool:
        """Send WhatsApp message via Twilio."""
        try:
            message = self.twilio_client.messages.create(
                from_=f"whatsapp:{self.phone_number}",
                body=content,
                to=f"whatsapp:{user_id}"
            )
            logger.info(f"WhatsApp message sent: {message.sid}")
            return True
        except Exception as e:
            logger.error(f"Failed to send WhatsApp message: {e}")
            return False
    
    async def listen(self):
        """Listen for WhatsApp messages via webhook."""
        logger.info("WhatsApp listening (webhook mode)")
    
    def process_webhook(self, payload: dict) -> Optional[Message]:
        """Process incoming webhook from Twilio."""
        try:
            message = Message(
                platform="whatsapp",
                user_id=payload.get("From", "").replace("whatsapp:", ""),
                username=payload.get("ProfileName", "Unknown"),
                content=payload.get("Body", ""),
                timestamp=datetime.now(),
                message_id=payload.get("MessageSid", ""),
            )
            return message
        except Exception as e:
            logger.error(f"Error processing WhatsApp webhook: {e}")
            return None
