from typing import Literal

from fastapi import APIRouter, HTTPException

from app.models.media import MediaDetails, MediaList
from app.services import media as media_service

router = APIRouter(tags=["media"])


@router.get("/movies")
async def get_movies() -> MediaList:
    return await media_service.get_media_list("movie")


@router.get("/television")
async def get_television() -> MediaList:
    return await media_service.get_media_list("tv")


@router.post("/media/{media_type}/{media_id}")
async def get_media(media_type: Literal["movie", "tv"], media_id: int) -> MediaDetails:
    media = await media_service.get_media_details(media_type, media_id)
    if media is None:
        raise HTTPException(status_code=404, detail="Title not found.")
    return media