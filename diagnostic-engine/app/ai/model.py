import ai
from ai.providers.openai import OpenAIChatCompletionsProtocol

from app.config import settings

google_provider = ai.get_provider(
    "openai",base_url=settings.BASE_URL,
    api_key=settings.GOOGLE_API_KEY,
    protocol=OpenAIChatCompletionsProtocol(),
)

model_llm = ai.Model(id=settings.GEMMA_MODEL,provider=google_provider,
)
