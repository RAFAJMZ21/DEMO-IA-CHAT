from app.ai.claude_provider import ClaudeProvider
from app.ai.llama_provider import LlamaProvider
from app.ai.openai_provider import OpenAIProvider
from app.ai.provider import AIProvider
from app.config import settings


def get_ai_provider() -> AIProvider:
    provider = settings.ai_provider.lower()
    if provider == "openai":
        return OpenAIProvider()
    if provider == "claude":
        return ClaudeProvider()
    return LlamaProvider()
