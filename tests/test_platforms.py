import pytest
from src.platforms.base import Message
from datetime import datetime

def test_message_creation():
    """Test Message data class."""
    msg = Message(
        platform="discord",
        user_id="123",
        username="testuser",
        content="Hello",
        timestamp=datetime.now(),
        message_id="msg_123"
    )
    
    assert msg.platform == "discord"
    assert msg.content == "Hello"
    assert msg.user_id == "123"
