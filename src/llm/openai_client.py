import openai
from typing import Optional, List, Dict
from src.utils.config import Config
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class OpenAIClient:
    """OpenAI API client for generating responses."""
    
    def __init__(self, api_key: Optional[str] = None, model: str = None):
        self.api_key = api_key or Config.OPENAI_API_KEY
        self.model = model or Config.LLM_MODEL
        openai.api_key = self.api_key
        
        if not self.api_key:
            raise ValueError("OpenAI API key not configured")
    
    async def generate_response(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 500
    ) -> str:
        """Generate response using OpenAI API."""
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            raise
    
    async def generate_stream(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 500
    ):
        """Stream response from OpenAI."""
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=True
            )
            for chunk in response:
                yield chunk.choices[0].delta.content
        except Exception as e:
            logger.error(f"Error streaming response: {e}")
            raise
