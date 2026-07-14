import pytest
from src.agents.messaging_agent import MessagingAgent

@pytest.fixture
def agent():
    """Create a test agent instance."""
    return MessagingAgent(platforms=[])

def test_agent_initialization(agent):
    """Test agent initialization."""
    assert agent is not None
    assert agent.model is not None
    assert agent.max_context_messages > 0

def test_conversation_history():
    """Test conversation history management."""
    agent = MessagingAgent(platforms=[], max_context_messages=5)
    assert isinstance(agent.conversation_history, dict)
