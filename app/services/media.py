from typing import Literal

from app.models.media import MediaItem, MediaList, MediaDetails
from app.services import tmdb

POSTER_BASE_URL = "https://image.tmdb.org/t/p/w500"
BACKDROP_BASE_URL = "https://image.tmdb.org/t/p/w1280"

def get_title(item: dict, media_type: Literal["movie", "tv"]) -> str:
    return item["title"] if media_type == "movie" else item["name"]

def get_release_date(item: dict, media_type: Literal["movie", "tv"]) -> str | None:
    field = "release_date" if media_type == "movie" else "first_air_date"
    return item.get(field) or None

def get_image_url(base_url: str, path: str | None) -> str | None:
    return f"{base_url}{path}" if path else None


def to_media_item(item: dict, media_type: Literal["movie", "tv"]) -> MediaItem:
    release_date = get_release_date(item, media_type)

    return MediaItem(
        id=item["id"],
        media_type=media_type,
        title=get_title(item, media_type),
        release_year=int(release_date[:4]) if release_date else None,
        description=item["overview"],
        image_url=get_image_url(POSTER_BASE_URL, item.get("poster_path")),
    )

def to_media_details(item: dict, media_type: Literal["movie", "tv"]) -> MediaDetails:
    return MediaDetails(
        id=item["id"],
        media_type=media_type,
        adult=item["adult"],
        title=get_title(item, media_type),
        description=item["overview"],
        release_date=get_release_date(item, media_type),
        genre_name=[genre["name"] for genre in item["genres"]],
        image_url=get_image_url(POSTER_BASE_URL, item.get("poster_path")),
        backdrop_url=get_image_url(BACKDROP_BASE_URL, item.get("backdrop_path")),
    )


async def get_media_list(media_type: Literal["movie", "tv"]) -> MediaList:
    data = await tmdb.discover(media_type)
    return MediaList(results=[to_media_item(item, media_type) for item in data["results"]])


async def get_media_details(media_type: Literal["movie", "tv"], media_id: int) -> MediaDetails | None:
    item = await tmdb.get_details(media_type, media_id)
    return to_media_details(item, media_type) if item else None