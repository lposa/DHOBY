from fastapi import FastAPI
from app.routes import movies

app = FastAPI(title="DHOBY")

app.include_router(movies.router)

@app.get("/health")
async def health():
    return {"status": "ok"}