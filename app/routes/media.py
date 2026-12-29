from typing import Annotated, Literal

from fastapi import APIRouter, HTTPException, Query

from app.models.media import MediaDetails, MediaList
from app.services import media as media_service

router = APIRouter(tags=["media"])

Region = Annotated[str, Query(pattern="^[A-Z]{2}$")]


@router.get("/movies")
async def get_movies(region: Region = "US") -> MediaList:
    return await media_service.get_media_list("movie", region)


@router.get("/television")
async def get_television(region: Region = "US") -> MediaList:
    return await media_service.get_media_list("tv", region)


@router.post("/media/{media_type}/{media_id}")
async def get_media(
    media_type: Literal["movie", "tv"], media_id: int, region: Region = "US"
) -> MediaDetails:
    media = await media_service.get_media_details(media_type, media_id, region)
    if media is None:
        raise HTTPException(status_code=404, detail="Title not found.")
    return media