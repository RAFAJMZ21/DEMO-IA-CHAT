import httpx

from app.ai.provider import AIProvider
from app.config import settings


class OpenAIProvider(AIProvider):
    def __init__(self):
        self.api_key = settings.openai_api_key
        self.model = settings.openai_model

    async def complete(self, system: str, user: str) -> str:
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY no configurada")
        headers = {"Authorization": f"Bearer {self.api_key}"}
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        }
        async with httpx.AsyncClient(timeout=60.0) as client:
            resp = await client.post(
                "https://api.openai.com/v1/chat/completions",
                headers=headers,
                json=payload,
            )
            resp.raise_for_status()
            return resp.json()["choices"][0]["message"]["content"]
