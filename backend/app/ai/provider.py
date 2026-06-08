from abc import ABC, abstractmethod
import json
import re


class AIProvider(ABC):
    @abstractmethod
    async def complete(self, system: str, user: str) -> str:
        pass

    async def complete_json(self, system: str, user: str) -> dict:
        response = await self.complete(system, user)
        match = re.search(r"\{.*\}", response, re.DOTALL)
        if match:
            return json.loads(match.group())
        return json.loads(response)
