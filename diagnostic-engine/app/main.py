from fastapi import FastAPI

app = FastAPI(
    title="SysLens API",
    description="App de diagnostique système par IA",
    version="0.1.0"
)

@app.get("/")
def root():
    return {"message": "Bienvenue sur SysLens API"}

@app.get("/api/health")
def health():
    return {
        "status": "OK",
        "service": "SysLens Backend"
}

@app.put("/api/test")
def test(input):
    return {
        "reponse" : input
}
