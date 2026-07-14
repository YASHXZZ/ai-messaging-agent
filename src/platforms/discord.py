import discord
from discord.ext import commands
from typing import Optional, Dict, Any
from src.platforms.base import BasePlatform, Message
from src.utils.logger import setup_logger
from src.utils.config import Config
from datetime import datetime

logger = setup_logger(__name__)

class DiscordPlatform(BasePlatform):
    """Discord messaging platform integration."""
    
    def __init__(self):
        super().__init__({})
        self.bot = commands.Bot(
            command_prefix="!",
            intents=discord.Intents.default()
        )
        self.message_callback = None
        self._setup_handlers()
    
    def _setup_handlers(self):
        """Setup Discord event handlers."""
        @self.bot.event
        async def on_ready():
            logger.info(f"Discord bot logged in as {self.bot.user}")
            self.is_connected = True
        
        @self.bot.event
        async def on_message(message: discord.Message):
            if message.author == self.bot.user:
                return
            
            # Convert Discord message to unified format
            unified_message = Message(
                platform="discord",
                user_id=str(message.author.id),
                username=message.author.name,
                content=message.content,
                timestamp=datetime.now(),
                message_id=str(message.id),
                attachments=[att.url for att in message.attachments]
            )
            
            if self.message_callback:
                await self.message_callback(unified_message)
    
    async def connect(self):
        """Connect to Discord."""
        if not Config.DISCORD_BOT_TOKEN:
            raise ValueError("Discord bot token not configured")
        
        try:
            await self.bot.start(Config.DISCORD_BOT_TOKEN)
        except Exception as e:
            logger.error(f"Failed to connect to Discord: {e}")
            raise
    
    async def disconnect(self):
        """Disconnect from Discord."""
        await self.bot.close()
        self.is_connected = False
    
    async def send_message(self, user_id: str, content: str) -> bool:
        """Send DM to a Discord user."""
        try:
            user = await self.bot.fetch_user(int(user_id))
            await user.send(content)
            return True
        except Exception as e:
            logger.error(f"Failed to send Discord message: {e}")
            return False
    
    async def listen(self):
        """Listen for Discord messages (runs continuously)."""
        await self.connect()
