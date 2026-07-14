import asyncio
from src.agents.messaging_agent import MessagingAgent
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

async def main():
    """Main entry point for the messaging agent."""
    
    # Initialize agent with all platforms
    agent = MessagingAgent(
        platforms=["discord", "whatsapp"],
        max_context_messages=10
    )
    
    try:
        await agent.start()
    except KeyboardInterrupt:
        logger.info("Shutting down agent...")
        await agent.stop()

if __name__ == "__main__":
    asyncio.run(main())
