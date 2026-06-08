import httpx

from app.ai.provider import AIProvider
from app.config import settings


class ClaudeProvider(AIProvider):
    def __init__(self):
        self.api_key = settings.anthropic_api_key
        self.model = settings.anthropic_model

    async def complete(self, system: str, user: str) -> str:
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY no configurada")
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        }
        payload = {
            "model": self.model,
            "max_tokens": 2048,
            "system": system,
            "messages": [{"role": "user", "content": user}],
        }
        async with httpx.AsyncClient(timeout=60.0) as client:
            resp = await client.post(
                "https://api.anthropic.com/v1/messages",
                headers=headers,
                json=payload,
            )
            resp.raise_for_status()
            return resp.json()["content"][0]["text"]
