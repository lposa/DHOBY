from fastapi import FastAPI

from app.errors import add_error_handlers
from app.routes import media

app = FastAPI(title="DHOBY")

add_error_handlers(app)
app.include_router(media.router)


@app.get("/health")
async def health():
    return {"status": "ok"}