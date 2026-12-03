import ai
from ai.providers.openai import OpenAIChatCompletionsProtocol

from app.config import settings

local_provider = ai.get_provider(
    "openai",
    base_url=settings.BASE_URL,
    api_key=settings.API_LOCAL_KEY,
    protocol=OpenAIChatCompletionsProtocol(),
)

model_llm = ai.Model(
    id=settings.MODEL,
    provider=local_provider,
)