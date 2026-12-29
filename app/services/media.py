from typing import Literal

from app.models.media import MediaItem, MediaList, MediaDetails
from app.services import tmdb
import asyncio

POSTER_BASE_URL = "https://image.tmdb.org/t/p/w500"
BACKDROP_BASE_URL = "https://image.tmdb.org/t/p/w1280"

def get_title(item: dict, media_type: Literal["movie", "tv"]) -> str:
    return item["title"] if media_type == "movie" else item["name"]

def get_release_date(item: dict, media_type: Literal["movie", "tv"]) -> str | None:
    field = "release_date" if media_type == "movie" else "first_air_date"
    return item.get(field) or None

def get_image_url(base_url: str, path: str | None) -> str | None:
    return f"{base_url}{path}" if path else None


def to_media_item(item: dict, media_type: Literal["movie", "tv"], streaming: dict) -> MediaItem:
    release_date = get_release_date(item, media_type)

    return MediaItem(
        id=item["id"],
        media_type=media_type,
        title=get_title(item, media_type),
        release_year=int(release_date[:4]) if release_date else None,
        description=item["overview"],
        image_url=get_image_url(POSTER_BASE_URL, item.get("poster_path")),
        **streaming,
    )

def to_media_details(item: dict, media_type: Literal["movie", "tv"], streaming: dict) -> MediaDetails:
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
        **streaming,
    )


async def get_streaming(media_type: Literal["movie", "tv"], media_id: int, region: str) -> dict:
    providers = await tmdb.get_watch_providers(media_type, media_id)
    options = providers.get(region, {})
    subscriptions = options.get("flatrate")
    if not subscriptions:
        return {}
    return {
        "streaming_service": subscriptions[0]["provider_name"],
        "streaming_url": options["link"],
    }


async def get_media_list(media_type: Literal["movie", "tv"], region: str) -> MediaList:
    data = await tmdb.discover(media_type)
    items = data["results"]
    streaming = await asyncio.gather(
        *[get_streaming(media_type, item["id"], region) for item in items]
    )
    return MediaList(
        results=[
            to_media_item(item, media_type, options)
            for item, options in zip(items, streaming)
        ]
    )


async def get_media_details(
    media_type: Literal["movie", "tv"], media_id: int, region: str
) -> MediaDetails | None:
    item = await tmdb.get_details(media_type, media_id)
    if item is None:
        return None
    streaming = await get_streaming(media_type, media_id, region)
    return to_media_details(item, media_type, streaming)
