from fastapi import FastAPI

from app.errors import add_error_handlers
from app.routes import movies

app = FastAPI(title="DHOBY")

add_error_handlers(app)
app.include_router(movies.router)


@app.get("/health")
async def health():
    return {"status": "ok"}