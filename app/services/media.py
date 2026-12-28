from typing import Literal

from app.models.media import MediaItem, MediaList
from app.services import tmdb

IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"


def to_media_item(item: dict, media_type: Literal["movie", "tv"]) -> MediaItem:
    if media_type == "movie":
        title = item["title"]
        release_date = item.get("release_date")
    else:
        title = item["name"]
        release_date = item.get("first_air_date")

    poster_path = item.get("poster_path")

    return MediaItem(
        id=item["id"],
        media_type=media_type,
        title=title,
        release_year=int(release_date[:4]) if release_date else None,
        description=item["overview"],
        image_url=f"{IMAGE_BASE_URL}{poster_path}" if poster_path else None,
    )


async def get_media_list(media_type: Literal["movie", "tv"]) -> MediaList:
    data = await tmdb.discover(media_type)
    return MediaList(results=[to_media_item(item, media_type) for item in data["results"]])