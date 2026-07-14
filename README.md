# AI Messaging Agent

An intelligent AI-powered agent for messaging platforms including WhatsApp, Gmail, Discord, and more.

## Features

- 🤖 **AI-Powered Responses**: Uses LLM (OpenAI/Anthropic/Google Gemini) for intelligent message handling
- 💬 **Multi-Platform Support**: WhatsApp, Gmail, Discord, Telegram, and more
- 🔄 **Async Processing**: Non-blocking message processing
- 🧠 **Context Management**: Maintains conversation history and context
- 🔐 **Secure**: Environment-based configuration, credential management
- 📊 **Logging**: Comprehensive logging for debugging and monitoring
- ⚙️ **Extensible**: Easy to add new platforms and features

## Project Structure

```
ai-messaging-agent/
├── src/
│   ├── agents/
│   │   ├── base_agent.py
│   │   └── messaging_agent.py
│   ├── platforms/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── whatsapp.py
│   │   ├── gmail.py
│   │   ├── discord.py
│   │   └── telegram.py
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── openai_client.py
│   │   ├── anthropic_client.py
│   │   └── gemini_client.py
│   ├── database/
│   │   ├── __init__.py
│   │   └── storage.py
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── logger.py
│   └── main.py
├── tests/
├── config/
│   └── .env.example
├── requirements.txt
├── setup.py
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YASHXZZ/ai-messaging-agent.git
cd ai-messaging-agent
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp config/.env.example .env
# Edit .env with your API keys and credentials
```

## Configuration

Set up your `.env` file with:

```
# LLM Configuration
LLM_PROVIDER=openai  # or 'gemini', 'anthropic'
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
GEMINI_API_KEY=your_gemini_api_key
LLM_MODEL=gpt-4

# Platform Credentials
WHATSAPP_PHONE_NUMBER=your_number
WHATSAPP_API_TOKEN=your_token

DISCORD_BOT_TOKEN=your_token

GMAIL_CREDENTIALS_PATH=path/to/credentials.json

TELEGRAM_BOT_TOKEN=your_token

# Database
DATABASE_URL=sqlite:///agent.db

# Logging
LOG_LEVEL=INFO
```

## Usage

### Basic Setup

```python
from src.agents.messaging_agent import MessagingAgent

# Initialize agent
agent = MessagingAgent()

# Start listening to platforms
agent.start()
```

### Using Specific Platforms

```python
from src.platforms.discord import DiscordPlatform
from src.agents.messaging_agent import MessagingAgent

# Create agent with specific platform
agent = MessagingAgent(platforms=['discord'])
agent.start()
```

### Using Gemini API

```python
from src.llm.gemini_client import GeminiClient

# Initialize Gemini client
client = GeminiClient(model="gemini-pro")

# Generate response
response = await client.generate_response(
    prompt="Hello, how are you?",
    temperature=0.7,
    max_tokens=1000
)

# Stream response
async for chunk in client.generate_streaming_response(prompt="Tell me a story"):
    print(chunk, end="", flush=True)
```

## Architecture

### Agent Layer
- `MessagingAgent`: Main orchestrator handling message routing
- `BaseAgent`: Abstract base for all agent types

### Platform Layer
- `BasePlatform`: Abstract platform interface
- Specific implementations for each messaging service
- Unified message format across platforms

### LLM Layer
- Support for multiple LLM providers (OpenAI, Anthropic, Google Gemini)
- Prompt engineering and response formatting
- Context management and memory

### Database Layer
- Conversation history storage
- User profiles and preferences
- Message logging and analytics

## Supported Platforms

- ✅ **Discord**: Full bot support with commands and reactions
- ✅ **WhatsApp**: Via Twilio API
- ✅ **Gmail**: Email conversation responses
- ✅ **Telegram**: Bot support
- 🔄 **Slack**: Planned
- 🔄 **Teams**: Planned

## Supported LLM Providers

- ✅ **OpenAI**: GPT-4, GPT-3.5-turbo
- ✅ **Anthropic**: Claude models
- ✅ **Google Gemini**: Gemini Pro

## API Reference

### MessagingAgent

```python
agent = MessagingAgent(
    model="gpt-4",
    platforms=["discord", "whatsapp"],
    enable_logging=True,
    max_context_messages=10
)

agent.start()
agent.process_message(platform, user_id, message)
agent.stop()
```

### GeminiClient

```python
from src.llm.gemini_client import GeminiClient

# Initialize
client = GeminiClient(api_key="your-key", model="gemini-pro")

# Generate response
response = await client.generate_response(prompt="Your question")

# Count tokens
tokens = client.count_tokens("Your text")

# List available models
models = client.list_models()
```

## Development

### Running Tests

```bash
pytest tests/
```

### Code Style

```bash
black src/
flake8 src/
```

### Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -am 'Add your feature'`
3. Push to branch: `git push origin feature/your-feature`
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions:
- GitHub Issues: [Create an issue](https://github.com/YASHXZZ/ai-messaging-agent/issues)
- Email: your-email@example.com

## Roadmap

- [ ] Advanced context management (RAG)
- [ ] Multi-language support
- [ ] Analytics dashboard
- [ ] Rate limiting and throttling
- [ ] Custom fine-tuning support
- [ ] Voice message transcription
- [ ] Image understanding
