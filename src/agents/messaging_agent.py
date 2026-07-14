import asyncio
from typing import List, Dict, Optional, Callable
from datetime import datetime
from src.utils.logger import setup_logger
from src.utils.config import Config
from src.llm.openai_client import OpenAIClient
from src.platforms.discord import DiscordPlatform
from src.platforms.whatsapp import WhatsAppPlatform
from src.platforms.base import Message

logger = setup_logger(__name__)

class MessagingAgent:
    """Main AI messaging agent coordinating all platforms."""
    
    def __init__(
        self,
        model: str = None,
        platforms: List[str] = None,
        enable_logging: bool = True,
        max_context_messages: int = None
    ):
        self.model = model or Config.LLM_MODEL
        self.platforms_list = platforms or ["discord", "whatsapp"]
        self.max_context_messages = max_context_messages or Config.MAX_CONTEXT_MESSAGES
        
        # Initialize LLM
        self.llm = OpenAIClient(model=self.model)
        
        # Initialize platforms
        self.platforms: Dict[str, any] = {}
        self.conversation_history: Dict[str, List[Dict]] = {}
        
        self._initialize_platforms()
    
    def _initialize_platforms(self):
        """Initialize configured platforms."""
        if "discord" in self.platforms_list:
            try:
                self.platforms["discord"] = DiscordPlatform()
                logger.info("Discord platform initialized")
            except Exception as e:
                logger.warning(f"Failed to initialize Discord: {e}")
        
        if "whatsapp" in self.platforms_list:
            try:
                self.platforms["whatsapp"] = WhatsAppPlatform()
                logger.info("WhatsApp platform initialized")
            except Exception as e:
                logger.warning(f"Failed to initialize WhatsApp: {e}")
    
    async def process_message(self, message: Message) -> str:
        """Process incoming message and generate response."""
        try:
            # Initialize conversation history for user if needed
            user_key = f"{message.platform}:{message.user_id}"
            if user_key not in self.conversation_history:
                self.conversation_history[user_key] = []
            
            # Add user message to history
            self.conversation_history[user_key].append({
                "role": "user",
                "content": message.content,
                "timestamp": message.timestamp.isoformat()
            })
            
            # Keep only recent messages
            messages = self.conversation_history[user_key][-self.max_context_messages:]
            
            # Generate response
            response = await self.llm.generate_response(messages)
            
            # Add assistant response to history
            self.conversation_history[user_key].append({
                "role": "assistant",
                "content": response,
                "timestamp": datetime.now().isoformat()
            })
            
            # Send response back to platform
            platform = self.platforms.get(message.platform)
            if platform:
                await platform.send_message(message.user_id, response)
            
            logger.info(f"Processed message from {message.username} on {message.platform}")
            return response
        
        except Exception as e:
            logger.error(f"Error processing message: {e}")
            raise
    
    async def start(self):
        """Start the messaging agent."""
        logger.info("Starting AI Messaging Agent")
        
        tasks = []
        for platform_name, platform in self.platforms.items():
            # Set callback for messages
            platform.message_callback = self.process_message
            tasks.append(platform.listen())
        
        try:
            await asyncio.gather(*tasks)
        except KeyboardInterrupt:
            logger.info("Agent interrupted by user")
            await self.stop()
    
    async def stop(self):
        """Stop the messaging agent."""
        logger.info("Stopping AI Messaging Agent")
        for platform in self.platforms.values():
            await platform.disconnect()
