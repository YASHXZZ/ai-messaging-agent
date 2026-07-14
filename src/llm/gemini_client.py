"""
Gemini LLM Client
Handles interactions with Google's Gemini API
"""

import os
import logging
from typing import Optional, List, Dict, Any
import google.generativeai as genai

logger = logging.getLogger(__name__)


class GeminiClient:
    """Client for interacting with Google Gemini API"""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gemini-pro"):
        """
        Initialize Gemini client
        
        Args:
            api_key: Gemini API key (uses GEMINI_API_KEY env var if not provided)
            model: Model name to use (default: gemini-pro)
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not provided")
        
        genai.configure(api_key=self.api_key)
        self.model_name = model
        self.model = genai.GenerativeModel(model)
        logger.info(f"Initialized Gemini client with model: {model}")
    
    async def generate_response(
        self,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 1000,
        system_prompt: Optional[str] = None,
        **kwargs
    ) -> str:
        """
        Generate response from Gemini
        
        Args:
            prompt: User prompt/message
            temperature: Temperature for generation (0-1)
            max_tokens: Maximum tokens in response
            system_prompt: System prompt for context
            **kwargs: Additional parameters
        
        Returns:
            Generated response text
        """
        try:
            # Build the full prompt with system prompt if provided
            full_prompt = prompt
            if system_prompt:
                full_prompt = f"{system_prompt}\n\n{prompt}"
            
            # Generate content
            response = self.model.generate_content(
                full_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                )
            )
            
            logger.info("Successfully generated response from Gemini")
            return response.text
            
        except Exception as e:
            logger.error(f"Error generating response from Gemini: {str(e)}")
            raise
    
    async def generate_streaming_response(
        self,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 1000,
        system_prompt: Optional[str] = None,
        **kwargs
    ):
        """
        Generate streaming response from Gemini
        
        Args:
            prompt: User prompt/message
            temperature: Temperature for generation (0-1)
            max_tokens: Maximum tokens in response
            system_prompt: System prompt for context
            **kwargs: Additional parameters
        
        Yields:
            Response chunks
        """
        try:
            # Build the full prompt with system prompt if provided
            full_prompt = prompt
            if system_prompt:
                full_prompt = f"{system_prompt}\n\n{prompt}"
            
            # Generate content with streaming
            response = self.model.generate_content(
                full_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                ),
                stream=True
            )
            
            for chunk in response:
                if chunk.text:
                    yield chunk.text
            
            logger.info("Successfully completed streaming response from Gemini")
            
        except Exception as e:
            logger.error(f"Error generating streaming response from Gemini: {str(e)}")
            raise
    
    def count_tokens(self, text: str) -> int:
        """
        Count tokens in text
        
        Args:
            text: Text to count tokens for
        
        Returns:
            Number of tokens
        """
        try:
            response = self.model.count_tokens(text)
            return response.total_tokens
        except Exception as e:
            logger.error(f"Error counting tokens: {str(e)}")
            return len(text.split())  # Fallback to word count
    
    def list_models(self) -> List[str]:
        """
        List available Gemini models
        
        Returns:
            List of available model names
        """
        try:
            models = genai.list_models()
            return [model.name for model in models if "gemini" in model.name.lower()]
        except Exception as e:
            logger.error(f"Error listing models: {str(e)}")
            return [self.model_name]
