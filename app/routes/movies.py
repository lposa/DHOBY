from fastapi import APIRouter

from app.models.media import MediaList
from app.services import movies as movies_service
from app.services import television as television_service

router = APIRouter(tags=["movies", "television"])


@router.get("/movies")
async def get_movies() -> MediaList:
    return await movies_service.get_movies()


@router.get("/television")
async def get_movies() -> MediaList:
    return await television_service.get_television()