from fastapi import FastAPI
from .routes import router as workouts_router

app = FastAPI(title="Workout Logger API")

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(workouts_router)

