from fastapi import FastAPI
from app.api.model import router as model_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="SysLens API",
    version="0.1.0"
)

app.include_router(model_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "null",
    ],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)




