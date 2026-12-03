from fastapi import FastAPI
from app.api.model import router as model_router

app = FastAPI(
    title="SysLens API",
    version="0.1.0"
)

app.include_router(model_router)




