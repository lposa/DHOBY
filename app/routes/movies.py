from fastapi import APIRouter

from app.models.media import MediaList
from app.services import media as media_service

router = APIRouter(tags=["media"])


@router.get("/movies")
async def get_movies() -> MediaList:
    return await media_service.get_media_list("movie")


@router.get("/television")
async def get_television() -> MediaList:
    return await media_service.get_media_list("tv")