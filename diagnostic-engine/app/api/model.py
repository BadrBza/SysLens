import logging
import ai

from fastapi import APIRouter, HTTPException

from app.ai.model import model_llm
from app.schemas.chat import ModelRequest
from app.ai.tools.cpu_tools import get_cpu_metrics
from app.ai.system_prompt import SYSTEM_PROMPT

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["model"])
agent = ai.Agent(tools=[get_cpu_metrics])

@router.post("/model")
async def model(payload: ModelRequest) -> dict[str,str]:
    message = payload.message.strip()
    if not message:
        raise HTTPException(status_code=422, detail="Le message ne peux pas etre vide. ")


    try:
        async with agent.run(
            model_llm,
            [
                ai.system_message(SYSTEM_PROMPT),
                ai.user_message(message),
            ],
        ) as stream:
            async for event in stream:
                pass

            response_text = stream.output

    except ai.AIError as exc:
        logger.exception("Échec de l'appel au modèle")
        raise HTTPException(
            status_code=502,
            detail="L'appel au modèle a échoué.",
        ) from exc

    if not response_text:
        raise HTTPException(
            status_code=502,
            detail="Le modèle n'a renvoyé aucune réponse textuelle.",
        )

    return {"response": response_text}