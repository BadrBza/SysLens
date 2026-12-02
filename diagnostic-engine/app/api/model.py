import logging
import ai

from fastapi import APIRouter, HTTPException

from app.ai.model import model_llm
from app.schemas.chat import ModelRequest

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["model"])

@router.post("/model")
async def model(payload: ModelRequest) -> dict[str,str]:
    message = payload.message.strip()
    if not message:
        raise HTTPException(status_code=422, detail="Le message ne peux pas etre vide. ")

    try:
        answer = await ai.generate(
            model_llm,
            [ai.user_message(message)],
        )
    except ai.AIError as exc:
        logger.exception("Echec de l'appel au modèle")

        raise HTTPException(
            status_code=502,
            detail="L'appel au modèle LLM a échoué. ",
        ) from exc

    return {"response" : answer.text}